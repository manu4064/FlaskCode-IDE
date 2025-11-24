import os
import mimetypes
import subprocess
import sys
from threading import Lock, Thread
import requests
from werkzeug.exceptions import NotFound
import time
import json

from flask import render_template, abort, jsonify, send_file, g, request, current_app, Response, session

from .utils import write_file, dir_tree, get_file_extension
from .app_logger import init_db, log_app_event, get_app_logs, get_recent_errors, clear_app_logs
from .version_control import GitManager
from .database_manager import DatabaseManager
from .config_manager import init_config_db, get_app_config, set_app_config, delete_app_config, get_all_global_settings, set_global_setting
from .auth import init_auth_db, authenticate_user, create_user, get_all_users, update_user, delete_user, login_required, admin_required
from .monitoring import init_monitoring_db, get_system_metrics, get_app_metrics, get_alerts, resolve_alert, get_current_stats, start_monitoring_thread
from .script_manager import (init_scripts_db, register_script, get_scripts, get_script, execute_script, 
                             get_executions, schedule_script, get_schedules, update_schedule, delete_schedule, 
                             delete_script, start_scheduler, save_script_version, get_script_versions, 
                             get_script_version)
from . import blueprint

# Initialiser les bases de données au démarrage
init_db()
init_config_db()
init_auth_db()
init_monitoring_db()
init_scripts_db()

# Initialiser la base des environnements Python
from .python_env_manager import init_env_db
init_env_db()

# Démarrer le monitoring système et le planificateur de scripts
start_monitoring_thread()
start_scheduler()

_PROC_LOCK = Lock()
_PROCESSES = {}

def _apps_basepath():
    return current_app.config.get('FLASKCODE_APPS_BASEPATH') or os.path.join(os.getcwd(), 'apps')

def _app_dir(app_name):
    return os.path.join(_apps_basepath(), app_name)

def _scripts_basepath():
    """Dossier séparé pour les scripts"""
    return current_app.config.get('FLASKCODE_SCRIPTS_BASEPATH') or os.path.join(os.getcwd(), 'scripts')

def _ensure_scripts_dir():
    """Crée le dossier scripts s'il n'existe pas"""
    scripts_dir = _scripts_basepath()
    if not os.path.exists(scripts_dir):
        os.makedirs(scripts_dir, exist_ok=True)
    return scripts_dir

def _list_apps():
    base = _apps_basepath()
    try:
        entries = os.listdir(base)
    except OSError:
        return []
    return sorted([name for name in entries if os.path.isdir(os.path.join(base, name))])

def _app_status(app_name):
    with _PROC_LOCK:
        proc_info = _PROCESSES.get(app_name)
        if not proc_info:
            return {'running': False}
        proc = proc_info.get('process')
        running = proc and (proc.poll() is None)
        return {
            'running': running,
            'port': proc_info.get('port'),
        }

@blueprint.route('/')
#@login_required
def control_panel():
    apps = _list_apps()
    statuses = {name: _app_status(name) for name in apps}
    base = _apps_basepath()
    return render_template('flaskcode/control_panel.html', apps=apps, statuses=statuses, apps_basepath=base)

@blueprint.route('/apps', methods=['GET'])
def list_apps():
    return jsonify({'apps': _list_apps()})

@blueprint.route('/apps', methods=['POST'])
def create_app():
    app_name = request.form.get('app_name', '').strip()
    if not app_name or any(c in app_name for c in '/\\:'):
        return jsonify({'success': False, 'message': 'Invalid app name'}), 400
    app_path = _app_dir(app_name)
    try:
        os.makedirs(app_path, exist_ok=False)
        # scaffold minimal Flask app
        app_py = os.path.join(app_path, 'app.py')
        if not os.path.exists(app_py):
            with open(app_py, 'w', encoding='utf-8') as f:
                f.write("""
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello from {app_name}!'

if __name__ == '__main__':
    app.run(port=0)
""".strip().replace('{app_name}', app_name))
    except FileExistsError:
        return jsonify({'success': False, 'message': 'App already exists'}), 400
    except OSError as err:
        return jsonify({'success': False, 'message': str(err)}), 500
    return jsonify({'success': True, 'app': app_name})

def _monitor_process(app_name, proc, port):
    """Thread pour surveiller un processus et capturer ses logs"""
    import select
    
    log_app_event(app_name, 'start', f'Application démarrée sur le port {port}')
    
    # Attendre un peu pour voir si le processus démarre correctement
    time.sleep(2)
    
    if proc.poll() is not None:
        # Le processus s'est arrêté immédiatement
        returncode = proc.returncode
        log_app_event(app_name, 'crash', 
                     f'Application plantée immédiatement (code: {returncode})',
                     f'Le processus s\'est terminé avec le code {returncode}')
        return
    
    log_app_event(app_name, 'info', 'Application démarrée avec succès')
    
    # Surveiller le processus
    while proc.poll() is None:
        time.sleep(5)
    
    # Le processus s'est arrêté
    returncode = proc.returncode
    if returncode == 0:
        log_app_event(app_name, 'stop', 'Application arrêtée normalement')
    else:
        log_app_event(app_name, 'crash', 
                     f'Application plantée (code: {returncode})',
                     f'Le processus s\'est terminé avec le code d\'erreur {returncode}')

@blueprint.route('/apps/<app_name>/start', methods=['POST'])
def start_app(app_name):
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    with _PROC_LOCK:
        info = _PROCESSES.get(app_name)
        if info and info.get('process') and info['process'].poll() is None:
            log_app_event(app_name, 'info', 'Tentative de démarrage alors que l\'application est déjà en cours')
            return jsonify({'success': True, 'message': 'Already running', 'port': info.get('port')})
        
        # choose a port
        base_port = int(request.form.get('port') or 6000)
        port = base_port
        used = {i.get('port') for i in _PROCESSES.values() if i.get('process') and i['process'].poll() is None}
        while port in used:
            port += 1
        
        env = os.environ.copy()
        env['FLASK_APP'] = 'app.py'
        env['FLASK_RUN_PORT'] = str(port)
        env['FLASK_ENV'] = env.get('FLASK_ENV') or 'development'
        
        # Créer des pipes pour capturer stdout et stderr
        cmd = [sys.executable, '-m', 'flask', 'run']
        
        try:
            proc = subprocess.Popen(
                cmd, 
                cwd=app_path, 
                env=env, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1
            )
            
            # Démarrer un thread pour surveiller le processus
            monitor_thread = Thread(target=_monitor_process, args=(app_name, proc, port), daemon=True)
            monitor_thread.start()
            
            _PROCESSES[app_name] = {
                'process': proc, 
                'port': port,
                'monitor_thread': monitor_thread
            }
            
            log_app_event(app_name, 'info', f'Démarrage de l\'application sur le port {port}')
            return jsonify({'success': True, 'message': 'Started', 'port': port})
            
        except OSError as err:
            error_msg = f'Échec du démarrage: {str(err)}'
            log_app_event(app_name, 'error', error_msg, str(err))
            return jsonify({'success': False, 'message': error_msg})

@blueprint.route('/apps/<app_name>/stop', methods=['POST'])
def stop_app(app_name):
    with _PROC_LOCK:
        info = _PROCESSES.get(app_name)
        if not info or not info.get('process'):
            log_app_event(app_name, 'info', 'Tentative d\'arrêt alors que l\'application n\'est pas en cours')
            return jsonify({'success': True, 'message': 'Not running'})
        proc = info['process']
        if proc.poll() is None:
            proc.terminate()
            log_app_event(app_name, 'stop', 'Application arrêtée manuellement')
        return jsonify({'success': True, 'message': 'Stopped'})

@blueprint.route('/apps/<app_name>/proxy')
@blueprint.route('/apps/<app_name>/proxy/<path:path>')
def app_proxy(app_name, path=''):
    """Proxy pour afficher l'application dans une iframe sans restrictions CORS"""
    with _PROC_LOCK:
        info = _PROCESSES.get(app_name)
        if not info or not info.get('process') or info['process'].poll() is not None:
            return jsonify({'error': 'Application non démarrée'}), 404
        
        port = info.get('port')
        if not port:
            return jsonify({'error': 'Port non disponible'}), 500
    
    # Construire l'URL cible
    target_url = f'http://localhost:{port}/{path}'
    if request.query_string:
        target_url += '?' + request.query_string.decode()
    
    try:
        # Faire la requête vers l'application
        resp = requests.request(
            method=request.method,
            url=target_url,
            headers={key: value for key, value in request.headers if key.lower() != 'host'},
            data=request.get_data(),
            cookies=request.cookies,
            allow_redirects=False,
            timeout=30,
            stream=True
        )
        
        # Créer la réponse en excluant les headers problématiques
        excluded_headers = [
            'content-encoding', 'content-length', 'transfer-encoding', 
            'connection', 'x-frame-options', 'content-security-policy'
        ]
        
        headers = [
            (name, value) for name, value in resp.raw.headers.items()
            if name.lower() not in excluded_headers
        ]
        
        # Ajouter les headers CORS
        headers.append(('Access-Control-Allow-Origin', '*'))
        headers.append(('X-Frame-Options', 'ALLOWALL'))
        
        response = Response(resp.content, resp.status_code, headers)
        return response
        
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Erreur de connexion: {str(e)}'}), 502

@blueprint.route('/apps/<app_name>/delete', methods=['POST'])
def delete_app(app_name):
    """Supprimer une application complète"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        return jsonify({'success': False, 'message': 'Application not found'}), 404
    
    # Arrêter l'app si elle tourne
    with _PROC_LOCK:
        info = _PROCESSES.get(app_name)
        if info and info.get('process') and info['process'].poll() is None:
            info['process'].terminate()
            _PROCESSES.pop(app_name, None)
    
    # Supprimer le dossier
    try:
        import shutil
        shutil.rmtree(app_path)
        log_app_event(app_name, 'info', 'Application supprimée')
        # Effacer les logs de l'application
        clear_app_logs(app_name)
        return jsonify({'success': True, 'message': 'Application deleted successfully'})
    except OSError as err:
        log_app_event(app_name, 'error', f'Échec de la suppression: {str(err)}')
        return jsonify({'success': False, 'message': f'Could not delete application: {str(err)}'}), 500

@blueprint.route('/apps/<app_name>/logs', methods=['GET'])
def get_logs(app_name):
    """Récupérer les logs d'une application"""
    limit = request.args.get('limit', 100, type=int)
    logs = get_app_logs(app_name, limit)
    return jsonify({'success': True, 'logs': logs})

@blueprint.route('/apps/<app_name>/errors', methods=['GET'])
def get_errors(app_name):
    """Récupérer les erreurs récentes d'une application"""
    limit = request.args.get('limit', 10, type=int)
    errors = get_recent_errors(app_name, limit)
    return jsonify({'success': True, 'errors': errors})

@blueprint.route('/apps/<app_name>/clear-logs', methods=['POST'])
def clear_logs(app_name):
    """Effacer les logs d'une application"""
    clear_app_logs(app_name)
    return jsonify({'success': True, 'message': 'Logs cleared'})

@blueprint.route('/apps/<app_name>/export', methods=['GET'])
def export_app(app_name):
    """Exporter une application en ZIP"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404, 'Application not found')
    
    try:
        import zipfile
        import io
        
        # Créer un buffer en mémoire
        memory_file = io.BytesIO()
        
        # Créer le ZIP
        with zipfile.ZipFile(memory_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(app_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, app_path)
                    zipf.write(file_path, arcname)
        
        memory_file.seek(0)
        
        return send_file(
            memory_file,
            mimetype='application/zip',
            as_attachment=True,
            download_name=f'{app_name}.zip'
        )
    except Exception as err:
        abort(500, f'Could not export application: {str(err)}')

@blueprint.route('/apps/import', methods=['POST'])
def import_app():
    """Importer une application depuis un ZIP"""
    if 'file' not in request.files:
        return jsonify({'success': False, 'message': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'success': False, 'message': 'No file selected'}), 400
    
    if not file.filename.endswith('.zip'):
        return jsonify({'success': False, 'message': 'File must be a ZIP archive'}), 400
    
    # Extraire le nom de l'app depuis le nom du fichier
    app_name = os.path.splitext(file.filename)[0]
    app_name = ''.join(c for c in app_name if c.isalnum() or c in '_-')
    
    if not app_name:
        return jsonify({'success': False, 'message': 'Invalid application name'}), 400
    
    app_path = _app_dir(app_name)
    
    if os.path.exists(app_path):
        return jsonify({'success': False, 'message': 'Application already exists'}), 400
    
    try:
        import zipfile
        
        # Créer le dossier de l'app
        os.makedirs(app_path, exist_ok=True)
        
        # Extraire le ZIP
        with zipfile.ZipFile(file, 'r') as zipf:
            zipf.extractall(app_path)
        
        return jsonify({'success': True, 'message': 'Application imported successfully', 'app': app_name})
    except Exception as err:
        # Nettoyer en cas d'erreur
        if os.path.exists(app_path):
            import shutil
            shutil.rmtree(app_path, ignore_errors=True)
        return jsonify({'success': False, 'message': f'Could not import application: {str(err)}'}), 500


# root-level editor view removed; use dynamic /<app_name>/ for editing


@blueprint.route('/resource-data/<path:file_path>.txt', methods=['GET', 'HEAD'])
def resource_data(file_path):
    print("resource data")
    file_path = os.path.join(g.flaskcode_resource_basepath, file_path)
    if not (os.path.exists(file_path) and os.path.isfile(file_path)):
        abort(404)
    response = send_file(file_path, mimetype='text/plain', max_age=0)
    mimetype, encoding = mimetypes.guess_type(file_path, False)
    if mimetype:
        response.headers.set('X-File-Mimetype', mimetype)
        extension = mimetypes.guess_extension(mimetype, False) or get_file_extension(file_path)
        if extension:
            response.headers.set('X-File-Extension', extension.lower().lstrip('.'))
    if encoding:
        response.headers.set('X-File-Encoding', encoding)
    return response


@blueprint.route('/update-resource-data/<path:file_path>', methods=['POST'])
def update_resource_data(file_path):
    file_path = os.path.join(g.flaskcode_resource_basepath, file_path)
    is_new_resource = bool(int(request.form.get('is_new_resource', 0)))
    if not is_new_resource and not (os.path.exists(file_path) and os.path.isfile(file_path)):
        abort(404)
    success = True
    message = 'File saved successfully'
    resource_data = request.form.get('resource_data', None)
    # Ensure parent directory exists when creating a new resource
    parent_dir = os.path.dirname(file_path)
    if is_new_resource and parent_dir and not os.path.isdir(parent_dir):
        try:
            os.makedirs(parent_dir, exist_ok=True)
        except OSError as err:
            return jsonify({'success': False, 'message': 'Could not create directory: ' + str(err)})
    if resource_data:
        success, message = write_file(resource_data, file_path)
    else:
        success = False
        message = 'File data not uploaded'
    return jsonify({'success': success, 'message': message})


@blueprint.route('/delete-resource/<path:file_path>', methods=['POST'])
def delete_resource(file_path):
    file_path = os.path.join(g.flaskcode_resource_basepath, file_path)
    if not (os.path.exists(file_path) and os.path.isfile(file_path)):
        abort(404)
    try:
        os.remove(file_path)
    except OSError as err:
        return jsonify({'success': False, 'message': 'Could not delete file: ' + str(err)})
    return jsonify({'success': True, 'message': 'File deleted successfully'})

# Dynamic app routes
@blueprint.route('/<app_name>/')
def index_app(app_name):
    # Vérifier que l'app existe
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404, f"Application '{app_name}' not found")
    
    dirname = os.path.basename(g.flaskcode_resource_basepath)
    dtree = dir_tree(g.flaskcode_resource_basepath, g.flaskcode_resource_basepath + '/')
    return render_template('flaskcode/index.html', dirname=dirname, dtree=dtree, app_name=app_name)

@blueprint.route('/<app_name>/resource-data/<path:file_path>.txt', methods=['GET', 'HEAD'])
def resource_data_app(app_name, file_path):
    # Le preprocessor a déjà défini g.flaskcode_resource_basepath
    return resource_data(file_path)

@blueprint.route('/<app_name>/update-resource-data/<path:file_path>', methods=['POST'])
def update_resource_data_app(app_name, file_path):
    # Le preprocessor a déjà défini g.flaskcode_resource_basepath
    return update_resource_data(file_path)

@blueprint.route('/<app_name>/delete-resource/<path:file_path>', methods=['POST'])
def delete_resource_app(app_name, file_path):
    # Le preprocessor a déjà défini g.flaskcode_resource_basepath
    return delete_resource(file_path)

@blueprint.route('/<app_name>/create-folder/<path:folder_path>', methods=['POST'])
def create_folder_app(app_name, folder_path):
    """Créer un nouveau dossier"""
    folder_full_path = os.path.join(g.flaskcode_resource_basepath, folder_path)
    
    try:
        os.makedirs(folder_full_path, exist_ok=False)
        return jsonify({'success': True, 'message': 'Folder created successfully'})
    except FileExistsError:
        return jsonify({'success': False, 'message': 'Folder already exists'}), 400
    except OSError as err:
        return jsonify({'success': False, 'message': f'Could not create folder: {str(err)}'}), 500

@blueprint.route('/<app_name>/upload-file', methods=['POST'])
def upload_file_app(app_name):
    """Upload un ou plusieurs fichiers"""
    if 'files[]' not in request.files:
        return jsonify({'success': False, 'message': 'No files provided'}), 400
    
    files = request.files.getlist('files[]')
    target_path = request.form.get('target_path', '')
    
    uploaded_files = []
    errors = []
    
    for file in files:
        if file.filename == '':
            continue
            
        # Sécuriser le nom de fichier
        filename = os.path.basename(file.filename)
        
        # Construire le chemin complet
        if target_path:
            file_path = os.path.join(g.flaskcode_resource_basepath, target_path, filename)
        else:
            file_path = os.path.join(g.flaskcode_resource_basepath, filename)
        
        # Créer les dossiers parents si nécessaire
        parent_dir = os.path.dirname(file_path)
        if parent_dir and not os.path.exists(parent_dir):
            try:
                os.makedirs(parent_dir, exist_ok=True)
            except OSError as err:
                errors.append(f'{filename}: {str(err)}')
                continue
        
        # Sauvegarder le fichier
        try:
            file.save(file_path)
            uploaded_files.append(filename)
        except OSError as err:
            errors.append(f'{filename}: {str(err)}')
    
    if uploaded_files:
        message = f'{len(uploaded_files)} file(s) uploaded successfully'
        if errors:
            message += f', {len(errors)} error(s)'
        return jsonify({'success': True, 'message': message, 'uploaded': uploaded_files, 'errors': errors})
    else:
        return jsonify({'success': False, 'message': 'No files uploaded', 'errors': errors}), 400

@blueprint.route('/<app_name>/move-resource', methods=['POST'])
def move_resource_app(app_name):
    """Déplacer un fichier ou dossier"""
    source_path = request.form.get('source_path', '')
    target_path = request.form.get('target_path', '')
    
    if not source_path:
        return jsonify({'success': False, 'message': 'Source path required'}), 400
    
    source_full = os.path.join(g.flaskcode_resource_basepath, source_path)
    
    if not os.path.exists(source_full):
        return jsonify({'success': False, 'message': 'Source not found'}), 404
    
    # Construire le chemin de destination
    source_name = os.path.basename(source_path)
    if target_path:
        target_full = os.path.join(g.flaskcode_resource_basepath, target_path, source_name)
    else:
        target_full = os.path.join(g.flaskcode_resource_basepath, source_name)
    
    # Vérifier que la destination n'existe pas déjà
    if os.path.exists(target_full):
        return jsonify({'success': False, 'message': 'Destination already exists'}), 400
    
    # Créer le dossier parent si nécessaire
    parent_dir = os.path.dirname(target_full)
    if parent_dir and not os.path.exists(parent_dir):
        try:
            os.makedirs(parent_dir, exist_ok=True)
        except OSError as err:
            return jsonify({'success': False, 'message': f'Could not create directory: {str(err)}'}), 500
    
    # Déplacer
    try:
        import shutil
        shutil.move(source_full, target_full)
        return jsonify({'success': True, 'message': 'Moved successfully'})
    except OSError as err:
        return jsonify({'success': False, 'message': f'Could not move: {str(err)}'}), 500

# Proxy route for running apps
@blueprint.route('/<app_name>/app/')
@blueprint.route('/<app_name>/app/<path:subpath>')
def proxy_app(app_name, subpath=''):
    """Proxy requests to running Flask apps"""
    with _PROC_LOCK:
        info = _PROCESSES.get(app_name)
        if not info or not info.get('process') or info['process'].poll() is not None:
            return jsonify({'error': 'App not running'}), 503
        
        port = info.get('port')
        if not port:
            return jsonify({'error': 'No port assigned'}), 500
    
    # Build target URL
    target_url = f"http://127.0.0.1:{port}/{subpath}"
    
    # Forward query parameters
    if request.query_string:
        target_url += '?' + request.query_string.decode('utf-8')
    
    try:
        # Forward the request
        if request.method == 'GET':
            resp = requests.get(target_url, headers=dict(request.headers), stream=True, timeout=30)
        elif request.method == 'POST':
            resp = requests.post(target_url, headers=dict(request.headers), data=request.get_data(), stream=True, timeout=30)
        else:
            resp = requests.request(request.method, target_url, headers=dict(request.headers), data=request.get_data(), stream=True, timeout=30)
        
        # Create response
        excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
        headers = [(name, value) for (name, value) in resp.raw.headers.items() if name.lower() not in excluded_headers]
        
        return Response(resp.content, resp.status_code, headers)
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Proxy error: {str(e)}'}), 502


# ============================================================================
# Routes Terminal et Débogage
# ============================================================================

@blueprint.route('/<app_name>/terminal/execute', methods=['POST'])
def terminal_execute(app_name):
    """Exécute une commande dans le terminal de l'application"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    command = request.form.get('command', '').strip()
    if not command:
        return jsonify({'success': False, 'message': 'Commande vide'}), 400
    
    try:
        # Exécuter la commande dans le dossier de l'application
        result = subprocess.run(
            command,
            shell=True,
            cwd=app_path,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return jsonify({
            'success': True,
            'stdout': result.stdout,
            'stderr': result.stderr,
            'returncode': result.returncode
        })
    except subprocess.TimeoutExpired:
        return jsonify({'success': False, 'message': 'Timeout après 30 secondes'}), 408
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/<app_name>/errors', methods=['GET'])
def app_errors(app_name):
    """Récupère les erreurs de l'application"""
    limit = request.args.get('limit', 20, type=int)
    errors = get_recent_errors(app_name, limit)
    return jsonify({'success': True, 'errors': errors})

# ============================================================================
# Routes de Gestion de Versions (Git)
# ============================================================================

@blueprint.route('/<app_name>/git/init', methods=['POST'])
def git_init(app_name):
    """Initialiser un dépôt Git"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    git = GitManager(app_path)
    result = git.init()
    
    if result['success']:
        log_app_event(app_name, 'info', 'Dépôt Git initialisé')
    
    return jsonify(result)

@blueprint.route('/<app_name>/git/status', methods=['GET'])
def git_status(app_name):
    """Récupérer le statut Git"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    git = GitManager(app_path)
    return jsonify(git.status())

@blueprint.route('/<app_name>/git/commit', methods=['POST'])
def git_commit(app_name):
    """Créer un commit"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    message = request.form.get('message', 'Update')
    author = request.form.get('author', 'FlaskCode User <user@flaskcode.local>')
    
    git = GitManager(app_path)
    result = git.commit(message, author)
    
    if result['success']:
        log_app_event(app_name, 'info', f'Commit créé: {message}')
    
    return jsonify(result)

@blueprint.route('/<app_name>/git/log', methods=['GET'])
def git_log(app_name):
    """Récupérer l'historique des commits"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    limit = request.args.get('limit', 20, type=int)
    git = GitManager(app_path)
    return jsonify(git.log(limit))

@blueprint.route('/<app_name>/git/diff', methods=['GET'])
def git_diff(app_name):
    """Récupérer les différences"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    commit_hash = request.args.get('commit')
    git = GitManager(app_path)
    return jsonify(git.diff(commit_hash))

@blueprint.route('/<app_name>/git/branches', methods=['GET'])
def git_branches(app_name):
    """Liste les branches"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    git = GitManager(app_path)
    return jsonify(git.branches())

@blueprint.route('/<app_name>/git/checkout', methods=['POST'])
def git_checkout(app_name):
    """Changer de branche"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    branch_name = request.form.get('branch')
    create = request.form.get('create', 'false').lower() == 'true'
    
    if not branch_name:
        return jsonify({'success': False, 'message': 'Nom de branche requis'}), 400
    
    git = GitManager(app_path)
    result = git.checkout(branch_name, create)
    
    if result['success']:
        log_app_event(app_name, 'info', f'Branche changée: {branch_name}')
    
    return jsonify(result)

@blueprint.route('/<app_name>/git/revert', methods=['POST'])
def git_revert(app_name):
    """Annuler un commit"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    commit_hash = request.form.get('commit')
    if not commit_hash:
        return jsonify({'success': False, 'message': 'Hash de commit requis'}), 400
    
    git = GitManager(app_path)
    result = git.revert(commit_hash)
    
    if result['success']:
        log_app_event(app_name, 'info', f'Commit annulé: {commit_hash}')
    
    return jsonify(result)

# ============================================================================
# Routes de Gestion de Base de Données
# ============================================================================

@blueprint.route('/<app_name>/db/tables', methods=['GET'])
def db_tables(app_name):
    """Liste les tables de la base de données"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    db_path = request.args.get('db_path')
    if not db_path:
        # Chercher un fichier .db dans le dossier de l'app
        db_files = [f for f in os.listdir(app_path) if f.endswith('.db')]
        if not db_files:
            return jsonify({'success': False, 'message': 'Aucune base de données trouvée'})
        db_path = os.path.join(app_path, db_files[0])
    else:
        db_path = os.path.join(app_path, db_path)
    
    db = DatabaseManager(db_path)
    return jsonify(db.get_tables())

@blueprint.route('/<app_name>/db/schema/<table_name>', methods=['GET'])
def db_schema(app_name, table_name):
    """Récupère le schéma d'une table"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    db_path = request.args.get('db_path')
    if not db_path:
        db_files = [f for f in os.listdir(app_path) if f.endswith('.db')]
        if not db_files:
            return jsonify({'success': False, 'message': 'Aucune base de données trouvée'})
        db_path = os.path.join(app_path, db_files[0])
    else:
        db_path = os.path.join(app_path, db_path)
    
    db = DatabaseManager(db_path)
    return jsonify(db.get_table_schema(table_name))

@blueprint.route('/<app_name>/db/query', methods=['POST'])
def db_query(app_name):
    """Exécute une requête SQL"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    query = request.form.get('query')
    db_path = request.form.get('db_path')
    
    if not query:
        return jsonify({'success': False, 'message': 'Requête SQL requise'}), 400
    
    if not db_path:
        db_files = [f for f in os.listdir(app_path) if f.endswith('.db')]
        if not db_files:
            return jsonify({'success': False, 'message': 'Aucune base de données trouvée'})
        db_path = os.path.join(app_path, db_files[0])
    else:
        db_path = os.path.join(app_path, db_path)
    
    db = DatabaseManager(db_path)
    result = db.execute_query(query)
    
    if result['success']:
        log_app_event(app_name, 'info', f'Requête SQL exécutée: {query[:50]}...')
    
    return jsonify(result)

@blueprint.route('/<app_name>/db/data/<table_name>', methods=['GET'])
def db_data(app_name, table_name):
    """Récupère les données d'une table"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    limit = request.args.get('limit', 100, type=int)
    offset = request.args.get('offset', 0, type=int)
    db_path = request.args.get('db_path')
    
    if not db_path:
        db_files = [f for f in os.listdir(app_path) if f.endswith('.db')]
        if not db_files:
            return jsonify({'success': False, 'message': 'Aucune base de données trouvée'})
        db_path = os.path.join(app_path, db_files[0])
    else:
        db_path = os.path.join(app_path, db_path)
    
    db = DatabaseManager(db_path)
    return jsonify(db.get_table_data(table_name, limit, offset))

@blueprint.route('/<app_name>/db/stats', methods=['GET'])
def db_stats(app_name):
    """Récupère les statistiques de la base"""
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404)
    
    db_path = request.args.get('db_path')
    if not db_path:
        db_files = [f for f in os.listdir(app_path) if f.endswith('.db')]
        if not db_files:
            return jsonify({'success': False, 'message': 'Aucune base de données trouvée'})
        db_path = os.path.join(app_path, db_files[0])
    else:
        db_path = os.path.join(app_path, db_path)
    
    db = DatabaseManager(db_path)
    return jsonify(db.get_stats())

# ============================================================================
# Routes de Configuration
# ============================================================================

@blueprint.route('/<app_name>/config', methods=['GET'])
def get_config(app_name):
    """Récupère la configuration d'une application"""
    return jsonify(get_app_config(app_name))

@blueprint.route('/<app_name>/config', methods=['POST'])
def update_config(app_name):
    """Met à jour la configuration d'une application"""
    python_env = request.form.get('python_env', '')
    
    config = {
        'port': request.form.get('port', type=int),
        'auto_start': request.form.get('auto_start', 'false').lower() == 'true',
        'environment': request.form.get('environment', 'development'),
        'python_env': int(python_env) if python_env else None,
        'entry_file': request.form.get('entry_file', 'app.py'),
        'requirements': request.form.get('requirements'),
        'env_vars': request.form.get('env_vars')
    }
    
    result = set_app_config(app_name, config)
    
    if result['success']:
        log_app_event(app_name, 'info', 'Configuration mise à jour')
    
    return jsonify(result)

@blueprint.route('/settings', methods=['GET'])
def get_settings():
    """Récupère tous les paramètres globaux"""
    return jsonify(get_all_global_settings())

@blueprint.route('/settings/<key>', methods=['POST'])
def update_setting(key):
    """Met à jour un paramètre global"""
    value = request.form.get('value')
    if value is None:
        return jsonify({'success': False, 'message': 'Valeur requise'}), 400
    
    return jsonify(set_global_setting(key, value))


# ============================================================================
# Routes d'Authentification
# ============================================================================

@blueprint.route('/login', methods=['GET', 'POST'])
def login():
    """Page de connexion"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = request.form.get('remember', 'off') == 'on'
        
        result = authenticate_user(username, password)
        
        if result['success']:
            # Rendre la session permanente
            session.permanent = True
            
            # Stocker les informations utilisateur
            session['user_id'] = result['user']['id']
            session['username'] = result['user']['username']
            session['role'] = result['user']['role']
            session['email'] = result['user'].get('email', '')
            
            # Mettre à jour last_login
            from .auth import update_user
            update_user(result['user']['id'], last_login=True)
            
            next_page = request.args.get('next')
            return redirect(next_page or url_for('flaskcode.control_panel'))
        else:
            return render_template('flaskcode/login.html', error=result['message'])
    
    return render_template('flaskcode/login.html')

@blueprint.route('/logout', methods=['POST'])
def logout():
    """Déconnexion"""
    session.clear()
    return redirect(url_for('flaskcode.login'))

@blueprint.route('/users', methods=['GET'])
#@admin_required
def list_users():
    """Liste tous les utilisateurs (admin uniquement)"""
    return jsonify(get_all_users())

@blueprint.route('/users', methods=['POST'])
#@admin_required
def create_user_route():
    """Crée un nouvel utilisateur (admin uniquement)"""
    username = request.form.get('username')
    password = request.form.get('password')
    email = request.form.get('email')
    role = request.form.get('role', 'developer')
    
    if not username or not password:
        return jsonify({'success': False, 'message': 'Username et password requis'}), 400
    
    return jsonify(create_user(username, password, email, role))

@blueprint.route('/users/<int:user_id>', methods=['PUT', 'POST'])
#@admin_required
def update_user_route(user_id):
    """Met à jour un utilisateur (admin uniquement)"""
    kwargs = {}
    
    if 'email' in request.form:
        kwargs['email'] = request.form.get('email')
    if 'role' in request.form:
        kwargs['role'] = request.form.get('role')
    if 'is_active' in request.form:
        kwargs['is_active'] = request.form.get('is_active') == 'true'
    if 'password' in request.form:
        kwargs['password'] = request.form.get('password')
    
    return jsonify(update_user(user_id, **kwargs))

@blueprint.route('/users/<int:user_id>', methods=['DELETE'])
#@admin_required
def delete_user_route(user_id):
    """Supprime un utilisateur (admin uniquement)"""
    return jsonify(delete_user(user_id))

# ============================================================================
# Routes de Monitoring
# ============================================================================

@blueprint.route('/monitoring/system', methods=['GET'])
#@login_required
def system_monitoring():
    """Récupère les métriques système"""
    start_date = request.args.get('start')
    end_date = request.args.get('end')
    
    if start_date and end_date:
        # Période personnalisée
        from .monitoring import get_system_metrics_custom
        return jsonify(get_system_metrics_custom(start_date, end_date))
    else:
        # Période en heures
        hours = request.args.get('hours', 1, type=int)
        return jsonify(get_system_metrics(hours))

@blueprint.route('/monitoring/system/current', methods=['GET'])
#@login_required
def current_system_stats():
    """Récupère les statistiques système actuelles"""
    return jsonify(get_current_stats())

@blueprint.route('/monitoring/app/<app_name>', methods=['GET'])
#@login_required
def app_monitoring(app_name):
    """Récupère les métriques d'une application"""
    hours = request.args.get('hours', 1, type=int)
    return jsonify(get_app_metrics(app_name, hours))

@blueprint.route('/monitoring/alerts', methods=['GET'])
#@login_required
def list_alerts():
    """Liste les alertes"""
    app_name = request.args.get('app_name')
    resolved = request.args.get('resolved', 'false').lower() == 'true'
    limit = request.args.get('limit', 50, type=int)
    
    return jsonify(get_alerts(app_name, resolved, limit))

@blueprint.route('/monitoring/alerts/<int:alert_id>/resolve', methods=['POST'])
#@login_required
def resolve_alert_route(alert_id):
    """Marque une alerte comme résolue"""
    return jsonify(resolve_alert(alert_id))

@blueprint.route('/monitoring/requests', methods=['GET'])
#@login_required
def request_stats():
    """Récupère les statistiques de requêtes"""
    from .monitoring import get_request_stats
    hours = request.args.get('hours', 24, type=int)
    return jsonify(get_request_stats(hours))

@blueprint.route('/dashboard', methods=['GET'])
#@login_required
def dashboard():
    """Dashboard de monitoring"""
    return render_template('flaskcode/dashboard.html')

# ============================================================================
# Routes de Gestion des Scripts
# ============================================================================

@blueprint.route('/<app_name>/scripts', methods=['GET'])
#@login_required
def list_scripts(app_name):
    """Liste les scripts d'une application"""
    return jsonify(get_scripts(app_name))

@blueprint.route('/<app_name>/scripts', methods=['POST'])
#@login_required
def register_script_route(app_name):
    """Enregistre un nouveau script"""
    script_name = request.form.get('script_name')
    script_path = request.form.get('script_path')
    description = request.form.get('description')
    python_version = request.form.get('python_version', 'python3')
    
    if not script_name or not script_path:
        return jsonify({'success': False, 'message': 'script_name et script_path requis'}), 400
    
    # Construire le chemin complet
    app_path = _app_dir(app_name)
    full_path = os.path.join(app_path, script_path)
    
    return jsonify(register_script(app_name, script_name, full_path, description, python_version))

@blueprint.route('/scripts/<int:script_id>', methods=['GET'])
#@login_required
def get_script_route(script_id):
    """Récupère un script"""
    return jsonify(get_script(script_id))

@blueprint.route('/scripts/<int:script_id>', methods=['DELETE'])
#@login_required
def delete_script_route(script_id):
    """Supprime un script"""
    return jsonify(delete_script(script_id))

@blueprint.route('/scripts/<int:script_id>/execute', methods=['POST'])
#@login_required
def execute_script_route(script_id):
    """Exécute un script"""
    args = request.form.get('args')
    if args:
        try:
            args = json.loads(args) if args.startswith('[') else args
        except:
            pass
    
    triggered_by = session.get('username', 'api')
    return jsonify(execute_script(script_id, args, triggered_by))

@blueprint.route('/scripts/<int:script_id>/executions', methods=['GET'])
#@login_required
def get_script_executions(script_id):
    """Récupère l'historique des exécutions d'un script"""
    limit = request.args.get('limit', 50, type=int)
    return jsonify(get_executions(script_id, limit))

@blueprint.route('/scripts/executions', methods=['GET'])
#@login_required
def get_all_executions():
    """Récupère toutes les exécutions"""
    limit = request.args.get('limit', 50, type=int)
    return jsonify(get_executions(None, limit))

@blueprint.route('/scripts/<int:script_id>/schedule', methods=['POST'])
#@login_required
def schedule_script_route(script_id):
    """Planifie l'exécution d'un script"""
    schedule_type = request.form.get('schedule_type')
    schedule_value = request.form.get('schedule_value')
    
    if not schedule_type or not schedule_value:
        return jsonify({'success': False, 'message': 'schedule_type et schedule_value requis'}), 400
    
    return jsonify(schedule_script(script_id, schedule_type, schedule_value))

@blueprint.route('/scripts/<int:script_id>/schedules', methods=['GET'])
#@login_required
def get_script_schedules(script_id):
    """Récupère les planifications d'un script"""
    active_only = request.args.get('active_only', 'true').lower() == 'true'
    return jsonify(get_schedules(script_id, active_only))

@blueprint.route('/schedules', methods=['GET'])
#@login_required
def get_all_schedules():
    """Récupère toutes les planifications"""
    active_only = request.args.get('active_only', 'true').lower() == 'true'
    return jsonify(get_schedules(None, active_only))

@blueprint.route('/schedules/<int:schedule_id>', methods=['PUT', 'POST'])
#@login_required
def update_schedule_route(schedule_id):
    """Met à jour une planification"""
    is_active = request.form.get('is_active')
    if is_active is not None:
        is_active = is_active.lower() == 'true'
    
    return jsonify(update_schedule(schedule_id, is_active))

@blueprint.route('/schedules/<int:schedule_id>', methods=['DELETE'])
#@login_required
def delete_schedule_route(schedule_id):
    """Supprime une planification"""
    return jsonify(delete_schedule(schedule_id))


# ============================================================================
# Gestionnaire de Scripts Indépendant
# ============================================================================

@blueprint.route('/scripts-manager')
#@login_required
def scripts_manager():
    """Page de gestion des scripts"""
    return render_template('flaskcode/scripts_manager.html')

@blueprint.route('/scripts/all', methods=['GET'])
#@login_required
def get_all_scripts():
    """Liste tous les scripts (indépendants des applications)"""
    # Scanner le dossier scripts et enregistrer les nouveaux
    scripts_dir = _ensure_scripts_dir()
    
    try:
        for filename in os.listdir(scripts_dir):
            if filename.endswith('.py'):
                script_path = os.path.join(scripts_dir, filename)
                script_name = filename[:-3]  # Enlever .py
                
                # Enregistrer si pas déjà en base
                register_script('global', script_name, script_path, None, 'python3')
    except Exception as e:
        print(f"Erreur scan scripts: {e}")
    
    return jsonify(get_scripts())

@blueprint.route('/scripts/create', methods=['POST'])
#@login_required
def create_script():
    """Crée un nouveau script"""
    script_name = request.form.get('script_name')
    description = request.form.get('description')
    
    if not script_name:
        return jsonify({'success': False, 'message': 'Nom requis'}), 400
    
    # Créer le fichier dans le dossier scripts
    scripts_dir = _ensure_scripts_dir()
    script_filename = script_name if script_name.endswith('.py') else f'{script_name}.py'
    script_path = os.path.join(scripts_dir, script_filename)
    
    # Créer le fichier avec un template
    if not os.path.exists(script_path):
        with open(script_path, 'w', encoding='utf-8') as f:
            f.write('#!/usr/bin/env python3\n')
            f.write('# -*- coding: utf-8 -*-\n\n')
            if description:
                f.write(f'"""\n{description}\n"""\n\n')
            f.write('def main():\n')
            f.write('    print("Hello from ' + script_name + '")\n\n')
            f.write('if __name__ == "__main__":\n')
            f.write('    main()\n')
    
    # Enregistrer dans la base
    result = register_script('global', script_name, script_path, description, 'python3')
    
    return jsonify(result)

@blueprint.route('/scripts/<int:script_id>/content', methods=['GET'])
#@login_required
def get_script_content(script_id):
    """Récupère le contenu d'un script"""
    script_result = get_script(script_id)
    if not script_result['success']:
        return jsonify(script_result), 404
    
    script_path = script_result['script']['script_path']
    
    try:
        with open(script_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return jsonify({'success': True, 'content': content})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/scripts/<int:script_id>/save', methods=['POST'])
#@login_required
def save_script_content(script_id):
    """Sauvegarde le contenu d'un script"""
    script_result = get_script(script_id)
    if not script_result['success']:
        return jsonify(script_result), 404
    
    script_path = script_result['script']['script_path']
    content = request.form.get('content')
    python_env_id = request.form.get('python_env_id', '')
    
    if content is None:
        return jsonify({'success': False, 'message': 'Contenu requis'}), 400
    
    try:
        with open(script_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Mettre à jour l'environnement Python
        from .script_manager import update_script
        env_id = int(python_env_id) if python_env_id else None
        update_script(script_id, python_env_id=env_id)
        
        # Sauvegarder une nouvelle version
        from .script_manager import save_script_version
        save_script_version(script_id, content, "Sauvegarde manuelle")
        
        return jsonify({'success': True, 'message': 'Script sauvegardé'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/scripts/<int:script_id>/versions', methods=['GET'])
#@login_required
def get_script_versions_route(script_id):
    """Récupère les versions d'un script"""
    return jsonify(get_script_versions(script_id))

@blueprint.route('/scripts/<int:script_id>/versions/<int:version_id>/revert', methods=['POST'])
#@login_required
def revert_script_version_route(script_id, version_id):
    """Restaure une version précédente"""
    version_result = get_script_version(version_id)
    if not version_result['success']:
        return jsonify(version_result), 404
    
    version = version_result['version']
    
    # Récupérer le chemin du script
    script_result = get_script(script_id)
    if not script_result['success']:
        return jsonify(script_result), 404
    
    script_path = script_result['script']['script_path']
    
    try:
        # Écrire le contenu de la version dans le fichier
        with open(script_path, 'w', encoding='utf-8') as f:
            f.write(version['content'])
            
        # Créer une nouvelle version pour marquer le revert
        save_script_version(script_id, version['content'], f"Restauration de la version {version['version_number']}")
        
        return jsonify({'success': True, 'message': 'Version restaurée'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@blueprint.route('/scripts/upcoming', methods=['GET'])
#@login_required
def get_upcoming_executions():
    """Récupère les prochaines exécutions planifiées"""
    return jsonify(get_schedules(None, True))

# ============================================================================
# Routes de Gestion des Environnements Python
# ============================================================================

@blueprint.route('/python-envs-page', methods=['GET'])
#@login_required
def python_envs_page():
    """Page de gestion des environnements Python"""
    return render_template('flaskcode/python_envs.html')

@blueprint.route('/python-envs', methods=['GET'])
#@login_required
def list_python_envs():
    """Liste tous les environnements Python"""
    from .python_env_manager import list_envs
    return jsonify(list_envs())

@blueprint.route('/python-envs', methods=['POST'])
#@login_required
def create_python_env():
    """Crée un nouvel environnement Python"""
    from .python_env_manager import create_venv
    
    name = request.form.get('name', '').strip()
    python_version = request.form.get('python_version', 'python3')
    
    if not name:
        return jsonify({'success': False, 'message': 'Nom requis'}), 400
    
    return jsonify(create_venv(name, python_version))

@blueprint.route('/python-envs/<int:env_id>', methods=['GET'])
#@login_required
def get_python_env(env_id):
    """Récupère un environnement Python"""
    from .python_env_manager import get_env
    return jsonify(get_env(env_id))

@blueprint.route('/python-envs/<int:env_id>', methods=['DELETE'])
#@login_required
def delete_python_env(env_id):
    """Supprime un environnement Python"""
    from .python_env_manager import delete_env
    return jsonify(delete_env(env_id))

@blueprint.route('/python-envs/<int:env_id>/packages', methods=['GET'])
#@login_required
def list_env_packages(env_id):
    """Liste les packages d'un environnement"""
    from .python_env_manager import list_packages
    return jsonify(list_packages(env_id))

@blueprint.route('/python-envs/<int:env_id>/packages', methods=['POST'])
#@login_required
def install_env_package(env_id):
    """Installe un package dans un environnement"""
    from .python_env_manager import install_package
    
    package_name = request.form.get('package_name', '').strip()
    if not package_name:
        return jsonify({'success': False, 'message': 'Nom du package requis'}), 400
    
    return jsonify(install_package(env_id, package_name))

@blueprint.route('/python-envs/<int:env_id>/packages/<package_name>', methods=['DELETE'])
#@login_required
def uninstall_env_package(env_id, package_name):
    """Désinstalle un package d'un environnement"""
    from .python_env_manager import uninstall_package
    return jsonify(uninstall_package(env_id, package_name))

@blueprint.route('/python-envs/<int:env_id>/upgrade-pip', methods=['POST'])
#@login_required
def upgrade_env_pip(env_id):
    """Met à jour pip dans un environnement"""
    from .python_env_manager import upgrade_pip
    return jsonify(upgrade_pip(env_id))

# ============================================================================
# Routes d'Autocomplétion Python
# ============================================================================

@blueprint.route('/python/analyze', methods=['POST'])
#@login_required
def analyze_python_code():
    """Analyse le code Python pour l'autocomplétion"""
    from .python_autocomplete import analyze_imports, extract_functions_and_classes
    
    code = request.form.get('code', '')
    action = request.form.get('action', 'imports')
    
    if action == 'imports':
        return jsonify(analyze_imports(code))
    elif action == 'definitions':
        return jsonify(extract_functions_and_classes(code))

@blueprint.route('/security/analyze', methods=['POST'])
#@login_required
def analyze_security():
    """Analyse le code pour les problèmes de sécurité"""
    from .security_analyzer import SecurityAnalyzer
    
    code = request.form.get('code', '')
    filename = request.form.get('filename', '<string>')
    
    analyzer = SecurityAnalyzer()
    result = analyzer.analyze_code(code, filename)
    
    return jsonify(result)

@blueprint.route('/python/suggestions', methods=['POST'])
#@login_required
def get_python_suggestions():
    """Génère des suggestions d'autocomplétion"""
    from .python_autocomplete import get_suggestions
    
    code = request.form.get('code', '')
    cursor_position = request.form.get('cursor_position', 0, type=int)
    
    return jsonify(get_suggestions(code, cursor_position))

@blueprint.route('/python/module/<module_name>', methods=['GET'])
#@login_required
def get_module_info(module_name):
    """Récupère les informations d'un module"""
    from .python_autocomplete import get_module_members
    
    return jsonify(get_module_members(module_name))


# ============================================================================
# Routes d'Analyse d'Erreurs Python
# ============================================================================

@blueprint.route('/python/errors/analyze', methods=['POST'])
#@login_required
def analyze_python_errors():
    """Analyse le code Python pour détecter les erreurs"""
    from .error_analyzer import ErrorAnalyzer
    
    code = request.form.get('code', '')
    filename = request.form.get('filename', '<string>')
    
    if not code:
        return jsonify({'success': False, 'message': 'Code requis'}), 400
    
    analyzer = ErrorAnalyzer()
    result = analyzer.analyze_code(code, filename)
    
    return jsonify(result)

@blueprint.route('/python/errors/analyze-file', methods=['POST'])
#@login_required
def analyze_file_errors():
    """Analyse un fichier Python pour détecter les erreurs"""
    from .error_analyzer import analyze_file
    
    file_path = request.form.get('file_path', '')
    if not file_path:
        return jsonify({'success': False, 'message': 'Chemin de fichier requis'}), 400
    
    # Construire le chemin complet
    full_path = os.path.join(g.flaskcode_resource_basepath, file_path)
    
    result = analyze_file(full_path)
    return jsonify(result)

@blueprint.route('/python/errors/summary', methods=['POST'])
#@login_required
def get_errors_summary():
    """Génère un résumé des erreurs"""
    from .error_analyzer import get_error_summary
    
    errors = request.json.get('errors', [])
    warnings = request.json.get('warnings', [])
    
    summary = get_error_summary(errors, warnings)
    return jsonify(summary)

@blueprint.route('/<app_name>/analyze-project', methods=['POST'])
def analyze_project_route(app_name):
    """Analyse complète du projet (erreurs + sécurité)"""
    try:
        from .project_analyzer import analyze_project_path
        
        app_path = _app_dir(app_name)
        if not os.path.isdir(app_path):
            return jsonify({'success': False, 'message': 'Application non trouvée'}), 404
        
        result = analyze_project_path(app_path)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ============================================================================
# API Simplifiée pour Exécution de Scripts (avec authentification)
# ============================================================================

@blueprint.route('/api/scripts/execute/<script_name>', methods=['POST'])
#@login_required
def api_execute_script_by_name(script_name):
    """API simplifiée pour exécuter un script par son nom
    
    Usage:
        POST /api/scripts/execute/mon_script
        Headers: Cookie avec session
        Body (optionnel): {"args": ["arg1", "arg2"]}
    """
    # Trouver le script par nom
    scripts_result = get_scripts()
    if not scripts_result['success']:
        return jsonify({'success': False, 'message': 'Erreur de récupération'}), 500
    
    script = next((s for s in scripts_result['scripts'] if s['script_name'] == script_name), None)
    if not script:
        return jsonify({'success': False, 'message': f'Script "{script_name}" non trouvé'}), 404
    
    # Récupérer les arguments
    args = None
    if request.is_json:
        data = request.get_json()
        args = data.get('args')
    elif request.form:
        args_str = request.form.get('args')
        if args_str:
            try:
                args = json.loads(args_str) if args_str.startswith('[') else args_str
            except:
                pass
    
    # Exécuter
    triggered_by = session.get('username', 'api')
    result = execute_script(script['id'], args, triggered_by)
    
    return jsonify(result)

@blueprint.route('/api/scripts/execute/<int:script_id>', methods=['POST'])
#@login_required
def api_execute_script_by_id(script_id):
    """API simplifiée pour exécuter un script par son ID
    
    Usage:
        POST /api/scripts/execute/1
        Headers: Cookie avec session
        Body (optionnel): {"args": ["arg1", "arg2"]}
    """
    # Récupérer les arguments
    args = None
    if request.is_json:
        data = request.get_json()
        args = data.get('args')
    elif request.form:
        args_str = request.form.get('args')
        if args_str:
            try:
                args = json.loads(args_str) if args_str.startswith('[') else args_str
            except:
                pass
    
    # Exécuter
    triggered_by = session.get('username', 'api')
    result = execute_script(script_id, args, triggered_by)
    
    return jsonify(result)

@blueprint.route('/api/scripts/list', methods=['GET'])
#@login_required
def api_list_scripts():
    """API pour lister tous les scripts
    
    Usage:
        GET /api/scripts/list
        Headers: Cookie avec session
    """
    return jsonify(get_scripts())

@blueprint.route('/api/scripts/status/<int:script_id>', methods=['GET'])
#@login_required
def api_script_status(script_id):
    """API pour obtenir le statut d'un script
    
    Usage:
        GET /api/scripts/status/1
        Headers: Cookie avec session
    """
    script_result = get_script(script_id)
    if not script_result['success']:
        return jsonify(script_result), 404
    
    # Récupérer les dernières exécutions
    executions_result = get_executions(script_id, 5)
    
    # Récupérer les planifications
    schedules_result = get_schedules(script_id, True)
    
    return jsonify({
        'success': True,
        'script': script_result['script'],
        'recent_executions': executions_result.get('executions', []),
        'schedules': schedules_result.get('schedules', [])
    })


@blueprint.route('/permissions', methods=['GET'])
#@admin_required
def permissions_manager():
    """Page de gestion des permissions (admin uniquement)"""
    return render_template('flaskcode/permissions.html')

@blueprint.route('/documentation', methods=['GET'])
def documentation():
    """Page de documentation complète"""
    return render_template('flaskcode/documentation.html')

@blueprint.route('/users/<int:user_id>/permissions', methods=['POST'])
#@admin_required
def set_user_permissions(user_id):
    """Définit les permissions d'un utilisateur (admin uniquement)"""
    from .auth import set_permission
    
    app_name = request.form.get('app_name')
    can_read = request.form.get('can_read', 'false').lower() == 'true'
    can_write = request.form.get('can_write', 'false').lower() == 'true'
    can_execute = request.form.get('can_execute', 'false').lower() == 'true'
    can_delete = request.form.get('can_delete', 'false').lower() == 'true'
    
    return jsonify(set_permission(user_id, app_name, can_read, can_write, can_execute, can_delete))

@blueprint.route('/users/<int:user_id>/permissions', methods=['GET'])
#@login_required
def get_user_permissions(user_id):
    """Récupère les permissions d'un utilisateur"""
    from .auth import get_user_permissions as get_perms
    return jsonify(get_perms(user_id))

@blueprint.route('/apps/accessible', methods=['GET'])
#@login_required
def accessible_apps():
    """Page de consultation des applications accessibles"""
    return render_template('flaskcode/accessible_apps.html')


# ============================================================================
# Routes du Gestionnaire de Sécurité
# ============================================================================

@blueprint.route('/security-manager')
def security_manager():
    """Page du gestionnaire de sécurité"""
    return render_template('flaskcode/security_manager.html')

@blueprint.route('/security/rules', methods=['GET'])
def get_security_rules():
    """Récupère les règles de sécurité"""
    try:
        rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return jsonify({'success': True, 'rules': data.get('rules', [])})
        else:
            return jsonify({'success': True, 'rules': []})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/security/rules', methods=['POST'])
def save_security_rules():
    """Sauvegarde les règles de sécurité"""
    try:
        data = request.get_json()
        rules = data.get('rules', [])
        
        rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        with open(rules_file, 'w', encoding='utf-8') as f:
            json.dump({'rules': rules}, f, indent=2, ensure_ascii=False)
        
        return jsonify({'success': True, 'message': 'Règles sauvegardées'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/security/analysis-rules', methods=['GET'])
def get_analysis_rules():
    """Récupère les patterns d'analyse"""
    try:
        rules_file = os.path.join(os.path.dirname(__file__), 'analysis_rules.json')
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return jsonify({'success': True, 'patterns': data.get('patterns', [])})
        else:
            return jsonify({'success': True, 'patterns': []})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/security/analysis-rules', methods=['POST'])
def save_analysis_rules():
    """Sauvegarde les patterns d'analyse"""
    try:
        data = request.get_json()
        patterns = data.get('patterns', [])
        
        rules_file = os.path.join(os.path.dirname(__file__), 'analysis_rules.json')
        with open(rules_file, 'w', encoding='utf-8') as f:
            json.dump({'patterns': patterns}, f, indent=2, ensure_ascii=False)
        
        return jsonify({'success': True, 'message': 'Patterns sauvegardés'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/security/config', methods=['GET'])
def get_security_config():
    """Récupère la configuration de sécurité"""
    try:
        config_file = os.path.join(os.path.dirname(__file__), 'security_config.json')
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                return jsonify({'success': True, 'config': config})
        else:
            # Configuration par défaut
            default_config = {
                'security_level': 'medium',
                'scan_frequency': 'on_save',
                'notify_critical': True,
                'notify_high': True,
                'notify_medium': False,
                'block_on_critical': True,
                'block_on_high': False,
                'generate_reports': True,
                'report_format': 'html'
            }
            return jsonify({'success': True, 'config': default_config})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/security/config', methods=['POST'])
def save_security_config():
    """Sauvegarde la configuration de sécurité"""
    try:
        config = request.get_json()
        
        config_file = os.path.join(os.path.dirname(__file__), 'security_config.json')
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        
        return jsonify({'success': True, 'message': 'Configuration sauvegardée'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/security/sources', methods=['GET'])
def get_security_sources():
    """Récupère les sources web configurées"""
    try:
        sources_file = os.path.join(os.path.dirname(__file__), 'security_sources.json')
        if os.path.exists(sources_file):
            with open(sources_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return jsonify({'success': True, 'sources': data.get('sources', [])})
        else:
            return jsonify({'success': True, 'sources': []})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/security/update-from-url', methods=['POST'])
def update_from_url():
    """Met à jour les règles depuis une URL"""
    import time
    
    try:
        data = request.get_json()
        url = data.get('url', '')
        rule_type = data.get('type', 'security')
        
        if not url:
            return jsonify({'success': False, 'message': 'URL requise'}), 400
        
        start_time = time.time()
        
        # Télécharger le contenu
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            content = response.text
        except requests.exceptions.RequestException as e:
            return jsonify({
                'success': False, 
                'message': f'Erreur de téléchargement: {str(e)}'
            }), 400
        
        # Parser le contenu selon le type
        rules_count = 0
        
        if rule_type == 'security':
            # Essayer de parser comme JSON
            try:
                json_data = json.loads(content)
                if 'rules' in json_data:
                    rules = json_data['rules']
                    rules_count = len(rules)
                    
                    # Sauvegarder
                    rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
                    with open(rules_file, 'w', encoding='utf-8') as f:
                        json.dump({'rules': rules}, f, indent=2, ensure_ascii=False)
                else:
                    return jsonify({
                        'success': False,
                        'message': 'Format JSON invalide: clé "rules" manquante'
                    }), 400
            except json.JSONDecodeError:
                # Si ce n'est pas du JSON, extraire les patterns du texte
                # (implémentation basique pour les fichiers texte)
                return jsonify({
                    'success': False,
                    'message': 'Le contenu doit être au format JSON avec une clé "rules"'
                }), 400
        
        elif rule_type == 'analysis':
            # Essayer de parser comme JSON
            try:
                json_data = json.loads(content)
                if 'patterns' in json_data:
                    patterns = json_data['patterns']
                    rules_count = len(patterns)
                    
                    # Sauvegarder
                    rules_file = os.path.join(os.path.dirname(__file__), 'analysis_rules.json')
                    with open(rules_file, 'w', encoding='utf-8') as f:
                        json.dump({'patterns': patterns}, f, indent=2, ensure_ascii=False)
                else:
                    return jsonify({
                        'success': False,
                        'message': 'Format JSON invalide: clé "patterns" manquante'
                    }), 400
            except json.JSONDecodeError:
                return jsonify({
                    'success': False,
                    'message': 'Le contenu doit être au format JSON avec une clé "patterns"'
                }), 400
        
        duration = time.time() - start_time
        
        return jsonify({
            'success': True,
            'message': f'{rules_count} règles importées avec succès',
            'rules_count': rules_count,
            'duration': round(duration, 2)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erreur: {str(e)}'
        }), 500

@blueprint.route('/security/update-rules', methods=['POST'])
def update_security_rules_complete():
    """
    Met à jour les règles avec validation complète
    Processus: Récupération → Vérification → Correction → Comparaison → Import
    """
    from .rule_validator import process_import
    
    try:
        # Récupérer les données
        data = request.get_json()
        rule_type = data.get('type', 'security')
        mode = data.get('mode', 'merge')  # merge, replace, add_only
        rules_data = data.get('data', {})
        
        # Charger les règles existantes
        if rule_type == 'security':
            rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        else:
            rules_file = os.path.join(os.path.dirname(__file__), 'analysis_rules.json')
        
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        else:
            existing_data = {'rules': []} if rule_type == 'security' else {'patterns': []}
        
        # Processus complet d'import
        result = process_import(rules_data, existing_data, rule_type, mode)
        
        if result['success']:
            # Sauvegarder
            with open(rules_file, 'w', encoding='utf-8') as f:
                json.dump(result['data'], f, indent=2, ensure_ascii=False)
            
            return jsonify({
                'success': True,
                'message': result['message'],
                'stats': result['stats'],
                'warnings': result['warnings']
            })
        else:
            return jsonify({
                'success': False,
                'message': result['message'],
                'errors': result['errors'],
                'warnings': result['warnings']
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erreur: {str(e)}'
        }), 500

@blueprint.route('/security/rules-status', methods=['GET'])
def get_rules_status():
    """Récupérer l'état des règles de sécurité et d'analyse"""
    from pathlib import Path
    
    try:
        # Chemin vers les fichiers de règles
        security_rules_path = Path(__file__).parent / 'security_rules.json'
        analysis_rules_path = Path(__file__).parent / 'analysis_rules.json'
        
        security_count = 0
        analysis_count = 0
        last_update = None
        
        # Compter les règles de sécurité
        if security_rules_path.exists():
            with open(security_rules_path, 'r', encoding='utf-8') as f:
                security_rules = json.load(f)
                security_count = len(security_rules.get('rules', []))
            last_update = security_rules_path.stat().st_mtime
        
        # Compter les règles d'analyse
        if analysis_rules_path.exists():
            with open(analysis_rules_path, 'r', encoding='utf-8') as f:
                analysis_rules = json.load(f)
                analysis_count = len(analysis_rules.get('patterns', []))
        
        return jsonify({
            'success': True,
            'security_rules_count': security_count,
            'analysis_patterns_count': analysis_count,
            'last_update': last_update
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        })

@blueprint.route('/security/python-versions', methods=['GET'])
def get_python_versions():
    """Récupérer les informations sur les versions Python"""
    versions = [
        {
            'version': '3.13',
            'status': 'Stable',
            'support_end': 'Octobre 2029',
            'recommended': True,
            'deprecated': False,
            'vulnerabilities': []
        },
        {
            'version': '3.12',
            'status': 'Stable',
            'support_end': 'Octobre 2028',
            'recommended': True,
            'deprecated': False,
            'vulnerabilities': []
        },
        {
            'version': '3.11',
            'status': 'Stable',
            'support_end': 'Octobre 2027',
            'recommended': False,
            'deprecated': False,
            'vulnerabilities': []
        },
        {
            'version': '3.10',
            'status': 'Maintenance',
            'support_end': 'Octobre 2026',
            'recommended': False,
            'deprecated': False,
            'vulnerabilities': []
        },
        {
            'version': '3.9',
            'status': 'Maintenance',
            'support_end': 'Octobre 2025',
            'recommended': False,
            'deprecated': False,
            'vulnerabilities': ['CVE-2023-XXXX']
        },
        {
            'version': '3.8',
            'status': 'Fin de vie',
            'support_end': 'Octobre 2024 (terminé)',
            'recommended': False,
            'deprecated': True,
            'vulnerabilities': ['CVE-2023-XXXX', 'CVE-2022-YYYY']
        },
        {
            'version': '3.7',
            'status': 'Fin de vie',
            'support_end': 'Juin 2023 (terminé)',
            'recommended': False,
            'deprecated': True,
            'vulnerabilities': ['CVE-2023-XXXX', 'CVE-2022-YYYY', 'CVE-2021-ZZZZ']
        },
        {
            'version': '2.7',
            'status': 'Fin de vie',
            'support_end': 'Janvier 2020 (terminé)',
            'recommended': False,
            'deprecated': True,
            'vulnerabilities': ['Nombreuses vulnérabilités connues']
        }
    ]
    
    return jsonify({
        'success': True,
        'versions': versions
    })


# ============================================================================
# Routes API d'Import de Règles (Simplifiées et Fonctionnelles)
# ============================================================================

@blueprint.route('/api/security/rules', methods=['GET'])
def api_get_security_rules():
    """API: Récupère toutes les règles de sécurité"""
    try:
        rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return jsonify({
                    'success': True,
                    'rules': data.get('rules', []),
                    'total': len(data.get('rules', []))
                })
        return jsonify({'success': True, 'rules': [], 'total': 0})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/analysis/patterns', methods=['GET'])
def api_get_analysis_patterns():
    """API: Récupère tous les patterns d'analyse"""
    try:
        patterns_file = os.path.join(os.path.dirname(__file__), 'analysis_rules.json')
        if os.path.exists(patterns_file):
            with open(patterns_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return jsonify({
                    'success': True,
                    'patterns': data.get('patterns', []),
                    'total': len(data.get('patterns', []))
                })
        return jsonify({'success': True, 'patterns': [], 'total': 0})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/security/import', methods=['POST'])
def api_import_security_rules():
    """API: Importe des règles de sécurité avec validation"""
    from .rule_validator import process_import
    
    try:
        data = request.get_json()
        mode = data.get('mode', 'merge')
        rules = data.get('rules', [])
        
        if not rules:
            return jsonify({'success': False, 'message': 'Aucune règle fournie'}), 400
        
        # Charger les règles existantes
        rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        else:
            existing_data = {'rules': []}
        
        # Processus d'import
        result = process_import(
            {'rules': rules},
            existing_data,
            'security',
            mode
        )
        
        if result['success']:
            # Sauvegarder
            with open(rules_file, 'w', encoding='utf-8') as f:
                json.dump(result['data'], f, indent=2, ensure_ascii=False)
            
            return jsonify({
                'success': True,
                'message': result['message'],
                'stats': result['stats'],
                'warnings': result['warnings']
            })
        else:
            return jsonify({
                'success': False,
                'message': result['message'],
                'errors': result['errors']
            }), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/analysis/import', methods=['POST'])
def api_import_analysis_patterns():
    """API: Importe des patterns d'analyse avec validation"""
    from .rule_validator import process_import
    
    try:
        data = request.get_json()
        mode = data.get('mode', 'merge')
        patterns = data.get('patterns', [])
        
        if not patterns:
            return jsonify({'success': False, 'message': 'Aucun pattern fourni'}), 400
        
        # Charger les patterns existants
        patterns_file = os.path.join(os.path.dirname(__file__), 'analysis_rules.json')
        if os.path.exists(patterns_file):
            with open(patterns_file, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        else:
            existing_data = {'patterns': []}
        
        # Processus d'import
        result = process_import(
            {'patterns': patterns},
            existing_data,
            'analysis',
            mode
        )
        
        if result['success']:
            # Sauvegarder
            with open(patterns_file, 'w', encoding='utf-8') as f:
                json.dump(result['data'], f, indent=2, ensure_ascii=False)
            
            return jsonify({
                'success': True,
                'message': result['message'],
                'stats': result['stats'],
                'warnings': result['warnings']
            })
        else:
            return jsonify({
                'success': False,
                'message': result['message'],
                'errors': result['errors']
            }), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/security/import-file', methods=['POST'])
def api_import_security_file():
    """API: Importe des règles depuis un fichier JSON complet"""
    from .rule_validator import process_import
    
    try:
        data = request.get_json()
        mode = data.get('mode', 'merge')
        file_data = data.get('data', {})
        
        if not file_data or 'rules' not in file_data:
            return jsonify({'success': False, 'message': 'Format de fichier invalide'}), 400
        
        # Charger les règles existantes
        rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        else:
            existing_data = {'rules': []}
        
        # Processus d'import
        result = process_import(file_data, existing_data, 'security', mode)
        
        if result['success']:
            # Sauvegarder
            with open(rules_file, 'w', encoding='utf-8') as f:
                json.dump(result['data'], f, indent=2, ensure_ascii=False)
            
            return jsonify({
                'success': True,
                'message': result['message'],
                'stats': result['stats']
            })
        else:
            return jsonify({
                'success': False,
                'message': result['message']
            }), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/security/validate', methods=['POST'])
def api_validate_security_rules():
    """API: Valide des règles sans les importer"""
    from .rule_validator import RuleValidator
    
    try:
        data = request.get_json()
        rules = data.get('rules', [])
        
        if not rules:
            return jsonify({'success': False, 'message': 'Aucune règle fournie'}), 400
        
        valid_rules = []
        invalid_rules = []
        
        for i, rule in enumerate(rules):
            is_valid, formatted, errors = RuleValidator.validate_and_format(rule)
            if is_valid:
                valid_rules.append(formatted)
            else:
                invalid_rules.append({
                    'index': i,
                    'id': rule.get('id', 'unknown'),
                    'errors': errors
                })
        
        return jsonify({
            'success': True,
            'valid_count': len(valid_rules),
            'invalid_count': len(invalid_rules),
            'valid_rules': valid_rules,
            'invalid_rules': invalid_rules
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/analysis/validate', methods=['POST'])
def api_validate_analysis_patterns():
    """API: Valide des patterns sans les importer"""
    from .rule_validator import PatternValidator
    
    try:
        data = request.get_json()
        patterns = data.get('patterns', [])
        
        if not patterns:
            return jsonify({'success': False, 'message': 'Aucun pattern fourni'}), 400
        
        valid_patterns = []
        invalid_patterns = []
        
        for i, pattern in enumerate(patterns):
            is_valid, formatted, errors = PatternValidator.validate_and_format(pattern)
            if is_valid:
                valid_patterns.append(formatted)
            else:
                invalid_patterns.append({
                    'index': i,
                    'id': pattern.get('id', 'unknown'),
                    'errors': errors
                })
        
        return jsonify({
            'success': True,
            'valid_count': len(valid_patterns),
            'invalid_count': len(invalid_patterns),
            'valid_patterns': valid_patterns,
            'invalid_patterns': invalid_patterns
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


# ============================================================================
# Routes API de Gestion des Sources
# ============================================================================

@blueprint.route('/api/sources', methods=['GET'])
def api_get_sources():
    """API: Récupère toutes les sources configurées"""
    try:
        sources_file = os.path.join(os.path.dirname(__file__), 'security_sources.json')
        if os.path.exists(sources_file):
            with open(sources_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return jsonify({
                    'success': True,
                    'sources': data.get('sources', []),
                    'total': len(data.get('sources', []))
                })
        return jsonify({'success': True, 'sources': [], 'total': 0})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/sources', methods=['POST'])
def api_add_source():
    """API: Ajoute une nouvelle source"""
    try:
        new_source = request.get_json()
        
        # Validation
        required = ['name', 'type']
        for field in required:
            if field not in new_source:
                return jsonify({'success': False, 'message': f'Champ requis: {field}'}), 400
        
        # Charger les sources existantes
        sources_file = os.path.join(os.path.dirname(__file__), 'security_sources.json')
        if os.path.exists(sources_file):
            with open(sources_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                sources = data.get('sources', [])
        else:
            sources = []
        
        # Ajouter la nouvelle source
        sources.append({
            'name': new_source['name'],
            'type': new_source['type'],
            'url': new_source.get('url', ''),
            'description': new_source.get('description', ''),
            'enabled': new_source.get('enabled', True)
        })
        
        # Sauvegarder
        with open(sources_file, 'w', encoding='utf-8') as f:
            json.dump({'sources': sources}, f, indent=2, ensure_ascii=False)
        
        return jsonify({
            'success': True,
            'message': 'Source ajoutée',
            'total': len(sources)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/sources/<int:index>', methods=['DELETE'])
def api_delete_source(index):
    """API: Supprime une source"""
    try:
        sources_file = os.path.join(os.path.dirname(__file__), 'security_sources.json')
        if os.path.exists(sources_file):
            with open(sources_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                sources = data.get('sources', [])
        else:
            return jsonify({'success': False, 'message': 'Aucune source'}), 404
        
        if 0 <= index < len(sources):
            deleted = sources.pop(index)
            
            # Sauvegarder
            with open(sources_file, 'w', encoding='utf-8') as f:
                json.dump({'sources': sources}, f, indent=2, ensure_ascii=False)
            
            return jsonify({
                'success': True,
                'message': f"Source '{deleted['name']}' supprimée",
                'total': len(sources)
            })
        else:
            return jsonify({'success': False, 'message': 'Index invalide'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/sources/<int:index>/toggle', methods=['POST'])
def api_toggle_source(index):
    """API: Active/Désactive une source"""
    try:
        sources_file = os.path.join(os.path.dirname(__file__), 'security_sources.json')
        if os.path.exists(sources_file):
            with open(sources_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                sources = data.get('sources', [])
        else:
            return jsonify({'success': False, 'message': 'Aucune source'}), 404
        
        if 0 <= index < len(sources):
            sources[index]['enabled'] = not sources[index].get('enabled', True)
            
            # Sauvegarder
            with open(sources_file, 'w', encoding='utf-8') as f:
                json.dump({'sources': sources}, f, indent=2, ensure_ascii=False)
            
            status = "activée" if sources[index]['enabled'] else "désactivée"
            return jsonify({
                'success': True,
                'message': f"Source {status}",
                'enabled': sources[index]['enabled']
            })
        else:
            return jsonify({'success': False, 'message': 'Index invalide'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/sources/<int:index>', methods=['PUT'])
def api_update_source(index):
    """API: Met à jour une source existante"""
    try:
        updated_source = request.get_json()
        
        sources_file = os.path.join(os.path.dirname(__file__), 'security_sources.json')
        if os.path.exists(sources_file):
            with open(sources_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                sources = data.get('sources', [])
        else:
            return jsonify({'success': False, 'message': 'Aucune source'}), 404
        
        if 0 <= index < len(sources):
            # Mettre à jour la source
            sources[index].update({
                'name': updated_source.get('name', sources[index]['name']),
                'type': updated_source.get('type', sources[index]['type']),
                'url': updated_source.get('url', sources[index].get('url', '')),
                'description': updated_source.get('description', sources[index].get('description', '')),
                'enabled': updated_source.get('enabled', sources[index].get('enabled', True))
            })
            
            # Sauvegarder
            with open(sources_file, 'w', encoding='utf-8') as f:
                json.dump({'sources': sources}, f, indent=2, ensure_ascii=False)
            
            return jsonify({
                'success': True,
                'message': 'Source mise à jour',
                'source': sources[index]
            })
        else:
            return jsonify({'success': False, 'message': 'Index invalide'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/security/rules/<rule_id>', methods=['DELETE'])
def api_delete_security_rule(rule_id):
    """API: Supprime une règle de sécurité"""
    try:
        rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                rules = data.get('rules', [])
        else:
            return jsonify({'success': False, 'message': 'Aucune règle'}), 404
        
        initial_count = len(rules)
        rules = [r for r in rules if r.get('id') != rule_id.upper()]
        
        if len(rules) < initial_count:
            # Sauvegarder
            with open(rules_file, 'w', encoding='utf-8') as f:
                json.dump({'rules': rules, 'total': len(rules)}, f, indent=2, ensure_ascii=False)
            
            return jsonify({
                'success': True,
                'message': f"Règle {rule_id} supprimée",
                'total': len(rules)
            })
        else:
            return jsonify({'success': False, 'message': 'Règle non trouvée'}), 404
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/analysis/patterns/<pattern_id>', methods=['DELETE'])
def api_delete_analysis_pattern(pattern_id):
    """API: Supprime un pattern d'analyse"""
    try:
        patterns_file = os.path.join(os.path.dirname(__file__), 'analysis_rules.json')
        if os.path.exists(patterns_file):
            with open(patterns_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                patterns = data.get('patterns', [])
        else:
            return jsonify({'success': False, 'message': 'Aucun pattern'}), 404
        
        initial_count = len(patterns)
        patterns = [p for p in patterns if p.get('id') != pattern_id.upper()]
        
        if len(patterns) < initial_count:
            # Sauvegarder
            with open(patterns_file, 'w', encoding='utf-8') as f:
                json.dump({'patterns': patterns, 'total': len(patterns)}, f, indent=2, ensure_ascii=False)
            
            return jsonify({
                'success': True,
                'message': f"Pattern {pattern_id} supprimé",
                'total': len(patterns)
            })
        else:
            return jsonify({'success': False, 'message': 'Pattern non trouvé'}), 404
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/import/quick', methods=['POST'])
def api_quick_import():
    """API: Import rapide depuis les scripts existants"""
    try:
        data = request.get_json()
        import_type = data.get('type', 'all')  # all, base, alerts, bandit, pylint
        
        import subprocess
        
        if import_type == 'all' or import_type == 'base':
            result = subprocess.run(['python', 'import_all_rules.py'], 
                                  capture_output=True, text=True, timeout=30)
            if result.returncode != 0:
                return jsonify({'success': False, 'message': 'Erreur import base'}), 500
        
        if import_type == 'all' or import_type == 'alerts':
            result = subprocess.run(['python', 'import_alertes_erreurs.py'], 
                                  capture_output=True, text=True, timeout=30)
            if result.returncode != 0:
                return jsonify({'success': False, 'message': 'Erreur import alertes'}), 500
        
        if import_type == 'all' or import_type == 'sources':
            result = subprocess.run(['python', 'import_depuis_sources.py'], 
                                  capture_output=True, text=True, timeout=30)
            if result.returncode != 0:
                return jsonify({'success': False, 'message': 'Erreur import sources'}), 500
        
        # Compter les règles finales
        rules = []
        patterns = []
        
        rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                rules = json.load(f).get('rules', [])
        
        patterns_file = os.path.join(os.path.dirname(__file__), 'analysis_rules.json')
        if os.path.exists(patterns_file):
            with open(patterns_file, 'r', encoding='utf-8') as f:
                patterns = json.load(f).get('patterns', [])
        
        return jsonify({
            'success': True,
            'message': 'Import rapide terminé',
            'stats': {
                'security_rules': len(rules),
                'analysis_patterns': len(patterns),
                'total': len(rules) + len(patterns)
            }
        })
        
    except subprocess.TimeoutExpired:
        return jsonify({'success': False, 'message': 'Timeout'}), 500
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@blueprint.route('/api/import/standards', methods=['POST'])
def api_import_standards():
    """API: Import automatique depuis les standards de sécurité (CWE, CERT, OWASP, SANS)"""
    try:
        import time
        from datetime import datetime
        
        start_time = time.time()
        
        # Générer les règles directement
        all_rules = []
        
        # CWE MITRE Top 25
        cwe_rules = [
            {"id": "CWE-787", "name": "Out-of-bounds Write", "severity": "critical", "pattern": r"(strcpy|strcat|sprintf|gets)\s*\(", "description": "Écriture hors limites du buffer", "recommendation": "Utilisez des fonctions sécurisées comme strncpy, strncat, snprintf", "category": "memory", "source": "MITRE CWE"},
            {"id": "CWE-79", "name": "Cross-site Scripting (XSS)", "severity": "high", "pattern": r"(innerHTML|document\.write|eval)\s*\(", "description": "Injection de scripts malveillants", "recommendation": "Échappez toutes les entrées utilisateur", "category": "injection", "source": "MITRE CWE"},
            {"id": "CWE-89", "name": "SQL Injection", "severity": "critical", "pattern": r"(execute|executemany|cursor\.execute)\s*\([^?]*\+", "description": "Injection SQL", "recommendation": "Utilisez des requêtes paramétrées", "category": "injection", "source": "MITRE CWE"},
            {"id": "CWE-20", "name": "Improper Input Validation", "severity": "high", "pattern": r"request\.(args|form|json)\[.*\](?!\s*\.get)", "description": "Validation insuffisante des entrées", "recommendation": "Validez toutes les entrées utilisateur", "category": "validation", "source": "MITRE CWE"},
            {"id": "CWE-78", "name": "OS Command Injection", "severity": "critical", "pattern": r"(os\.system|subprocess\.call|subprocess\.run|exec|eval)\s*\([^)]*\+", "description": "Injection de commandes système", "recommendation": "Évitez d'exécuter des commandes shell", "category": "injection", "source": "MITRE CWE"},
            {"id": "CWE-125", "name": "Out-of-bounds Read", "severity": "high", "pattern": r"(\w+)\[(\w+)\](?!\s*=)(?!.*if.*len\()", "description": "Lecture hors limites", "recommendation": "Vérifiez les limites avant accès", "category": "memory", "source": "MITRE CWE"},
            {"id": "CWE-416", "name": "Use After Free", "severity": "critical", "pattern": r"del\s+(\w+).*\n.*\1", "description": "Utilisation après libération", "recommendation": "Ne réutilisez pas après suppression", "category": "memory", "source": "MITRE CWE"},
            {"id": "CWE-22", "name": "Path Traversal", "severity": "high", "pattern": r"(open|read|write)\s*\([^)]*\.\.", "description": "Accès non autorisé aux fichiers", "recommendation": "Validez tous les chemins", "category": "path", "source": "MITRE CWE"},
            {"id": "CWE-352", "name": "CSRF", "severity": "high", "pattern": r"@app\.route.*methods=\[.*POST.*\](?!.*csrf)", "description": "Cross-Site Request Forgery", "recommendation": "Implémentez des tokens CSRF", "category": "authentication", "source": "MITRE CWE"},
            {"id": "CWE-434", "name": "Unrestricted Upload", "severity": "critical", "pattern": r"\.save\(.*filename", "description": "Upload de fichiers dangereux", "recommendation": "Validez le type de fichier", "category": "upload", "source": "MITRE CWE"}
        ]
        
        # CERT Secure Coding
        cert_rules = [
            {"id": "CERT-PY01", "name": "Avoid pickle", "severity": "critical", "pattern": r"pickle\.(load|loads)\s*\(", "description": "pickle peut exécuter du code arbitraire", "recommendation": "Utilisez json", "category": "deserialization", "source": "CERT"},
            {"id": "CERT-PY02", "name": "Avoid eval/exec", "severity": "critical", "pattern": r"(eval|exec)\s*\(", "description": "eval/exec dangereux", "recommendation": "Utilisez ast.literal_eval", "category": "code_injection", "source": "CERT"},
            {"id": "CERT-PY03", "name": "Use secrets module", "severity": "medium", "pattern": r"import\s+random(?!.*secrets)", "description": "random non cryptographique", "recommendation": "Utilisez secrets", "category": "cryptography", "source": "CERT"},
            {"id": "CERT-PY04", "name": "No hardcoded passwords", "severity": "critical", "pattern": r"(password|passwd|pwd)\s*=\s*['\"][^'\"]+['\"]", "description": "Mots de passe en dur", "recommendation": "Utilisez des variables d'environnement", "category": "authentication", "source": "CERT"},
            {"id": "CERT-PY05", "name": "Validate file paths", "severity": "high", "pattern": r"open\s*\([^)]*request\.", "description": "Chemins non validés", "recommendation": "Validez tous les chemins", "category": "path", "source": "CERT"},
            {"id": "CERT-PY06", "name": "Secure SSL/TLS", "severity": "high", "pattern": r"ssl\.PROTOCOL_(SSLv2|SSLv3|TLSv1)(?!_[12])", "description": "SSL/TLS non sécurisé", "recommendation": "Utilisez TLS 1.2+", "category": "cryptography", "source": "CERT"},
            {"id": "CERT-PY07", "name": "Avoid shell=True", "severity": "critical", "pattern": r"subprocess\.(call|run|Popen).*shell\s*=\s*True", "description": "shell=True dangereux", "recommendation": "Utilisez shell=False", "category": "injection", "source": "CERT"},
            {"id": "CERT-PY08", "name": "Sanitize XML", "severity": "high", "pattern": r"(etree\.parse|etree\.fromstring|xml\.dom\.minidom\.parse)", "description": "Parsing XML non sécurisé", "recommendation": "Utilisez defusedxml", "category": "injection", "source": "CERT"}
        ]
        
        # OWASP Top 10
        owasp_rules = [
            {"id": "OWASP-A01", "name": "Broken Access Control", "severity": "critical", "pattern": r"@app\.route.*(?!.*@login_required)(?!.*@requires_auth)", "description": "Contrôle d'accès défaillant", "recommendation": "Implémentez des contrôles d'accès", "category": "authorization", "source": "OWASP"},
            {"id": "OWASP-A02", "name": "Cryptographic Failures", "severity": "critical", "pattern": r"(md5|sha1)\s*\(", "description": "Échecs cryptographiques", "recommendation": "Utilisez SHA-256 ou bcrypt", "category": "cryptography", "source": "OWASP"},
            {"id": "OWASP-A03", "name": "Injection", "severity": "critical", "pattern": r"(execute|query)\s*\([^)]*%s[^)]*%", "description": "Vulnérabilités d'injection", "recommendation": "Utilisez des requêtes paramétrées", "category": "injection", "source": "OWASP"},
            {"id": "OWASP-A04", "name": "Insecure Design", "severity": "high", "pattern": r"debug\s*=\s*True", "description": "Conception non sécurisée", "recommendation": "Désactivez debug en production", "category": "configuration", "source": "OWASP"},
            {"id": "OWASP-A05", "name": "Security Misconfiguration", "severity": "high", "pattern": r"SECRET_KEY\s*=\s*['\"](?:secret|default|changeme|test)['\"]", "description": "Mauvaise configuration", "recommendation": "Utilisez une clé forte", "category": "configuration", "source": "OWASP"},
            {"id": "OWASP-A06", "name": "Vulnerable Components", "severity": "high", "pattern": r"(Flask==0\.|Django==1\.|requests==2\.0)", "description": "Composants vulnérables", "recommendation": "Mettez à jour vos dépendances", "category": "dependencies", "source": "OWASP"},
            {"id": "OWASP-A07", "name": "Authentication Failures", "severity": "critical", "pattern": r"session\[.*\]\s*=.*(?!.*secure)", "description": "Échecs d'authentification", "recommendation": "Utilisez des sessions sécurisées", "category": "authentication", "source": "OWASP"},
            {"id": "OWASP-A08", "name": "Data Integrity Failures", "severity": "high", "pattern": r"(yaml\.load|yaml\.unsafe_load)\s*\(", "description": "Échecs d'intégrité", "recommendation": "Utilisez yaml.safe_load", "category": "deserialization", "source": "OWASP"},
            {"id": "OWASP-A09", "name": "Logging Failures", "severity": "medium", "pattern": r"except.*:\s*pass", "description": "Échecs de journalisation", "recommendation": "Loggez toutes les erreurs", "category": "logging", "source": "OWASP"},
            {"id": "OWASP-A10", "name": "SSRF", "severity": "high", "pattern": r"requests\.(get|post)\s*\([^)]*request\.", "description": "Server-Side Request Forgery", "recommendation": "Validez toutes les URLs", "category": "injection", "source": "OWASP"}
        ]
        
        # SANS Top 25
        sans_rules = [
            {"id": "SANS-01", "name": "Insecure Interaction", "severity": "high", "pattern": r"requests\.(get|post).*verify\s*=\s*False", "description": "Interaction non sécurisée", "recommendation": "Vérifiez les certificats SSL", "category": "network", "source": "SANS"},
            {"id": "SANS-02", "name": "Risky Resource Management", "severity": "medium", "pattern": r"open\([^)]*\)(?!\s*with)", "description": "Gestion risquée des ressources", "recommendation": "Utilisez 'with'", "category": "resource", "source": "SANS"},
            {"id": "SANS-03", "name": "Porous Defenses", "severity": "high", "pattern": r"@app\.route.*methods=\[.*DELETE.*\](?!.*auth)", "description": "Défenses poreuses", "recommendation": "Protégez les opérations destructives", "category": "authorization", "source": "SANS"}
        ]
        
        all_rules.extend(cwe_rules)
        all_rules.extend(cert_rules)
        all_rules.extend(owasp_rules)
        all_rules.extend(sans_rules)
        
        # Charger les règles existantes
        rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        existing_rules = []
        
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                existing_rules = data.get('rules', [])
        
        # Fusionner (éviter doublons)
        existing_ids = {rule['id'] for rule in existing_rules}
        new_rules = [rule for rule in all_rules if rule['id'] not in existing_ids]
        existing_rules.extend(new_rules)
        
        # Sauvegarder
        output_data = {
            'rules': existing_rules,
            'total': len(existing_rules),
            'last_updated': datetime.now().isoformat(),
            'sources': ['MITRE CWE', 'CERT', 'OWASP', 'SANS']
        }
        
        with open(rules_file, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        duration = round(time.time() - start_time, 2)
        
        return jsonify({
            'success': True,
            'message': 'Standards de sécurité importés avec succès',
            'rules_count': len(existing_rules),
            'new_rules': len(new_rules),
            'duration': duration,
            'standards': ['CWE MITRE Top 25', 'CERT Secure Coding', 'OWASP Top 10 2021', 'SANS Top 25']
        })
        
    except Exception as e:
        return jsonify({
            'success': False, 
            'message': f'Erreur: {str(e)}'
        }), 500


# ============================================================================
# Route d'Analyse de Sécurité pour les Scripts
# ============================================================================

@blueprint.route('/scripts/analyze-scripts', methods=['POST'])
def analyze_scripts_security():
    """Analyse la sécurité de tous les scripts"""
    try:
        from .security_analyzer import SecurityAnalyzer
        
        scripts_dir = _scripts_basepath()
        
        if not os.path.exists(scripts_dir):
            return jsonify({
                'success': False,
                'message': 'Dossier scripts non trouvé'
            }), 404
        
        # Créer l'analyseur avec configuration
        config_path = os.path.join(os.path.dirname(__file__), 'security_config.json')
        analyzer = SecurityAnalyzer(config_file=config_path)
        
        # Trouver tous les fichiers Python dans le dossier scripts
        python_files = []
        for root, dirs, files in os.walk(scripts_dir):
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['venv', '__pycache__']]
            for file in files:
                if file.endswith('.py'):
                    python_files.append(os.path.join(root, file))
        
        # Analyser chaque fichier
        all_issues = []
        security_stats = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0, 'total': 0}
        
        for filepath in python_files:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    code = f.read()
                
                result = analyzer.analyze_code(code, os.path.basename(filepath))
                
                if result['success']:
                    # Ajouter le nom du fichier
                    for issue in result['issues']:
                        issue['file'] = os.path.relpath(filepath, scripts_dir)
                        all_issues.append(issue)
                    
                    # Cumuler les stats
                    for severity in ['critical', 'high', 'medium', 'low']:
                        security_stats[severity] += result['stats'].get(severity, 0)
                    security_stats['total'] += result['stats'].get('total', 0)
            
            except Exception as e:
                print(f"Erreur lors de l'analyse de {filepath}: {e}")
                continue
        
        return jsonify({
            'success': True,
            'issues': all_issues,
            'stats': security_stats,
            'files_analyzed': len(python_files),
            'config': {
                'security_level': analyzer.config.get('security_level'),
                'rules_checked': len(analyzer.filtered_rules),
                'rules_total': len(analyzer.rules)
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erreur d\'analyse: {str(e)}'
        }), 500

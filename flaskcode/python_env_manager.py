"""
Gestionnaire d'environnements Python virtuels
"""
import os
import subprocess
import sys
import sqlite3
from threading import Lock
from pathlib import Path

DB_LOCK = Lock()

def _get_env_db_path():
    """Retourne le chemin de la base des environnements"""
    return os.path.join(os.getcwd(), 'flaskcode_python_envs.db')

def init_env_db():
    """Initialise la base de données des environnements"""
    db_path = _get_env_db_path()
    with DB_LOCK:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Table des environnements virtuels
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS python_envs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                path TEXT NOT NULL,
                python_version TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                is_active BOOLEAN DEFAULT 1
            )
        ''')
        
        # Table des packages installés
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS env_packages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                env_id INTEGER NOT NULL,
                package_name TEXT NOT NULL,
                version TEXT,
                installed_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (env_id) REFERENCES python_envs(id),
                UNIQUE(env_id, package_name)
            )
        ''')
        
        conn.commit()
        conn.close()

def create_venv(name, python_version='python3', base_path=None):
    """Crée un nouvel environnement virtuel"""
    if not base_path:
        base_path = os.path.join(os.getcwd(), 'python_envs')
    
    os.makedirs(base_path, exist_ok=True)
    env_path = os.path.join(base_path, name)
    
    if os.path.exists(env_path):
        return {'success': False, 'message': 'Environnement déjà existant'}
    
    try:
        # Trouver l'exécutable Python
        python_cmd = None
        
        # Sur Windows, essayer différentes variantes
        # Priorité : sys.executable (Python actuel), puis python, py, etc.
        if sys.platform == 'win32':
            candidates = [sys.executable, 'python', 'py', 'py -3']
            # Ajouter python_version seulement s'il est différent des standards
            if python_version not in ['python', 'python3', 'py']:
                candidates.insert(0, python_version)
        else:
            # Linux/Mac
            candidates = [sys.executable, 'python3', 'python']
            if python_version not in ['python', 'python3']:
                candidates.insert(0, python_version)
        
        for cmd in candidates:
            try:
                # Gérer les commandes avec espaces (comme 'py -3')
                if ' ' in cmd:
                    cmd_parts = cmd.split()
                    test_cmd = cmd_parts
                else:
                    test_cmd = [cmd]
                
                # Tester la version
                result = subprocess.run(
                    test_cmd + ['--version'],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                
                if result.returncode == 0:
                    # Vérifier que venv est disponible avec ce Python
                    venv_test = subprocess.run(
                        test_cmd + ['-m', 'venv', '--help'],
                        capture_output=True,
                        text=True,
                        timeout=5
                    )
                    
                    if venv_test.returncode == 0:
                        python_cmd = cmd
                        print(f"✅ Python trouvé avec venv: {cmd} -> {result.stdout.strip()}")
                        break
                    else:
                        print(f"⚠️ Python trouvé mais venv manquant: {cmd}")
                        # Garder comme fallback si aucun autre ne fonctionne
                        if not python_cmd:
                            python_cmd = cmd
            except Exception as e:
                print(f"❌ Échec test {cmd}: {e}")
                continue
        
        if not python_cmd:
            return {
                'success': False,
                'message': 'Aucun exécutable Python trouvé. Installez Python 3.9+ et ajoutez-le au PATH.'
            }
        
        # Créer l'environnement virtuel
        print(f"Création de l'environnement avec: {python_cmd}")
        
        # Préparer la commande (gérer les espaces comme 'py -3')
        if ' ' in python_cmd:
            cmd_parts = python_cmd.split()
            venv_cmd = cmd_parts + ['-m', 'venv', env_path]
        else:
            venv_cmd = [python_cmd, '-m', 'venv', env_path]
        
        # Essayer d'abord avec venv
        result = subprocess.run(
            venv_cmd,
            capture_output=True,
            text=True,
            timeout=60
        )
        
        # Si venv échoue (module manquant), essayer virtualenv
        if result.returncode != 0 and 'No module named venv' in (result.stderr or result.stdout):
            print(f"venv non disponible, tentative avec virtualenv...")
            
            # Préparer la commande pip
            if ' ' in python_cmd:
                cmd_parts = python_cmd.split()
                pip_cmd = cmd_parts + ['-m', 'pip', 'install', 'virtualenv']
                virtualenv_cmd = cmd_parts + ['-m', 'virtualenv', env_path]
            else:
                pip_cmd = [python_cmd, '-m', 'pip', 'install', 'virtualenv']
                virtualenv_cmd = [python_cmd, '-m', 'virtualenv', env_path]
            
            # Essayer d'installer virtualenv si nécessaire
            install_result = subprocess.run(
                pip_cmd,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if install_result.returncode == 0:
                print("virtualenv installé, création de l'environnement...")
                # Utiliser virtualenv
                result = subprocess.run(
                    virtualenv_cmd,
                    capture_output=True,
                    text=True,
                    timeout=60
                )
            else:
                return {
                    'success': False,
                    'message': f'venv non disponible et impossible d\'installer virtualenv: {install_result.stderr}'
                }
        
        if result.returncode != 0:
            return {
                'success': False,
                'message': f'Erreur création environnement: {result.stderr or result.stdout}'
            }
        
        # Récupérer la version Python
        python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python')
        
        if not os.path.exists(python_exe):
            python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python.exe')
        
        if os.path.exists(python_exe):
            version_result = subprocess.run(
                [python_exe, '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            py_version = version_result.stdout.strip() or version_result.stderr.strip()
        else:
            py_version = python_version
        
        # Enregistrer dans la base
        db_path = _get_env_db_path()
        with DB_LOCK:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO python_envs (name, path, python_version)
                VALUES (?, ?, ?)
            ''', (name, env_path, py_version))
            env_id = cursor.lastrowid
            conn.commit()
            conn.close()
        
        return {
            'success': True,
            'env_id': env_id,
            'path': env_path,
            'python_version': py_version,
            'message': 'Environnement créé avec succès'
        }
    
    except subprocess.CalledProcessError as e:
        return {'success': False, 'message': f'Erreur: {e.stderr}'}
    except Exception as e:
        return {'success': False, 'message': str(e)}

def list_envs():
    """Liste tous les environnements virtuels"""
    db_path = _get_env_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM python_envs WHERE is_active = 1 ORDER BY name')
            envs = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'envs': envs}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_env(env_id):
    """Récupère un environnement par son ID"""
    db_path = _get_env_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM python_envs WHERE id = ?', (env_id,))
            env = cursor.fetchone()
            conn.close()
            
            if env:
                return {'success': True, 'env': dict(env)}
            else:
                return {'success': False, 'message': 'Environnement non trouvé'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def install_package(env_id, package_name):
    """Installe un package dans un environnement"""
    env_result = get_env(env_id)
    if not env_result['success']:
        return env_result
    
    env_path = env_result['env']['path']
    
    # Trouver l'exécutable Python
    python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python')
    if not os.path.exists(python_exe):
        python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python.exe')
    
    if not os.path.exists(python_exe):
        return {'success': False, 'message': f'Python non trouvé dans l\'environnement: {env_path}'}
    
    # Trouver pip
    pip_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'pip')
    if not os.path.exists(pip_exe):
        pip_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'pip.exe')
    
    # Utiliser python -m pip si pip n'existe pas directement
    if os.path.exists(pip_exe):
        cmd = [pip_exe, 'install', package_name]
    else:
        cmd = [python_exe, '-m', 'pip', 'install', package_name]
    
    try:
        print(f"Installation de {package_name} avec: {' '.join(cmd)}")
        
        # Installer le package
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode == 0:
            # Récupérer la version installée
            if os.path.exists(pip_exe):
                show_cmd = [pip_exe, 'show', package_name]
            else:
                show_cmd = [python_exe, '-m', 'pip', 'show', package_name]
            
            version_result = subprocess.run(
                show_cmd,
                capture_output=True,
                text=True,
                timeout=10
            )
            
            version = None
            if version_result.returncode == 0:
                for line in version_result.stdout.split('\n'):
                    if line.startswith('Version:'):
                        version = line.split(':', 1)[1].strip()
                        break
            
            # Enregistrer dans la base
            db_path = _get_env_db_path()
            with DB_LOCK:
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO env_packages (env_id, package_name, version)
                    VALUES (?, ?, ?)
                    ON CONFLICT(env_id, package_name) DO UPDATE SET
                        version = excluded.version,
                        installed_at = CURRENT_TIMESTAMP
                ''', (env_id, package_name, version))
                conn.commit()
                conn.close()
            
            return {
                'success': True,
                'package': package_name,
                'version': version,
                'message': f'{package_name} installé avec succès',
                'output': result.stdout
            }
        else:
            error_msg = result.stderr or result.stdout or 'Erreur inconnue'
            return {
                'success': False,
                'message': f'Erreur installation: {error_msg}',
                'output': result.stdout,
                'error': result.stderr
            }
    
    except subprocess.TimeoutExpired:
        return {'success': False, 'message': 'Timeout après 5 minutes'}
    except FileNotFoundError:
        return {'success': False, 'message': f'Exécutable non trouvé: {cmd[0]}'}
    except Exception as e:
        return {'success': False, 'message': f'Exception: {str(e)}'}

def list_packages(env_id):
    """Liste les packages installés dans un environnement"""
    env_result = get_env(env_id)
    if not env_result['success']:
        return env_result
    
    env_path = env_result['env']['path']
    
    # Trouver l'exécutable Python
    python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python')
    if not os.path.exists(python_exe):
        python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python.exe')
    
    if not os.path.exists(python_exe):
        return {'success': False, 'message': 'Python non trouvé dans l\'environnement'}
    
    try:
        # Lister les packages avec pip list
        result = subprocess.run(
            [python_exe, '-m', 'pip', 'list', '--format=json'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            import json
            packages_list = json.loads(result.stdout)
            
            # Mettre à jour la base de données
            db_path = _get_env_db_path()
            with DB_LOCK:
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                
                # Supprimer les anciens packages
                cursor.execute('DELETE FROM env_packages WHERE env_id = ?', (env_id,))
                
                # Ajouter les packages actuels
                for pkg in packages_list:
                    cursor.execute('''
                        INSERT INTO env_packages (env_id, package_name, version)
                        VALUES (?, ?, ?)
                    ''', (env_id, pkg['name'], pkg['version']))
                
                conn.commit()
                conn.close()
            
            return {'success': True, 'packages': packages_list}
        else:
            # Fallback sur la base de données
            db_path = _get_env_db_path()
            with DB_LOCK:
                conn = sqlite3.connect(db_path)
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                
                cursor.execute('''
                    SELECT package_name as name, version FROM env_packages
                    WHERE env_id = ?
                    ORDER BY package_name
                ''', (env_id,))
                
                packages = [dict(row) for row in cursor.fetchall()]
                conn.close()
                
                return {'success': True, 'packages': packages}
    
    except Exception as e:
        return {'success': False, 'message': str(e)}

def upgrade_pip(env_id):
    """Met à jour pip dans un environnement"""
    env_result = get_env(env_id)
    if not env_result['success']:
        return env_result
    
    env_path = env_result['env']['path']
    
    # Trouver l'exécutable Python
    python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python')
    if not os.path.exists(python_exe):
        python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python.exe')
    
    if not os.path.exists(python_exe):
        return {'success': False, 'message': 'Python non trouvé dans l\'environnement'}
    
    try:
        print(f"Mise à jour de pip dans {env_path}")
        
        result = subprocess.run(
            [python_exe, '-m', 'pip', 'install', '--upgrade', 'pip'],
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.returncode == 0:
            return {
                'success': True,
                'message': 'Pip mis à jour avec succès',
                'output': result.stdout
            }
        else:
            return {
                'success': False,
                'message': f'Erreur mise à jour pip: {result.stderr or result.stdout}'
            }
    
    except subprocess.TimeoutExpired:
        return {'success': False, 'message': 'Timeout après 2 minutes'}
    except Exception as e:
        return {'success': False, 'message': f'Exception: {str(e)}'}

def uninstall_package(env_id, package_name):
    """Désinstalle un package d'un environnement"""
    env_result = get_env(env_id)
    if not env_result['success']:
        return env_result
    
    env_path = env_result['env']['path']
    
    # Trouver l'exécutable Python
    python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python')
    if not os.path.exists(python_exe):
        python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python.exe')
    
    if not os.path.exists(python_exe):
        return {'success': False, 'message': 'Python non trouvé dans l\'environnement'}
    
    try:
        print(f"Désinstallation de {package_name}")
        
        result = subprocess.run(
            [python_exe, '-m', 'pip', 'uninstall', '-y', package_name],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            # Supprimer de la base
            db_path = _get_env_db_path()
            with DB_LOCK:
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                cursor.execute('''
                    DELETE FROM env_packages
                    WHERE env_id = ? AND package_name = ?
                ''', (env_id, package_name))
                conn.commit()
                conn.close()
            
            return {
                'success': True,
                'message': f'{package_name} désinstallé avec succès',
                'output': result.stdout
            }
        else:
            return {
                'success': False,
                'message': f'Erreur désinstallation: {result.stderr or result.stdout}'
            }
    
    except subprocess.TimeoutExpired:
        return {'success': False, 'message': 'Timeout après 1 minute'}
    except Exception as e:
        return {'success': False, 'message': f'Exception: {str(e)}'}

def delete_env(env_id):
    """Supprime un environnement virtuel"""
    env_result = get_env(env_id)
    if not env_result['success']:
        return env_result
    
    env_path = env_result['env']['path']
    
    try:
        # Supprimer le dossier
        import shutil
        if os.path.exists(env_path):
            shutil.rmtree(env_path)
        
        # Marquer comme inactif dans la base
        db_path = _get_env_db_path()
        with DB_LOCK:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('UPDATE python_envs SET is_active = 0 WHERE id = ?', (env_id,))
            cursor.execute('DELETE FROM env_packages WHERE env_id = ?', (env_id,))
            conn.commit()
            conn.close()
        
        return {'success': True, 'message': 'Environnement supprimé'}
    except Exception as e:
        return {'success': False, 'message': str(e)}

def get_python_executable(env_id):
    """Retourne le chemin de l'exécutable Python d'un environnement"""
    env_result = get_env(env_id)
    if not env_result['success']:
        return None
    
    env_path = env_result['env']['path']
    python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python')
    
    return python_exe if os.path.exists(python_exe) else None

"""
Gestionnaire de scripts Python pilotables par API
"""
import os
import subprocess
import sys
import sqlite3
import json
from threading import Lock, Thread
from datetime import datetime, timedelta
import time

DB_LOCK = Lock()

def _get_scripts_db_path():
    """Retourne le chemin de la base de scripts"""
    return os.path.join(os.getcwd(), 'flaskcode_scripts.db')

def init_scripts_db():
    """Initialise la base de données des scripts"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Table des scripts
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scripts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                app_name TEXT NOT NULL,
                script_name TEXT NOT NULL,
                script_path TEXT NOT NULL,
                description TEXT,
                python_version TEXT DEFAULT 'python3',
                python_env_id INTEGER,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(app_name, script_name)
            )
        ''')
        
        # Ajouter la colonne python_env_id si elle n'existe pas (migration)
        try:
            cursor.execute('ALTER TABLE scripts ADD COLUMN python_env_id INTEGER')
            conn.commit()
        except sqlite3.OperationalError:
            pass  # La colonne existe déjà
        
        # Table des exécutions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS script_executions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                script_id INTEGER NOT NULL,
                started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                finished_at DATETIME,
                status TEXT,
                exit_code INTEGER,
                stdout TEXT,
                stderr TEXT,
                duration_seconds REAL,
                triggered_by TEXT,
                FOREIGN KEY (script_id) REFERENCES scripts(id)
            )
        ''')
        
        # Table des planifications (cron-like)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS script_schedules (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                script_id INTEGER NOT NULL,
                schedule_type TEXT NOT NULL,
                schedule_value TEXT NOT NULL,
                is_active BOOLEAN DEFAULT 1,
                last_run DATETIME,
                next_run DATETIME,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (script_id) REFERENCES scripts(id)
            )
        ''')
        
        # Table des versions de scripts
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS script_versions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                script_id INTEGER NOT NULL,
                version_number INTEGER NOT NULL,
                content TEXT NOT NULL,
                comment TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (script_id) REFERENCES scripts(id)
            )
        ''')
        
        # Index
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_script_app ON scripts(app_name)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_exec_script ON script_executions(script_id, started_at DESC)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_schedule_next ON script_schedules(next_run, is_active)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_version_script ON script_versions(script_id, version_number DESC)')
        
        conn.commit()
        conn.close()

def register_script(app_name, script_name, script_path, description=None, python_version='python3'):
    """Enregistre un script"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO scripts (app_name, script_name, script_path, description, python_version)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(app_name, script_name) DO UPDATE SET
                    script_path = excluded.script_path,
                    description = excluded.description,
                    python_version = excluded.python_version,
                    updated_at = CURRENT_TIMESTAMP
            ''', (app_name, script_name, script_path, description, python_version))
            
            script_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return {'success': True, 'script_id': script_id, 'message': 'Script enregistré'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_scripts(app_name=None):
    """Récupère la liste des scripts"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            if app_name:
                cursor.execute('SELECT * FROM scripts WHERE app_name = ? ORDER BY script_name', (app_name,))
            else:
                cursor.execute('SELECT * FROM scripts ORDER BY app_name, script_name')
            
            scripts = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'scripts': scripts}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_script(script_id):
    """Récupère un script par son ID"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM scripts WHERE id = ?', (script_id,))
            script = cursor.fetchone()
            conn.close()
            
            if script:
                return {'success': True, 'script': dict(script)}
            else:
                return {'success': False, 'message': 'Script non trouvé'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def execute_script(script_id, args=None, triggered_by='manual'):
    """Exécute un script"""
    script_result = get_script(script_id)
    if not script_result['success']:
        return script_result
    
    script = script_result['script']
    script_path = script['script_path']
    python_env_id = script.get('python_env_id')
    
    if not os.path.exists(script_path):
        return {'success': False, 'message': 'Fichier script introuvable'}
    
    # Déterminer l'exécutable Python à utiliser
    python_cmd = None
    debug_info = []
    
    if python_env_id:
        # Utiliser l'environnement virtuel
        debug_info.append(f"Environnement virtuel demandé: ID {python_env_id}")
        from .python_env_manager import get_env, get_python_executable
        env_result = get_env(python_env_id)
        if env_result['success']:
            python_exe = get_python_executable(python_env_id)
            debug_info.append(f"get_python_executable retourne: {python_exe}")
            
            if not python_exe or not os.path.exists(python_exe):
                # Fallback : construire le chemin
                env_path = env_result['env']['path']
                python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python')
                debug_info.append(f"Tentative chemin 1: {python_exe}")
                
                if not os.path.exists(python_exe):
                    python_exe = os.path.join(env_path, 'Scripts' if sys.platform == 'win32' else 'bin', 'python.exe')
                    debug_info.append(f"Tentative chemin 2: {python_exe}")
            
            if python_exe and os.path.exists(python_exe):
                python_cmd = python_exe
                debug_info.append(f"✅ Python trouvé: {python_cmd}")
            else:
                error_msg = f'Python non trouvé dans l\'environnement virtuel\nDébug: {"; ".join(debug_info)}'
                print(f"❌ {error_msg}")
                return {'success': False, 'message': error_msg}
        else:
            error_msg = f'Environnement virtuel introuvable: {env_result.get("message")}'
            print(f"❌ {error_msg}")
            return {'success': False, 'message': error_msg}
    else:
        # Utiliser Python système (TOUJOURS sys.executable pour éviter le Windows Store)
        python_cmd = sys.executable
        debug_info.append(f"Python système: {python_cmd}")
    
    # Vérifier que python_cmd existe
    if not python_cmd or not os.path.exists(python_cmd):
        error_msg = f'Exécutable Python introuvable: {python_cmd}\nDébug: {"; ".join(debug_info)}'
        print(f"❌ {error_msg}")
        return {'success': False, 'message': error_msg}
    
    # Préparer la commande
    cmd = [python_cmd, script_path]
    if args:
        if isinstance(args, list):
            cmd.extend(args)
        else:
            cmd.append(str(args))
    
    print(f"🚀 Exécution du script '{script['script_name']}'")
    print(f"   Commande: {' '.join(cmd)}")
    print(f"   Répertoire: {os.path.dirname(script_path)}")
    print(f"   Debug: {'; '.join(debug_info)}")
    
    # Enregistrer le début de l'exécution
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO script_executions (script_id, status, triggered_by)
            VALUES (?, ?, ?)
        ''', (script_id, 'running', triggered_by))
        execution_id = cursor.lastrowid
        conn.commit()
        conn.close()
    
    # Exécuter le script
    start_time = time.time()
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300,  # 5 minutes max
            cwd=os.path.dirname(script_path)
        )
        
        duration = time.time() - start_time
        
        # Enregistrer le résultat
        with DB_LOCK:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE script_executions
                SET finished_at = CURRENT_TIMESTAMP,
                    status = ?,
                    exit_code = ?,
                    stdout = ?,
                    stderr = ?,
                    duration_seconds = ?
                WHERE id = ?
            ''', (
                'success' if result.returncode == 0 else 'error',
                result.returncode,
                result.stdout,
                result.stderr,
                duration,
                execution_id
            ))
            conn.commit()
            conn.close()
        
        # Afficher les logs
        if result.returncode == 0:
            print(f"✅ Script terminé avec succès en {duration:.2f}s")
            if result.stdout:
                print(f"   Sortie: {result.stdout[:200]}")
        else:
            print(f"❌ Script terminé avec erreur (code {result.returncode}) en {duration:.2f}s")
            if result.stderr:
                print(f"   Erreur: {result.stderr[:500]}")
            if result.stdout:
                print(f"   Sortie: {result.stdout[:200]}")
        
        return {
            'success': result.returncode == 0,
            'execution_id': execution_id,
            'exit_code': result.returncode,
            'stdout': result.stdout,
            'stderr': result.stderr,
            'duration': duration,
            'command': ' '.join(cmd),
            'debug_info': '; '.join(debug_info)
        }
    
    except subprocess.TimeoutExpired:
        duration = time.time() - start_time
        error_msg = f'Timeout après 5 minutes\nCommande: {" ".join(cmd)}'
        print(f"⏱️ {error_msg}")
        
        with DB_LOCK:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE script_executions
                SET finished_at = CURRENT_TIMESTAMP,
                    status = 'timeout',
                    stderr = ?,
                    duration_seconds = ?
                WHERE id = ?
            ''', (error_msg, duration, execution_id))
            conn.commit()
            conn.close()
        
        return {
            'success': False,
            'message': error_msg,
            'execution_id': execution_id,
            'command': ' '.join(cmd),
            'debug_info': '; '.join(debug_info)
        }
    
    except FileNotFoundError as e:
        error_msg = f'Exécutable non trouvé: {python_cmd}\nCommande: {" ".join(cmd)}\nErreur: {str(e)}\nDebug: {"; ".join(debug_info)}'
        print(f"❌ {error_msg}")
        
        with DB_LOCK:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE script_executions
                SET finished_at = CURRENT_TIMESTAMP,
                    status = 'error',
                    stderr = ?
                WHERE id = ?
            ''', (error_msg, execution_id))
            conn.commit()
            conn.close()
        
        return {
            'success': False,
            'message': error_msg,
            'execution_id': execution_id,
            'command': ' '.join(cmd),
            'debug_info': '; '.join(debug_info)
        }
    
    except Exception as e:
        error_msg = f'Exception lors de l\'exécution: {str(e)}\nCommande: {" ".join(cmd)}\nDebug: {"; ".join(debug_info)}'
        print(f"❌ {error_msg}")
        
        with DB_LOCK:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE script_executions
                SET finished_at = CURRENT_TIMESTAMP,
                    status = 'error',
                    stderr = ?
                WHERE id = ?
            ''', (error_msg, execution_id))
            conn.commit()
            conn.close()
        
        return {
            'success': False,
            'message': error_msg,
            'execution_id': execution_id,
            'command': ' '.join(cmd) if cmd else 'N/A',
            'debug_info': '; '.join(debug_info)
        }

def get_executions(script_id=None, limit=50):
    """Récupère l'historique des exécutions"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            if script_id:
                cursor.execute('''
                    SELECT * FROM script_executions
                    WHERE script_id = ?
                    ORDER BY started_at DESC
                    LIMIT ?
                ''', (script_id, limit))
            else:
                cursor.execute('''
                    SELECT e.*, s.script_name, s.app_name
                    FROM script_executions e
                    JOIN scripts s ON e.script_id = s.id
                    ORDER BY e.started_at DESC
                    LIMIT ?
                ''', (limit,))
            
            executions = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'executions': executions}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def schedule_script(script_id, schedule_type, schedule_value):
    """Planifie l'exécution d'un script
    
    schedule_type: 'interval' (minutes), 'daily' (HH:MM), 'weekly' (day:HH:MM), 'cron'
    schedule_value: valeur selon le type
    """
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Calculer next_run
            next_run = calculate_next_run(schedule_type, schedule_value)
            
            cursor.execute('''
                INSERT INTO script_schedules (script_id, schedule_type, schedule_value, next_run)
                VALUES (?, ?, ?, ?)
            ''', (script_id, schedule_type, schedule_value, next_run))
            
            schedule_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return {'success': True, 'schedule_id': schedule_id, 'next_run': next_run}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def calculate_next_run(schedule_type, schedule_value):
    """Calcule la prochaine exécution"""
    now = datetime.now()
    
    if schedule_type == 'interval':
        # Intervalle en minutes
        minutes = int(schedule_value)
        return (now + timedelta(minutes=minutes)).isoformat()
    
    elif schedule_type == 'daily':
        # Quotidien à HH:MM
        hour, minute = map(int, schedule_value.split(':'))
        next_run = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
        if next_run <= now:
            next_run += timedelta(days=1)
        return next_run.isoformat()
    
    elif schedule_type == 'weekly':
        # Hebdomadaire: day:HH:MM (0=lundi, 6=dimanche)
        day, time_str = schedule_value.split(':')
        target_day = int(day)
        hour, minute = map(int, time_str.split(':'))
        
        days_ahead = target_day - now.weekday()
        if days_ahead <= 0:
            days_ahead += 7
        
        next_run = now + timedelta(days=days_ahead)
        next_run = next_run.replace(hour=hour, minute=minute, second=0, microsecond=0)
        return next_run.isoformat()
    
    else:
        # Par défaut, dans 1 heure
        return (now + timedelta(hours=1)).isoformat()

def get_schedules(script_id=None, active_only=True):
    """Récupère les planifications"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            if script_id:
                if active_only:
                    cursor.execute('''
                        SELECT * FROM script_schedules
                        WHERE script_id = ? AND is_active = 1
                        ORDER BY next_run
                    ''', (script_id,))
                else:
                    cursor.execute('''
                        SELECT * FROM script_schedules
                        WHERE script_id = ?
                        ORDER BY next_run
                    ''', (script_id,))
            else:
                if active_only:
                    cursor.execute('''
                        SELECT s.*, sc.script_name, sc.app_name
                        FROM script_schedules s
                        JOIN scripts sc ON s.script_id = sc.id
                        WHERE s.is_active = 1
                        ORDER BY s.next_run
                    ''')
                else:
                    cursor.execute('''
                        SELECT s.*, sc.script_name, sc.app_name
                        FROM script_schedules s
                        JOIN scripts sc ON s.script_id = sc.id
                        ORDER BY s.next_run
                    ''')
            
            schedules = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'schedules': schedules}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def update_schedule(schedule_id, is_active=None):
    """Met à jour une planification"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            if is_active is not None:
                cursor.execute('''
                    UPDATE script_schedules
                    SET is_active = ?
                    WHERE id = ?
                ''', (1 if is_active else 0, schedule_id))
            
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': 'Planification mise à jour'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def delete_schedule(schedule_id):
    """Supprime une planification"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('DELETE FROM script_schedules WHERE id = ?', (schedule_id,))
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': 'Planification supprimée'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def scheduler_loop():
    """Boucle du planificateur (à exécuter dans un thread)"""
    while True:
        try:
            db_path = _get_scripts_db_path()
            now = datetime.now().isoformat()
            
            with DB_LOCK:
                conn = sqlite3.connect(db_path)
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                
                # Trouver les scripts à exécuter
                cursor.execute('''
                    SELECT * FROM script_schedules
                    WHERE is_active = 1 AND next_run <= ?
                ''', (now,))
                
                schedules = cursor.fetchall()
                conn.close()
            
            # Exécuter les scripts
            for schedule in schedules:
                script_id = schedule['script_id']
                schedule_id = schedule['id']
                
                # Exécuter
                execute_script(script_id, triggered_by='scheduled')
                
                # Mettre à jour next_run
                next_run = calculate_next_run(schedule['schedule_type'], schedule['schedule_value'])
                
                with DB_LOCK:
                    conn = sqlite3.connect(db_path)
                    cursor = conn.cursor()
                    cursor.execute('''
                        UPDATE script_schedules
                        SET last_run = CURRENT_TIMESTAMP,
                            next_run = ?
                        WHERE id = ?
                    ''', (next_run, schedule_id))
                    conn.commit()
                    conn.close()
        
        except Exception as e:
            print(f"Erreur dans le planificateur: {e}")
        
        # Vérifier toutes les 30 secondes
        time.sleep(30)

def start_scheduler():
    """Démarre le planificateur de scripts"""
    thread = Thread(target=scheduler_loop, daemon=True)
    thread.start()
    return thread

def delete_script(script_id):
    """Supprime un script"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Supprimer les planifications
            cursor.execute('DELETE FROM script_schedules WHERE script_id = ?', (script_id,))
            
            # Supprimer les exécutions
            cursor.execute('DELETE FROM script_executions WHERE script_id = ?', (script_id,))
            
            # Supprimer le script
            cursor.execute('DELETE FROM scripts WHERE id = ?', (script_id,))
            
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': 'Script supprimé'}
        except Exception as e:
            return {'success': False, 'message': str(e)}


def update_script(script_id, python_version=None, python_env_id=None, description=None):
    """Met à jour un script"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            updates = []
            values = []
            
            if python_version:
                updates.append('python_version = ?')
                values.append(python_version)
            
            if python_env_id is not None:
                updates.append('python_env_id = ?')
                values.append(python_env_id if python_env_id else None)
            
            if description is not None:
                updates.append('description = ?')
                values.append(description)
            
            if updates:
                updates.append('updated_at = CURRENT_TIMESTAMP')
                values.append(script_id)
                
                query = f"UPDATE scripts SET {', '.join(updates)} WHERE id = ?"
                cursor.execute(query, values)
                conn.commit()
            
            conn.close()
            return {'success': True, 'message': 'Script mis à jour'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def save_script_version(script_id, content, comment=None):
    """Sauvegarde une nouvelle version du script"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Obtenir le dernier numéro de version
            cursor.execute('SELECT MAX(version_number) FROM script_versions WHERE script_id = ?', (script_id,))
            result = cursor.fetchone()
            last_version = result[0] if result[0] is not None else 0
            new_version = last_version + 1
            
            cursor.execute('''
                INSERT INTO script_versions (script_id, version_number, content, comment)
                VALUES (?, ?, ?, ?)
            ''', (script_id, new_version, content, comment))
            
            version_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return {'success': True, 'version_id': version_id, 'version_number': new_version}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_script_versions(script_id):
    """Récupère les versions d'un script"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM script_versions
                WHERE script_id = ?
                ORDER BY version_number DESC
            ''', (script_id,))
            
            versions = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'versions': versions}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_script_version(version_id):
    """Récupère une version spécifique"""
    db_path = _get_scripts_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM script_versions WHERE id = ?', (version_id,))
            version = cursor.fetchone()
            conn.close()
            
            if version:
                return {'success': True, 'version': dict(version)}
            else:
                return {'success': False, 'message': 'Version non trouvée'}
        except Exception as e:
            return {'success': False, 'message': str(e)}


"""
Gestionnaire de configuration pour FlaskCode
"""
import sqlite3
import os
import json
from threading import Lock

DB_LOCK = Lock()

def _get_config_db_path():
    """Retourne le chemin de la base de configuration"""
    return os.path.join(os.getcwd(), 'flaskcode_config.db')

def init_config_db():
    """Initialise la base de données de configuration"""
    db_path = _get_config_db_path()
    with DB_LOCK:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Table de configuration des applications
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS app_config (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                app_name TEXT NOT NULL UNIQUE,
                port INTEGER,
                auto_start BOOLEAN DEFAULT 0,
                environment TEXT DEFAULT 'development',
                python_version TEXT,
                requirements TEXT,
                env_vars TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Table des paramètres globaux
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS global_settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT NOT NULL UNIQUE,
                value TEXT,
                description TEXT,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Paramètres par défaut
        default_settings = [
            ('editor_theme', 'vs-light', 'Thème de l\'éditeur Monaco'),
            ('editor_font_size', '14', 'Taille de police de l\'éditeur'),
            ('auto_save', 'true', 'Sauvegarde automatique'),
            ('base_port', '6000', 'Port de base pour les applications'),
            ('max_apps', '10', 'Nombre maximum d\'applications'),
        ]
        
        for key, value, desc in default_settings:
            cursor.execute('''
                INSERT OR IGNORE INTO global_settings (key, value, description)
                VALUES (?, ?, ?)
            ''', (key, value, desc))
        
        conn.commit()
        conn.close()

def get_app_config(app_name):
    """Récupère la configuration d'une application"""
    db_path = _get_config_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM app_config WHERE app_name = ?', (app_name,))
            row = cursor.fetchone()
            conn.close()
            
            if row:
                config = dict(row)
                # Parser les JSON
                if config.get('env_vars'):
                    config['env_vars'] = json.loads(config['env_vars'])
                return {'success': True, 'config': config}
            else:
                return {'success': False, 'message': 'Configuration non trouvée'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def set_app_config(app_name, config):
    """Définit la configuration d'une application"""
    db_path = _get_config_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Convertir env_vars en JSON si nécessaire
            env_vars = config.get('env_vars')
            if env_vars and isinstance(env_vars, dict):
                env_vars = json.dumps(env_vars)
            
            cursor.execute('''
                INSERT INTO app_config (app_name, port, auto_start, environment, python_version, requirements, env_vars)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(app_name) DO UPDATE SET
                    port = excluded.port,
                    auto_start = excluded.auto_start,
                    environment = excluded.environment,
                    python_version = excluded.python_version,
                    requirements = excluded.requirements,
                    env_vars = excluded.env_vars,
                    updated_at = CURRENT_TIMESTAMP
            ''', (
                app_name,
                config.get('port'),
                config.get('auto_start', False),
                config.get('environment', 'development'),
                config.get('python_version'),
                config.get('requirements'),
                env_vars
            ))
            
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'Configuration sauvegardée'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def delete_app_config(app_name):
    """Supprime la configuration d'une application"""
    db_path = _get_config_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('DELETE FROM app_config WHERE app_name = ?', (app_name,))
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'Configuration supprimée'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_global_setting(key):
    """Récupère un paramètre global"""
    db_path = _get_config_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('SELECT value FROM global_settings WHERE key = ?', (key,))
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {'success': True, 'value': row[0]}
            else:
                return {'success': False, 'message': 'Paramètre non trouvé'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def set_global_setting(key, value):
    """Définit un paramètre global"""
    db_path = _get_config_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO global_settings (key, value)
                VALUES (?, ?)
                ON CONFLICT(key) DO UPDATE SET
                    value = excluded.value,
                    updated_at = CURRENT_TIMESTAMP
            ''', (key, value))
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'Paramètre sauvegardé'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_all_global_settings():
    """Récupère tous les paramètres globaux"""
    db_path = _get_config_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM global_settings ORDER BY key')
            rows = cursor.fetchall()
            conn.close()
            
            settings = [dict(row) for row in rows]
            return {'success': True, 'settings': settings}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_all_app_configs():
    """Récupère toutes les configurations d'applications"""
    db_path = _get_config_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM app_config ORDER BY app_name')
            rows = cursor.fetchall()
            conn.close()
            
            configs = []
            for row in rows:
                config = dict(row)
                if config.get('env_vars'):
                    try:
                        config['env_vars'] = json.loads(config['env_vars'])
                    except:
                        config['env_vars'] = {}
                configs.append(config)
            
            return {'success': True, 'configs': configs}
        except Exception as e:
            return {'success': False, 'message': str(e)}

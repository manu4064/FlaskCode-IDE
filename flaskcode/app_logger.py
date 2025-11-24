"""
Système de logging pour les applications Flask
Stocke les logs dans une base SQLite
"""
import sqlite3
import os
from datetime import datetime
from threading import Lock

DB_LOCK = Lock()

def _get_db_path():
    """Retourne le chemin de la base de données"""
    return os.path.join(os.getcwd(), 'flaskcode_logs.db')

def init_db():
    """Initialise la base de données"""
    db_path = _get_db_path()
    with DB_LOCK:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS app_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                app_name TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                log_type TEXT NOT NULL,
                message TEXT NOT NULL,
                details TEXT
            )
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_app_name ON app_logs(app_name)
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_timestamp ON app_logs(timestamp DESC)
        ''')
        conn.commit()
        conn.close()

def log_app_event(app_name, log_type, message, details=None):
    """
    Enregistre un événement d'application
    
    Args:
        app_name: Nom de l'application
        log_type: Type de log (info, error, warning, start, stop, crash)
        message: Message principal
        details: Détails supplémentaires (optionnel)
    """
    db_path = _get_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO app_logs (app_name, log_type, message, details)
                VALUES (?, ?, ?, ?)
            ''', (app_name, log_type, message, details))
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Erreur lors de l'enregistrement du log: {e}")

def get_app_logs(app_name, limit=100):
    """
    Récupère les logs d'une application
    
    Args:
        app_name: Nom de l'application
        limit: Nombre maximum de logs à retourner
    
    Returns:
        Liste de dictionnaires contenant les logs
    """
    db_path = _get_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, app_name, timestamp, log_type, message, details
                FROM app_logs
                WHERE app_name = ?
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (app_name, limit))
            rows = cursor.fetchall()
            conn.close()
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Erreur lors de la récupération des logs: {e}")
            return []

def get_all_logs(limit=200):
    """
    Récupère tous les logs
    
    Args:
        limit: Nombre maximum de logs à retourner
    
    Returns:
        Liste de dictionnaires contenant les logs
    """
    db_path = _get_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, app_name, timestamp, log_type, message, details
                FROM app_logs
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (limit,))
            rows = cursor.fetchall()
            conn.close()
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Erreur lors de la récupération des logs: {e}")
            return []

def clear_app_logs(app_name):
    """
    Efface les logs d'une application
    
    Args:
        app_name: Nom de l'application
    """
    db_path = _get_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('DELETE FROM app_logs WHERE app_name = ?', (app_name,))
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Erreur lors de l'effacement des logs: {e}")

def get_recent_errors(app_name, limit=10):
    """
    Récupère les erreurs récentes d'une application
    
    Args:
        app_name: Nom de l'application
        limit: Nombre maximum d'erreurs à retourner
    
    Returns:
        Liste de dictionnaires contenant les erreurs
    """
    db_path = _get_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, app_name, timestamp, log_type, message, details
                FROM app_logs
                WHERE app_name = ? AND log_type IN ('error', 'crash')
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (app_name, limit))
            rows = cursor.fetchall()
            conn.close()
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Erreur lors de la récupération des erreurs: {e}")
            return []

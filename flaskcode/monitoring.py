"""
Système de monitoring avancé pour FlaskCode
"""
import psutil
import time
import sqlite3
import os
from threading import Thread, Lock
from datetime import datetime, timedelta

DB_LOCK = Lock()
_MONITORING_THREADS = {}

def _get_monitoring_db_path():
    """Retourne le chemin de la base de monitoring"""
    return os.path.join(os.getcwd(), 'flaskcode_monitoring.db')

def init_monitoring_db():
    """Initialise la base de données de monitoring"""
    db_path = _get_monitoring_db_path()
    with DB_LOCK:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Table des métriques système
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS system_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                cpu_percent REAL,
                memory_percent REAL,
                memory_used_mb REAL,
                memory_total_mb REAL,
                disk_percent REAL,
                disk_used_gb REAL,
                disk_total_gb REAL
            )
        ''')
        
        # Table des métriques par application
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS app_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                app_name TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                pid INTEGER,
                cpu_percent REAL,
                memory_mb REAL,
                threads INTEGER,
                status TEXT
            )
        ''')
        
        # Table des alertes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                app_name TEXT,
                alert_type TEXT NOT NULL,
                severity TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                resolved BOOLEAN DEFAULT 0
            )
        ''')
        
        # Table des requêtes HTTP
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS http_requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                app_name TEXT,
                method TEXT,
                path TEXT,
                status_code INTEGER,
                response_time_ms REAL,
                ip_address TEXT
            )
        ''')
        
        # Table des connexions actives
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS active_connections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                app_name TEXT,
                ip_address TEXT,
                connected_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                last_activity DATETIME DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(app_name, ip_address)
            )
        ''')
        
        # Index pour performance
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_system_timestamp ON system_metrics(timestamp DESC)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_app_timestamp ON app_metrics(app_name, timestamp DESC)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_alerts_timestamp ON alerts(timestamp DESC)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_requests_timestamp ON http_requests(timestamp DESC)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_requests_app ON http_requests(app_name, timestamp DESC)')
        
        conn.commit()
        conn.close()

def record_system_metrics():
    """Enregistre les métriques système"""
    db_path = _get_monitoring_db_path()
    
    try:
        # Récupérer les métriques
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        with DB_LOCK:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO system_metrics 
                (cpu_percent, memory_percent, memory_used_mb, memory_total_mb, 
                 disk_percent, disk_used_gb, disk_total_gb)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                cpu_percent,
                memory.percent,
                memory.used / (1024 * 1024),
                memory.total / (1024 * 1024),
                disk.percent,
                disk.used / (1024 * 1024 * 1024),
                disk.total / (1024 * 1024 * 1024)
            ))
            
            conn.commit()
            conn.close()
        
        return {'success': True}
    except Exception as e:
        return {'success': False, 'message': str(e)}

def record_app_metrics(app_name, pid):
    """Enregistre les métriques d'une application"""
    db_path = _get_monitoring_db_path()
    
    try:
        if not psutil.pid_exists(pid):
            return {'success': False, 'message': 'Processus non trouvé'}
        
        process = psutil.Process(pid)
        
        # Récupérer les métriques
        cpu_percent = process.cpu_percent(interval=0.1)
        memory_info = process.memory_info()
        threads = process.num_threads()
        status = process.status()
        
        with DB_LOCK:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO app_metrics 
                (app_name, pid, cpu_percent, memory_mb, threads, status)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                app_name,
                pid,
                cpu_percent,
                memory_info.rss / (1024 * 1024),
                threads,
                status
            ))
            
            conn.commit()
            conn.close()
        
        # Vérifier les seuils d'alerte
        check_thresholds(app_name, cpu_percent, memory_info.rss / (1024 * 1024))
        
        return {'success': True}
    except Exception as e:
        return {'success': False, 'message': str(e)}

def check_thresholds(app_name, cpu_percent, memory_mb):
    """Vérifie les seuils et crée des alertes si nécessaire"""
    alerts = []
    
    # Seuil CPU: 80%
    if cpu_percent > 80:
        create_alert(
            app_name,
            'high_cpu',
            'warning',
            f'CPU élevé: {cpu_percent:.1f}%'
        )
        alerts.append('high_cpu')
    
    # Seuil Mémoire: 500 MB
    if memory_mb > 500:
        create_alert(
            app_name,
            'high_memory',
            'warning',
            f'Mémoire élevée: {memory_mb:.1f} MB'
        )
        alerts.append('high_memory')
    
    return alerts

def create_alert(app_name, alert_type, severity, message):
    """Crée une alerte"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Vérifier si une alerte similaire existe déjà (non résolue)
            cursor.execute('''
                SELECT id FROM alerts 
                WHERE app_name = ? AND alert_type = ? AND resolved = 0
                AND timestamp > datetime('now', '-5 minutes')
            ''', (app_name, alert_type))
            
            if cursor.fetchone():
                conn.close()
                return  # Alerte déjà existante
            
            cursor.execute('''
                INSERT INTO alerts (app_name, alert_type, severity, message)
                VALUES (?, ?, ?, ?)
            ''', (app_name, alert_type, severity, message))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Erreur création alerte: {e}")

def get_system_metrics(hours=1):
    """Récupère les métriques système"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM system_metrics 
                WHERE timestamp > datetime('now', '-' || ? || ' hours')
                ORDER BY timestamp DESC
            ''', (hours,))
            
            metrics = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'metrics': metrics}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_system_metrics_custom(start_date, end_date):
    """Récupère les métriques système pour une période personnalisée"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            # Convertir les dates au format SQLite
            # Format attendu : 2025-11-19T14:30
            start_dt = start_date.replace('T', ' ') + ':00'
            end_dt = end_date.replace('T', ' ') + ':00'
            
            cursor.execute('''
                SELECT * FROM system_metrics 
                WHERE timestamp BETWEEN ? AND ?
                ORDER BY timestamp DESC
            ''', (start_dt, end_dt))
            
            metrics = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'metrics': metrics}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_app_metrics(app_name, hours=1):
    """Récupère les métriques d'une application"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM app_metrics 
                WHERE app_name = ? AND timestamp > datetime('now', '-' || ? || ' hours')
                ORDER BY timestamp DESC
            ''', (app_name, hours))
            
            metrics = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'metrics': metrics}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_alerts(app_name=None, resolved=False, limit=50):
    """Récupère les alertes"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            if app_name:
                cursor.execute('''
                    SELECT * FROM alerts 
                    WHERE app_name = ? AND resolved = ?
                    ORDER BY timestamp DESC
                    LIMIT ?
                ''', (app_name, 1 if resolved else 0, limit))
            else:
                cursor.execute('''
                    SELECT * FROM alerts 
                    WHERE resolved = ?
                    ORDER BY timestamp DESC
                    LIMIT ?
                ''', (1 if resolved else 0, limit))
            
            alerts = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'alerts': alerts}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def resolve_alert(alert_id):
    """Marque une alerte comme résolue"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute('UPDATE alerts SET resolved = 1 WHERE id = ?', (alert_id,))
            
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': 'Alerte résolue'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_current_stats():
    """Récupère les statistiques actuelles du système"""
    try:
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        return {
            'success': True,
            'stats': {
                'cpu_percent': cpu_percent,
                'memory_percent': memory.percent,
                'memory_used_mb': memory.used / (1024 * 1024),
                'memory_total_mb': memory.total / (1024 * 1024),
                'disk_percent': disk.percent,
                'disk_used_gb': disk.used / (1024 * 1024 * 1024),
                'disk_total_gb': disk.total / (1024 * 1024 * 1024),
                'timestamp': datetime.now().isoformat()
            }
        }
    except Exception as e:
        return {'success': False, 'message': str(e)}

def cleanup_old_metrics(days=7):
    """Nettoie les anciennes métriques"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                DELETE FROM system_metrics 
                WHERE timestamp < datetime('now', '-' || ? || ' days')
            ''', (days,))
            
            cursor.execute('''
                DELETE FROM app_metrics 
                WHERE timestamp < datetime('now', '-' || ? || ' days')
            ''', (days,))
            
            cursor.execute('''
                DELETE FROM alerts 
                WHERE resolved = 1 AND timestamp < datetime('now', '-' || ? || ' days')
            ''', (days,))
            
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': 'Métriques nettoyées'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def log_http_request(app_name, method, path, status_code, response_time_ms, ip_address):
    """Enregistre une requête HTTP"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO http_requests 
                (app_name, method, path, status_code, response_time_ms, ip_address)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (app_name, method, path, status_code, response_time_ms, ip_address))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Erreur log requête: {e}")

def update_active_connection(app_name, ip_address):
    """Met à jour ou crée une connexion active"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO active_connections (app_name, ip_address, last_activity)
                VALUES (?, ?, CURRENT_TIMESTAMP)
                ON CONFLICT(app_name, ip_address) DO UPDATE SET
                    last_activity = CURRENT_TIMESTAMP
            ''', (app_name, ip_address))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Erreur connexion active: {e}")

def get_request_stats(hours=24):
    """Récupère les statistiques de requêtes"""
    db_path = _get_monitoring_db_path()
    
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            # Nombre total de requêtes
            cursor.execute('''
                SELECT COUNT(*) as total
                FROM http_requests
                WHERE timestamp > datetime('now', '-' || ? || ' hours')
            ''', (hours,))
            total = cursor.fetchone()['total']
            
            # Requêtes par heure
            cursor.execute('''
                SELECT 
                    strftime('%H:00', timestamp) as hour,
                    COUNT(*) as count
                FROM http_requests
                WHERE timestamp > datetime('now', '-' || ? || ' hours')
                GROUP BY hour
                ORDER BY hour
            ''', (hours,))
            by_hour = [dict(row) for row in cursor.fetchall()]
            
            # Connexions actives (dernières 5 minutes)
            cursor.execute('''
                SELECT COUNT(DISTINCT ip_address) as active
                FROM active_connections
                WHERE last_activity > datetime('now', '-5 minutes')
            ''')
            active_connections = cursor.fetchone()['active']
            
            conn.close()
            
            return {
                'success': True,
                'total_requests': total,
                'requests_by_hour': by_hour,
                'active_connections': active_connections
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}

def start_monitoring_thread():
    """Démarre le thread de monitoring système"""
    def monitor_loop():
        while True:
            record_system_metrics()
            time.sleep(60)  # Toutes les 60 secondes
    
    thread = Thread(target=monitor_loop, daemon=True)
    thread.start()
    return thread

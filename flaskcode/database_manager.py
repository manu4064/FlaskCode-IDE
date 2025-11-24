"""
Gestionnaire de base de données pour les applications Flask
"""
import sqlite3
import os
import json
from datetime import datetime

class DatabaseManager:
    """Gestionnaire de base de données SQLite"""
    
    def __init__(self, db_path):
        self.db_path = db_path
    
    def exists(self):
        """Vérifie si la base existe"""
        return os.path.exists(self.db_path)
    
    def get_tables(self):
        """Liste toutes les tables"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
            tables = [row[0] for row in cursor.fetchall()]
            conn.close()
            return {'success': True, 'tables': tables}
        except sqlite3.Error as e:
            return {'success': False, 'message': str(e)}
    
    def get_table_schema(self, table_name):
        """Récupère le schéma d'une table"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = []
            for row in cursor.fetchall():
                columns.append({
                    'cid': row[0],
                    'name': row[1],
                    'type': row[2],
                    'notnull': bool(row[3]),
                    'default': row[4],
                    'pk': bool(row[5])
                })
            conn.close()
            return {'success': True, 'columns': columns}
        except sqlite3.Error as e:
            return {'success': False, 'message': str(e)}
    
    def execute_query(self, query, params=None):
        """Exécute une requête SQL"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            # Si c'est un SELECT, récupérer les résultats
            if query.strip().upper().startswith('SELECT'):
                rows = cursor.fetchall()
                results = [dict(row) for row in rows]
                conn.close()
                return {'success': True, 'results': results, 'rowcount': len(results)}
            else:
                # Pour INSERT, UPDATE, DELETE
                conn.commit()
                rowcount = cursor.rowcount
                conn.close()
                return {'success': True, 'rowcount': rowcount, 'message': f'{rowcount} ligne(s) affectée(s)'}
        
        except sqlite3.Error as e:
            return {'success': False, 'message': str(e)}
    
    def get_table_data(self, table_name, limit=100, offset=0):
        """Récupère les données d'une table"""
        query = f"SELECT * FROM {table_name} LIMIT ? OFFSET ?"
        return self.execute_query(query, (limit, offset))
    
    def export_table(self, table_name):
        """Exporte une table en JSON"""
        result = self.execute_query(f"SELECT * FROM {table_name}")
        if result['success']:
            return {
                'success': True,
                'data': result['results'],
                'table': table_name,
                'exported_at': datetime.now().isoformat()
            }
        return result
    
    def import_table(self, table_name, data):
        """Importe des données dans une table"""
        if not data:
            return {'success': False, 'message': 'Aucune donnée à importer'}
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Récupérer les colonnes
            columns = list(data[0].keys())
            placeholders = ','.join(['?' for _ in columns])
            columns_str = ','.join(columns)
            
            query = f"INSERT INTO {table_name} ({columns_str}) VALUES ({placeholders})"
            
            for row in data:
                values = [row.get(col) for col in columns]
                cursor.execute(query, values)
            
            conn.commit()
            conn.close()
            return {'success': True, 'message': f'{len(data)} ligne(s) importée(s)'}
        
        except sqlite3.Error as e:
            return {'success': False, 'message': str(e)}
    
    def create_backup(self, backup_path):
        """Crée une sauvegarde de la base"""
        try:
            import shutil
            shutil.copy2(self.db_path, backup_path)
            return {'success': True, 'message': 'Backup créé', 'path': backup_path}
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def restore_backup(self, backup_path):
        """Restaure une sauvegarde"""
        try:
            import shutil
            if not os.path.exists(backup_path):
                return {'success': False, 'message': 'Fichier de backup introuvable'}
            
            shutil.copy2(backup_path, self.db_path)
            return {'success': True, 'message': 'Backup restauré'}
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def vacuum(self):
        """Optimise la base de données"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.execute('VACUUM')
            conn.close()
            return {'success': True, 'message': 'Base de données optimisée'}
        except sqlite3.Error as e:
            return {'success': False, 'message': str(e)}
    
    def get_stats(self):
        """Récupère les statistiques de la base"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Taille du fichier
            file_size = os.path.getsize(self.db_path)
            
            # Nombre de tables
            cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table'")
            table_count = cursor.fetchone()[0]
            
            # Taille de chaque table
            tables_info = []
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            for (table_name,) in cursor.fetchall():
                cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
                row_count = cursor.fetchone()[0]
                tables_info.append({
                    'name': table_name,
                    'rows': row_count
                })
            
            conn.close()
            
            return {
                'success': True,
                'file_size': file_size,
                'file_size_mb': round(file_size / (1024 * 1024), 2),
                'table_count': table_count,
                'tables': tables_info
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}

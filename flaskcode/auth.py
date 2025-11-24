"""
Système d'authentification pour FlaskCode
"""
import sqlite3
import os
import hashlib
import secrets
from functools import wraps
from threading import Lock
from flask import session, redirect, url_for, request, g

DB_LOCK = Lock()

def _get_auth_db_path():
    """Retourne le chemin de la base d'authentification"""
    return os.path.join(os.getcwd(), 'flaskcode_auth.db')

def init_auth_db():
    """Initialise la base de données d'authentification"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Table des utilisateurs
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                email TEXT,
                role TEXT DEFAULT 'developer',
                is_active BOOLEAN DEFAULT 1,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                last_login DATETIME
            )
        ''')
        
        # Table des sessions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                session_token TEXT NOT NULL UNIQUE,
                ip_address TEXT,
                user_agent TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                expires_at DATETIME,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')
        
        # Table des permissions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS permissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                app_name TEXT,
                can_read BOOLEAN DEFAULT 1,
                can_write BOOLEAN DEFAULT 0,
                can_execute BOOLEAN DEFAULT 0,
                can_delete BOOLEAN DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users(id),
                UNIQUE(user_id, app_name)
            )
        ''')
        
        # Créer un utilisateur admin par défaut si aucun utilisateur n'existe
        cursor.execute('SELECT COUNT(*) FROM users')
        if cursor.fetchone()[0] == 0:
            admin_password = hash_password('admin')
            cursor.execute('''
                INSERT INTO users (username, password_hash, email, role)
                VALUES (?, ?, ?, ?)
            ''', ('admin', admin_password, 'admin@flaskcode.local', 'admin'))
        
        conn.commit()
        conn.close()

def hash_password(password):
    """Hash un mot de passe avec SHA256 et salt"""
    salt = secrets.token_hex(16)
    pwd_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    return f"{salt}${pwd_hash}"

def verify_password(password, password_hash):
    """Vérifie un mot de passe"""
    try:
        salt, pwd_hash = password_hash.split('$')
        return hashlib.sha256((password + salt).encode()).hexdigest() == pwd_hash
    except:
        return False

def create_user(username, password, email=None, role='developer'):
    """Crée un nouvel utilisateur"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            password_hash = hash_password(password)
            cursor.execute('''
                INSERT INTO users (username, password_hash, email, role)
                VALUES (?, ?, ?, ?)
            ''', (username, password_hash, email, role))
            
            user_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return {'success': True, 'user_id': user_id, 'message': 'Utilisateur créé'}
        except sqlite3.IntegrityError:
            return {'success': False, 'message': 'Nom d\'utilisateur déjà existant'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def authenticate_user(username, password):
    """Authentifie un utilisateur"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM users 
                WHERE username = ? AND is_active = 1
            ''', (username,))
            
            user = cursor.fetchone()
            conn.close()
            
            if user and verify_password(password, user['password_hash']):
                return {'success': True, 'user': dict(user)}
            else:
                return {'success': False, 'message': 'Identifiants invalides'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_user_by_id(user_id):
    """Récupère un utilisateur par son ID"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
            user = cursor.fetchone()
            conn.close()
            
            if user:
                return {'success': True, 'user': dict(user)}
            else:
                return {'success': False, 'message': 'Utilisateur non trouvé'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_all_users():
    """Récupère tous les utilisateurs"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT id, username, email, role, is_active, created_at, last_login FROM users')
            users = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'users': users}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def update_user(user_id, **kwargs):
    """Met à jour un utilisateur"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Construire la requête UPDATE dynamiquement
            fields = []
            values = []
            
            if 'email' in kwargs:
                fields.append('email = ?')
                values.append(kwargs['email'])
            
            if 'role' in kwargs:
                fields.append('role = ?')
                values.append(kwargs['role'])
            
            if 'is_active' in kwargs:
                fields.append('is_active = ?')
                values.append(kwargs['is_active'])
            
            if 'password' in kwargs:
                fields.append('password_hash = ?')
                values.append(hash_password(kwargs['password']))
            
            if 'last_login' in kwargs and kwargs['last_login']:
                fields.append('last_login = CURRENT_TIMESTAMP')
            
            if not fields:
                return {'success': False, 'message': 'Aucun champ à mettre à jour'}
            
            values.append(user_id)
            query = f"UPDATE users SET {', '.join(fields)} WHERE id = ?"
            
            cursor.execute(query, values)
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': 'Utilisateur mis à jour'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def delete_user(user_id):
    """Supprime un utilisateur"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Ne pas supprimer le dernier admin
            cursor.execute('SELECT COUNT(*) FROM users WHERE role = "admin" AND is_active = 1')
            admin_count = cursor.fetchone()[0]
            
            cursor.execute('SELECT role FROM users WHERE id = ?', (user_id,))
            user = cursor.fetchone()
            
            if user and user[0] == 'admin' and admin_count <= 1:
                conn.close()
                return {'success': False, 'message': 'Impossible de supprimer le dernier administrateur'}
            
            cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
            cursor.execute('DELETE FROM permissions WHERE user_id = ?', (user_id,))
            cursor.execute('DELETE FROM sessions WHERE user_id = ?', (user_id,))
            
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': 'Utilisateur supprimé'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def check_permission(user_id, app_name, permission_type='read'):
    """Vérifie si un utilisateur a une permission sur une application"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Les admins ont tous les droits
            cursor.execute('SELECT role FROM users WHERE id = ?', (user_id,))
            user = cursor.fetchone()
            if user and user[0] == 'admin':
                conn.close()
                return True
            
            # Vérifier la permission spécifique
            column = f'can_{permission_type}'
            cursor.execute(f'''
                SELECT {column} FROM permissions 
                WHERE user_id = ? AND (app_name = ? OR app_name IS NULL)
            ''', (user_id, app_name))
            
            result = cursor.fetchone()
            conn.close()
            
            return result and result[0] == 1
        except Exception as e:
            return False

def set_permission(user_id, app_name, can_read=True, can_write=False, can_execute=False, can_delete=False):
    """Définit les permissions d'un utilisateur sur une application"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO permissions (user_id, app_name, can_read, can_write, can_execute, can_delete)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(user_id, app_name) DO UPDATE SET
                    can_read = excluded.can_read,
                    can_write = excluded.can_write,
                    can_execute = excluded.can_execute,
                    can_delete = excluded.can_delete
            ''', (user_id, app_name, can_read, can_write, can_execute, can_delete))
            
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': 'Permissions mises à jour'}
        except Exception as e:
            return {'success': False, 'message': str(e)}

def get_user_permissions(user_id):
    """Récupère toutes les permissions d'un utilisateur"""
    db_path = _get_auth_db_path()
    with DB_LOCK:
        try:
            conn = sqlite3.connect(db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM permissions WHERE user_id = ?
            ''', (user_id,))
            
            permissions = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return {'success': True, 'permissions': permissions}
        except Exception as e:
            return {'success': False, 'message': str(e)}

# Décorateurs Flask
def login_required(f):
    """Décorateur pour protéger les routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('flaskcode.login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Décorateur pour les routes admin uniquement"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('flaskcode.login', next=request.url))
        
        user_result = get_user_by_id(session['user_id'])
        if not user_result['success'] or user_result['user']['role'] != 'admin':
            return "Accès refusé", 403
        
        return f(*args, **kwargs)
    return decorated_function

"""
Système de contrôle d'accès basé sur les rôles et permissions
"""
from functools import wraps
from flask import session, abort, g
from .auth import get_user_by_id, check_permission

def get_current_user():
    """Récupère l'utilisateur actuel depuis la session"""
    if 'user_id' not in session:
        return None
    
    user_result = get_user_by_id(session['user_id'])
    if user_result['success']:
        return user_result['user']
    return None

def require_permission(app_name=None, permission_type='read'):
    """Décorateur pour vérifier les permissions sur une application
    
    Args:
        app_name: Nom de l'application (None pour global)
        permission_type: Type de permission (read, write, execute, delete)
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            # Vérifier si l'utilisateur est connecté
            if 'user_id' not in session:
                abort(401, 'Authentification requise')
            
            user_id = session['user_id']
            user_role = session.get('role', 'viewer')
            
            # Les admins ont tous les droits
            if user_role == 'admin':
                return f(*args, **kwargs)
            
            # Récupérer le nom de l'app depuis les kwargs si non fourni
            target_app = app_name
            if target_app is None and 'app_name' in kwargs:
                target_app = kwargs['app_name']
            
            # Vérifier la permission
            if target_app and not check_permission(user_id, target_app, permission_type):
                abort(403, f'Permission refusée: {permission_type} sur {target_app}')
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def can_read(app_name):
    """Vérifie si l'utilisateur peut lire une application"""
    if 'user_id' not in session:
        return False
    
    if session.get('role') == 'admin':
        return True
    
    return check_permission(session['user_id'], app_name, 'read')

def can_write(app_name):
    """Vérifie si l'utilisateur peut écrire dans une application"""
    if 'user_id' not in session:
        return False
    
    if session.get('role') == 'admin':
        return True
    
    return check_permission(session['user_id'], app_name, 'write')

def can_execute(app_name):
    """Vérifie si l'utilisateur peut exécuter une application"""
    if 'user_id' not in session:
        return False
    
    if session.get('role') == 'admin':
        return True
    
    return check_permission(session['user_id'], app_name, 'execute')

def can_delete(app_name):
    """Vérifie si l'utilisateur peut supprimer une application"""
    if 'user_id' not in session:
        return False
    
    if session.get('role') == 'admin':
        return True
    
    return check_permission(session['user_id'], app_name, 'delete')

def filter_apps_by_permission(apps, permission_type='read'):
    """Filtre les applications selon les permissions de l'utilisateur"""
    if 'user_id' not in session:
        return []
    
    if session.get('role') == 'admin':
        return apps
    
    user_id = session['user_id']
    filtered = []
    
    for app in apps:
        if check_permission(user_id, app, permission_type):
            filtered.append(app)
    
    return filtered

def get_user_permissions(app_name):
    """Récupère toutes les permissions de l'utilisateur sur une application"""
    if 'user_id' not in session:
        return {
            'can_read': False,
            'can_write': False,
            'can_execute': False,
            'can_delete': False
        }
    
    if session.get('role') == 'admin':
        return {
            'can_read': True,
            'can_write': True,
            'can_execute': True,
            'can_delete': True
        }
    
    user_id = session['user_id']
    
    return {
        'can_read': check_permission(user_id, app_name, 'read'),
        'can_write': check_permission(user_id, app_name, 'write'),
        'can_execute': check_permission(user_id, app_name, 'execute'),
        'can_delete': check_permission(user_id, app_name, 'delete')
    }

def init_access_control(app):
    """Initialise le contrôle d'accès dans l'application Flask"""
    
    @app.before_request
    def load_user():
        """Charge l'utilisateur dans g pour chaque requête"""
        g.user = get_current_user()
        g.is_admin = session.get('role') == 'admin' if 'user_id' in session else False
    
    @app.context_processor
    def inject_permissions():
        """Injecte les fonctions de permission dans les templates"""
        return dict(
            can_read=can_read,
            can_write=can_write,
            can_execute=can_execute,
            can_delete=can_delete,
            get_user_permissions=get_user_permissions,
            current_user=g.get('user'),
            is_admin=g.get('is_admin', False)
        )

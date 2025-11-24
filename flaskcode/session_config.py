"""
Configuration des sessions Flask
"""
import os
from datetime import timedelta

def configure_session(app):
    """Configure les sessions Flask pour être persistantes"""
    
    # Type de session
    app.config['SESSION_TYPE'] = 'filesystem'
    
    # Dossier pour stocker les sessions
    session_dir = os.path.join(os.getcwd(), 'flask_sessions')
    if not os.path.exists(session_dir):
        os.makedirs(session_dir, exist_ok=True)
    app.config['SESSION_FILE_DIR'] = session_dir
    
    # Durée de vie de la session (7 jours)
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)
    
    # Cookie sécurisé
    app.config['SESSION_COOKIE_NAME'] = 'flaskcode_session'
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
    
    # En production, activer HTTPS
    # app.config['SESSION_COOKIE_SECURE'] = True
    
    # Clé secrète (à changer en production)
    if not app.config.get('SECRET_KEY'):
        app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    return app

"""flaskcode Flask Blueprint"""
import os
from datetime import timedelta

from flask import Blueprint, current_app, g, abort, session

from . import default_config
from ._version import __version__


__title__ = 'flaskcode'
__author__ = 'Sujeet Kumar'
__email__ = 'sujeetkv90@gmail.com'
__uri__ = 'https://github.com/sujeetkv/flaskcode'
__description__ = 'Web based code editor on python flask framework'
__license__ = 'MIT'
__copyright__ = 'Copyright (c) 2019 Sujeet Kumar <sujeetkv90@gmail.com>'
__status__ = 'Development'


blueprint = Blueprint(
    'flaskcode',
    __name__,
    static_folder='static',
    template_folder='templates',
)


@blueprint.url_value_preprocessor
def manipulate_url_values(endpoint, values):
    if endpoint != 'flaskcode.static':
        # Skip basepath resolution for control panel, app management, and proxy endpoints
        if endpoint in (
            'flaskcode.control_panel',
            'flaskcode.list_apps',
            'flaskcode.create_app',
            'flaskcode.start_app',
            'flaskcode.stop_app',
            'flaskcode.proxy_app',  # Ajout de la route proxy
        ):
            return
        app_name = None
        if values and 'app_name' in values:
            app_name = values.get('app_name')
        resource_basepath = None
        if app_name:
            apps_basepath = current_app.config.get('FLASKCODE_APPS_BASEPATH') or os.path.join(os.getcwd(), 'apps')
            resource_basepath = os.path.join(apps_basepath, app_name)
            g.app_name = app_name
        else:
            resource_basepath = current_app.config.get('FLASKCODE_RESOURCE_BASEPATH')
        if resource_basepath and os.path.isdir(resource_basepath):
            g.flaskcode_resource_basepath = os.path.abspath(resource_basepath).rstrip('/\\')
        elif app_name:
            # Si l'app existe mais le dossier n'est pas encore créé, on ne fait pas d'abort
            g.flaskcode_resource_basepath = os.path.abspath(resource_basepath).rstrip('/\\') if resource_basepath else None
        else:
            abort(500, '`FLASKCODE_RESOURCE_BASEPATH` is not a valid directory path')


@blueprint.context_processor
def process_template_context():
    return dict(
        app_version=__version__,
        app_title=current_app.config.get('FLASKCODE_APP_TITLE', default_config.FLASKCODE_APP_TITLE),
        editor_theme=current_app.config.get('FLASKCODE_EDITOR_THEME', default_config.FLASKCODE_EDITOR_THEME),
        app_name=getattr(g, 'app_name', None),
    )


@blueprint.before_request
def log_request():
    """Enregistre chaque requête pour les statistiques"""
    from flask import request
    import time
    g.request_start_time = time.time()


@blueprint.after_request
def log_response(response):
    """Enregistre la réponse et les métriques"""
    from flask import request
    import time
    
    try:
        # Calculer le temps de réponse
        if hasattr(g, 'request_start_time'):
            response_time = (time.time() - g.request_start_time) * 1000  # en ms
        else:
            response_time = 0
        
        # Enregistrer la requête
        from .monitoring import log_http_request, update_active_connection
        
        app_name = getattr(g, 'app_name', 'flaskcode')
        ip_address = request.remote_addr or 'unknown'
        
        log_http_request(
            app_name=app_name,
            method=request.method,
            path=request.path,
            status_code=response.status_code,
            response_time_ms=response_time,
            ip_address=ip_address
        )
        
        update_active_connection(app_name, ip_address)
    except Exception as e:
        # Ne pas bloquer la requête en cas d'erreur de logging
        print(f"Erreur logging requête: {e}")
    
    return response


from . import views

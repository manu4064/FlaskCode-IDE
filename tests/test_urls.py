#!/usr/bin/env python
"""
Script de test pour vérifier les URLs générées
"""
from flaskcode.cli import create_flask_app
import os

def test_urls():
    """Teste la génération des URLs"""
    print("=" * 60)
    print("🔍 Test des URLs - FlaskCode IDE")
    print("=" * 60)
    print()
    
    # Créer l'app
    app = create_flask_app()
    app.config['FLASKCODE_APPS_BASEPATH'] = os.path.join(os.getcwd(), 'apps')
    
    with app.test_request_context():
        from flask import url_for
        
        print("📋 URLs du Tableau de Bord:")
        print(f"  Control Panel: {url_for('flaskcode.control_panel')}")
        print(f"  List Apps: {url_for('flaskcode.list_apps')}")
        print(f"  Create App: {url_for('flaskcode.create_app')}")
        print()
        
        print("📋 URLs pour une Application (test_app):")
        try:
            print(f"  Editor: {url_for('flaskcode.index_app', app_name='test_app')}")
            print(f"  Resource Data: {url_for('flaskcode.resource_data_app', app_name='test_app', file_path='app.py')}")
            print(f"  Update Resource: {url_for('flaskcode.update_resource_data_app', app_name='test_app', file_path='app.py')}")
            print(f"  Delete Resource: {url_for('flaskcode.delete_resource_app', app_name='test_app', file_path='app.py')}")
            print(f"  Proxy App: {url_for('flaskcode.proxy_app', app_name='test_app')}")
        except Exception as e:
            print(f"  ❌ Erreur: {e}")
        print()
        
        print("📋 Toutes les Routes:")
        for rule in app.url_map.iter_rules():
            if 'flaskcode' in rule.endpoint:
                print(f"  {rule.endpoint:40} {rule.rule}")
        print()
    
    print("=" * 60)
    print("✅ Test terminé")
    print("=" * 60)

if __name__ == '__main__':
    test_urls()

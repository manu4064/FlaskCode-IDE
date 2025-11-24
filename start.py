#!/usr/bin/env python
"""
Script de démarrage amélioré pour FlaskCode IDE
"""
import os
import sys

def main():
    """Démarre FlaskCode avec une configuration optimale"""
    
    print("=" * 60)
    print("🚀 FlaskCode IDE - Environnement de Développement Flask")
    print("=" * 60)
    print()
    
    # Configuration par défaut
    host = os.environ.get('FLASKCODE_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASKCODE_PORT', '5001'))
    apps_path = os.environ.get('FLASKCODE_APPS_BASEPATH', os.path.join(os.getcwd(), 'apps'))
    
    # Créer le dossier apps s'il n'existe pas
    if not os.path.exists(apps_path):
        print(f"📁 Création du dossier des applications: {apps_path}")
        os.makedirs(apps_path, exist_ok=True)
    
    print(f"🌐 Serveur: http://{host}:{port}/")
    print(f"📂 Dossier des apps: {apps_path}")
    print(f"🎨 Thème: Indigo → Émeraude")
    print()
    print("💡 Conseils:")
    print("   - Créez une nouvelle app depuis le tableau de bord")
    print("   - Éditez le code avec Monaco Editor")
    print("   - Démarrez vos apps et accédez-y via /{nom_app}/app/")
    print()
    print("⌨️  Appuyez sur Ctrl+C pour arrêter le serveur")
    print("=" * 60)
    print()
    
    # Importer et lancer Flask
    try:
        from flaskcode.cli import create_flask_app
        
        app = create_flask_app()
        app.config['FLASKCODE_APPS_BASEPATH'] = apps_path
        app.config['FLASKCODE_EDITOR_THEME'] = 'vs-dark'
        
        # Lancer le serveur
        app.run(host=host, port=port, debug=True)
        
    except KeyboardInterrupt:
        print("\n\n👋 Arrêt du serveur FlaskCode IDE")
        print("À bientôt!")
        return 0
    except Exception as e:
        print(f"\n❌ Erreur: {e}", file=sys.stderr)
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())

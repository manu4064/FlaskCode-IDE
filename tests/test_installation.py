#!/usr/bin/env python
"""
Script de test pour vérifier l'installation de FlaskCode IDE
"""
import sys
import os

def test_imports():
    """Teste que tous les modules nécessaires sont importables"""
    print("🔍 Test des imports...")
    
    try:
        import flask
        print("  ✅ Flask installé")
    except ImportError:
        print("  ❌ Flask manquant - Installez avec: pip install flask")
        return False
    
    try:
        import requests
        print("  ✅ Requests installé")
    except ImportError:
        print("  ❌ Requests manquant - Installez avec: pip install requests")
        return False
    
    try:
        import flaskcode
        print("  ✅ FlaskCode importable")
    except ImportError as e:
        print(f"  ❌ FlaskCode non importable: {e}")
        return False
    
    return True

def test_structure():
    """Vérifie la structure des fichiers"""
    print("\n📁 Test de la structure...")
    
    required_files = [
        'flaskcode/__init__.py',
        'flaskcode/views.py',
        'flaskcode/utils.py',
        'flaskcode/cli.py',
        'flaskcode/default_config.py',
        'flaskcode/static/css/modern-theme.css',
        'flaskcode/templates/flaskcode/_base.html',
        'flaskcode/templates/flaskcode/control_panel.html',
        'flaskcode/templates/flaskcode/index.html',
    ]
    
    all_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} manquant")
            all_exist = False
    
    return all_exist

def test_apps_directory():
    """Vérifie/crée le dossier apps"""
    print("\n📂 Test du dossier apps...")
    
    apps_dir = os.path.join(os.getcwd(), 'apps')
    
    if not os.path.exists(apps_dir):
        print(f"  ℹ️  Création du dossier: {apps_dir}")
        try:
            os.makedirs(apps_dir, exist_ok=True)
            print("  ✅ Dossier créé")
        except Exception as e:
            print(f"  ❌ Erreur lors de la création: {e}")
            return False
    else:
        print(f"  ✅ Dossier existe: {apps_dir}")
    
    return True

def test_demo_app():
    """Vérifie l'application de démonstration"""
    print("\n🎯 Test de l'application de démonstration...")
    
    demo_app_path = os.path.join('apps', 'demo_app', 'app.py')
    
    if os.path.exists(demo_app_path):
        print(f"  ✅ Application de démo trouvée: {demo_app_path}")
        return True
    else:
        print(f"  ℹ️  Application de démo non trouvée (optionnel)")
        return True

def main():
    """Exécute tous les tests"""
    print("=" * 60)
    print("🧪 Test d'Installation - FlaskCode IDE")
    print("=" * 60)
    print()
    
    tests = [
        ("Imports", test_imports),
        ("Structure", test_structure),
        ("Dossier Apps", test_apps_directory),
        ("Application Démo", test_demo_app),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ Erreur lors du test '{name}': {e}")
            results.append((name, False))
    
    print("\n" + "=" * 60)
    print("📊 Résultats des Tests")
    print("=" * 60)
    
    all_passed = True
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
        if not result:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 Tous les tests sont passés!")
        print("\n💡 Pour démarrer FlaskCode IDE:")
        print("   python start.py")
        print("   ou")
        print("   python run_dev.py")
        print("\n🌐 Puis ouvrez: http://localhost:5001/")
        return 0
    else:
        print("\n⚠️  Certains tests ont échoué.")
        print("   Vérifiez les erreurs ci-dessus et corrigez-les.")
        print("\n📦 Installation des dépendances:")
        print("   pip install -r requirements.txt")
        return 1

if __name__ == '__main__':
    sys.exit(main())

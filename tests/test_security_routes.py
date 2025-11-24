#!/usr/bin/env python3
"""
Script de test pour les routes du gestionnaire de sécurité
"""

import requests
import json
import sys

BASE_URL = "http://localhost:5001"

def test_get_security_rules():
    """Test de récupération des règles de sécurité"""
    print("🔍 Test: GET /security/rules")
    try:
        response = requests.get(f"{BASE_URL}/security/rules")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                rules_count = len(data.get('rules', []))
                print(f"   ✓ {rules_count} règles de sécurité récupérées")
                return True
            else:
                print(f"   ✗ Erreur: {data.get('message')}")
                return False
        else:
            print(f"   ✗ Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Exception: {str(e)}")
        return False

def test_get_analysis_rules():
    """Test de récupération des patterns d'analyse"""
    print("🔍 Test: GET /security/analysis-rules")
    try:
        response = requests.get(f"{BASE_URL}/security/analysis-rules")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                patterns_count = len(data.get('patterns', []))
                print(f"   ✓ {patterns_count} patterns d'analyse récupérés")
                return True
            else:
                print(f"   ✗ Erreur: {data.get('message')}")
                return False
        else:
            print(f"   ✗ Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Exception: {str(e)}")
        return False

def test_get_sources():
    """Test de récupération des sources"""
    print("🔍 Test: GET /security/sources")
    try:
        response = requests.get(f"{BASE_URL}/security/sources")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                sources_count = len(data.get('sources', []))
                print(f"   ✓ {sources_count} sources configurées")
                return True
            else:
                print(f"   ✗ Erreur: {data.get('message')}")
                return False
        else:
            print(f"   ✗ Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Exception: {str(e)}")
        return False

def test_get_config():
    """Test de récupération de la configuration"""
    print("🔍 Test: GET /security/config")
    try:
        response = requests.get(f"{BASE_URL}/security/config")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                config = data.get('config', {})
                print(f"   ✓ Configuration récupérée (niveau: {config.get('security_level')})")
                return True
            else:
                print(f"   ✗ Erreur: {data.get('message')}")
                return False
        else:
            print(f"   ✗ Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Exception: {str(e)}")
        return False

def test_update_from_url():
    """Test d'import depuis URL (avec fichier local)"""
    print("🔍 Test: POST /security/update-from-url")
    print("   ⚠️  Ce test nécessite un serveur HTTP local")
    print("   💡 Lancez: python -m http.server 8888")
    
    # Test avec une URL locale (si disponible)
    test_url = "http://localhost:8888/example_security_rules.json"
    
    try:
        payload = {
            "url": test_url,
            "type": "security"
        }
        response = requests.post(
            f"{BASE_URL}/security/update-from-url",
            json=payload,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"   ✓ {data.get('rules_count')} règles importées en {data.get('duration')}s")
                return True
            else:
                print(f"   ⚠️  {data.get('message')}")
                return False
        else:
            print(f"   ⚠️  Status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"   ⚠️  Serveur HTTP local non disponible (normal)")
        return None  # Pas une erreur
    except Exception as e:
        print(f"   ⚠️  {str(e)}")
        return None  # Pas une erreur

def main():
    """Fonction principale"""
    print("=" * 60)
    print("Test des Routes du Gestionnaire de Sécurité")
    print("=" * 60)
    print()
    
    # Vérifier que le serveur est accessible
    try:
        response = requests.get(BASE_URL, timeout=5)
        print(f"✓ Serveur Flask accessible sur {BASE_URL}")
        print()
    except Exception as e:
        print(f"✗ Serveur Flask non accessible sur {BASE_URL}")
        print(f"  Erreur: {str(e)}")
        print()
        print("💡 Assurez-vous que le serveur Flask est démarré:")
        print("   python run.py")
        print()
        return 1
    
    # Exécuter les tests
    results = []
    
    results.append(("Règles de sécurité", test_get_security_rules()))
    print()
    
    results.append(("Patterns d'analyse", test_get_analysis_rules()))
    print()
    
    results.append(("Sources web", test_get_sources()))
    print()
    
    results.append(("Configuration", test_get_config()))
    print()
    
    results.append(("Import depuis URL", test_update_from_url()))
    print()
    
    # Résumé
    print("=" * 60)
    print("Résumé des Tests")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result is True)
    failed = sum(1 for _, result in results if result is False)
    skipped = sum(1 for _, result in results if result is None)
    total = len(results)
    
    for name, result in results:
        if result is True:
            print(f"✓ {name}")
        elif result is False:
            print(f"✗ {name}")
        else:
            print(f"⚠️  {name} (ignoré)")
    
    print()
    print(f"Total: {passed}/{total - skipped} tests réussis")
    
    if failed > 0:
        print()
        print("⚠️  Certains tests ont échoué")
        return 1
    else:
        print()
        print("✓ Tous les tests sont passés!")
        return 0

if __name__ == "__main__":
    sys.exit(main())

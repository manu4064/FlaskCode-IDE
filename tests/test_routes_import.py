#!/usr/bin/env python3
"""
Test complet des routes d'import de règles
"""

import requests
import json

BASE_URL = "http://localhost:5001"

def test_get_security_rules():
    """Test GET /api/security/rules"""
    print("🧪 Test 1: GET /api/security/rules")
    try:
        response = requests.get(f"{BASE_URL}/api/security/rules", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✓ {len(data.get('rules', []))} règles récupérées")
            return True
        else:
            print(f"   ✗ Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Erreur: {str(e)}")
        return False

def test_get_analysis_patterns():
    """Test GET /api/analysis/patterns"""
    print("\n🧪 Test 2: GET /api/analysis/patterns")
    try:
        response = requests.get(f"{BASE_URL}/api/analysis/patterns", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✓ {len(data.get('patterns', []))} patterns récupérés")
            return True
        else:
            print(f"   ✗ Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Erreur: {str(e)}")
        return False

def test_import_security_rules():
    """Test POST /api/security/import"""
    print("\n🧪 Test 3: POST /api/security/import")
    
    # Données de test avec corrections automatiques
    test_data = {
        "mode": "add_only",
        "rules": [
            {
                "id": "TEST001",  # Sera corrigé en TEST-001
                "name": "Test Rule",
                "severity": "critique",  # Sera corrigé en critical
                "pattern": r"test\s*\(",
                "description": "Règle de test",
                "recommendation": "Ceci est un test"
            }
        ]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/security/import",
            json=test_data,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                stats = data.get('stats', {})
                print(f"   ✓ Import réussi!")
                print(f"   ✓ Ajoutées: {stats.get('added', 0)}")
                print(f"   ✓ Validées: {stats.get('validated', 0)}")
                print(f"   ✓ Total: {stats.get('total', 0)}")
                return True
            else:
                print(f"   ✗ Échec: {data.get('message')}")
                return False
        else:
            print(f"   ✗ Status: {response.status_code}")
            try:
                print(f"   ✗ Message: {response.json().get('message')}")
            except:
                pass
            return False
    except Exception as e:
        print(f"   ✗ Erreur: {str(e)}")
        return False

def test_import_analysis_patterns():
    """Test POST /api/analysis/import"""
    print("\n🧪 Test 4: POST /api/analysis/import")
    
    # Données de test
    test_data = {
        "mode": "add_only",
        "patterns": [
            {
                "id": "TEST-E001",
                "name": "Test Pattern",
                "severity": "medium",  # Sera mappé à warning
                "pattern": r"test",
                "category": "test category"  # Sera nettoyé
            }
        ]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/analysis/import",
            json=test_data,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                stats = data.get('stats', {})
                print(f"   ✓ Import réussi!")
                print(f"   ✓ Ajoutées: {stats.get('added', 0)}")
                print(f"   ✓ Validées: {stats.get('validated', 0)}")
                print(f"   ✓ Total: {stats.get('total', 0)}")
                return True
            else:
                print(f"   ✗ Échec: {data.get('message')}")
                return False
        else:
            print(f"   ✗ Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Erreur: {str(e)}")
        return False

def test_import_from_file():
    """Test POST /api/security/import-file"""
    print("\n🧪 Test 5: POST /api/security/import-file")
    
    # Charger un fichier d'exemple
    try:
        with open('sources_json/security_rules_bandit.json', 'r', encoding='utf-8') as f:
            file_data = json.load(f)
        
        payload = {
            "mode": "add_only",
            "data": file_data
        }
        
        response = requests.post(
            f"{BASE_URL}/api/security/import-file",
            json=payload,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                stats = data.get('stats', {})
                print(f"   ✓ Import fichier réussi!")
                print(f"   ✓ Règles importées: {stats.get('validated', 0)}")
                return True
            else:
                print(f"   ✗ Échec: {data.get('message')}")
                return False
        else:
            print(f"   ✗ Status: {response.status_code}")
            return False
    except FileNotFoundError:
        print(f"   ⚠️  Fichier non trouvé (normal si pas encore créé)")
        return None
    except Exception as e:
        print(f"   ✗ Erreur: {str(e)}")
        return False

def test_validate_rules():
    """Test POST /api/security/validate"""
    print("\n🧪 Test 6: POST /api/security/validate")
    
    test_rules = {
        "rules": [
            {
                "id": "VAL001",
                "name": "Valid Rule",
                "severity": "high",
                "pattern": r"valid",
                "description": "Test",
                "recommendation": "Test"
            },
            {
                "id": "INVALID",
                "name": "Invalid Rule"
                # Champs manquants
            }
        ]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/security/validate",
            json=test_rules,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✓ Validation effectuée")
            print(f"   ✓ Valides: {data.get('valid_count', 0)}")
            print(f"   ✓ Invalides: {data.get('invalid_count', 0)}")
            return True
        else:
            print(f"   ✗ Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Erreur: {str(e)}")
        return False

def main():
    """Fonction principale"""
    print("=" * 70)
    print("Test des Routes d'Import de Règles")
    print("=" * 70)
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
        print("💡 Démarrez le serveur:")
        print("   python main.py")
        print()
        return 1
    
    # Exécuter les tests
    results = []
    
    results.append(("GET security rules", test_get_security_rules()))
    results.append(("GET analysis patterns", test_get_analysis_patterns()))
    results.append(("POST import security", test_import_security_rules()))
    results.append(("POST import analysis", test_import_analysis_patterns()))
    results.append(("POST import file", test_import_from_file()))
    results.append(("POST validate", test_validate_rules()))
    
    # Résumé
    print("\n" + "=" * 70)
    print("Résumé des Tests")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result is True)
    failed = sum(1 for _, result in results if result is False)
    skipped = sum(1 for _, result in results if result is None)
    total = len(results) - skipped
    
    for name, result in results:
        if result is True:
            print(f"✓ {name}")
        elif result is False:
            print(f"✗ {name}")
        else:
            print(f"⚠️  {name} (ignoré)")
    
    print()
    print(f"Total: {passed}/{total} tests réussis")
    
    if failed == 0:
        print()
        print("✅ Tous les tests sont passés!")
        print()
        print("Les routes d'import sont fonctionnelles:")
        print("  • GET  /api/security/rules")
        print("  • GET  /api/analysis/patterns")
        print("  • POST /api/security/import")
        print("  • POST /api/analysis/import")
        print("  • POST /api/security/import-file")
        print("  • POST /api/security/validate")
        return 0
    else:
        print()
        print("⚠️  Certains tests ont échoué")
        return 1

if __name__ == "__main__":
    exit(main())

#!/usr/bin/env python3
"""
Script de test pour l'import depuis URL
"""

import requests
import json

# Configuration
FLASK_URL = "http://localhost:5001"
HTTP_SERVER_URL = "http://localhost:8888"

def test_serveur_http():
    """Teste si le serveur HTTP est accessible"""
    print("🧪 Test 1: Serveur HTTP local")
    try:
        response = requests.get(f"{HTTP_SERVER_URL}/sources_json/security_rules_bandit.json", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✓ Serveur HTTP accessible")
            print(f"   ✓ Fichier JSON valide: {len(data.get('rules', []))} règles")
            return True
        else:
            print(f"   ✗ Status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"   ✗ Serveur HTTP non accessible sur {HTTP_SERVER_URL}")
        print(f"   💡 Lancez: python import_depuis_sources.py --server")
        return False
    except Exception as e:
        print(f"   ✗ Erreur: {str(e)}")
        return False

def test_serveur_flask():
    """Teste si le serveur Flask est accessible"""
    print("\n🧪 Test 2: Serveur Flask")
    try:
        response = requests.get(f"{FLASK_URL}/security/rules", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✓ Serveur Flask accessible")
            print(f"   ✓ {len(data.get('rules', []))} règles actuelles")
            return True
        else:
            print(f"   ✗ Status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"   ✗ Serveur Flask non accessible sur {FLASK_URL}")
        print(f"   💡 Lancez: python main.py")
        return False
    except Exception as e:
        print(f"   ✗ Erreur: {str(e)}")
        return False

def test_import_url():
    """Teste l'import depuis URL"""
    print("\n🧪 Test 3: Import depuis URL")
    
    url = f"{HTTP_SERVER_URL}/sources_json/security_rules_bandit.json"
    
    try:
        # Préparer les données
        payload = {
            "url": url,
            "type": "security"
        }
        
        print(f"   📤 Envoi de la requête...")
        print(f"   URL: {url}")
        print(f"   Type: security")
        
        # Envoyer la requête
        response = requests.post(
            f"{FLASK_URL}/security/update-from-url",
            json=payload,
            timeout=30
        )
        
        print(f"   📥 Réponse reçue: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"   ✓ Import réussi!")
                print(f"   ✓ {data.get('rules_count')} règles importées")
                print(f"   ✓ Durée: {data.get('duration')}s")
                return True
            else:
                print(f"   ✗ Échec: {data.get('message')}")
                return False
        else:
            print(f"   ✗ Erreur HTTP {response.status_code}")
            try:
                error_data = response.json()
                print(f"   ✗ Message: {error_data.get('message', 'Aucun message')}")
            except:
                print(f"   ✗ Réponse: {response.text[:200]}")
            return False
            
    except Exception as e:
        print(f"   ✗ Exception: {str(e)}")
        return False

def main():
    """Fonction principale"""
    print("=" * 70)
    print("Test de l'Import depuis URL")
    print("=" * 70)
    print()
    
    # Test 1: Serveur HTTP
    http_ok = test_serveur_http()
    
    # Test 2: Serveur Flask
    flask_ok = test_serveur_flask()
    
    # Test 3: Import URL (seulement si les deux serveurs sont OK)
    if http_ok and flask_ok:
        import_ok = test_import_url()
    else:
        print("\n⚠️  Tests d'import ignorés (serveurs non disponibles)")
        import_ok = None
    
    # Résumé
    print("\n" + "=" * 70)
    print("Résumé des Tests")
    print("=" * 70)
    
    print(f"Serveur HTTP:  {'✓' if http_ok else '✗'}")
    print(f"Serveur Flask: {'✓' if flask_ok else '✗'}")
    print(f"Import URL:    {'✓' if import_ok else '✗' if import_ok is False else '⚠️  Ignoré'}")
    
    if http_ok and flask_ok and import_ok:
        print("\n✅ Tous les tests sont passés!")
        print("\n💡 L'import depuis URL fonctionne correctement!")
        print("   Vous pouvez maintenant l'utiliser dans l'interface web:")
        print(f"   {FLASK_URL}/security-manager")
        return 0
    else:
        print("\n⚠️  Certains tests ont échoué")
        print("\n💡 Pour que l'import fonctionne:")
        print("   1. Terminal 1: python import_depuis_sources.py --server")
        print("   2. Terminal 2: python main.py")
        print("   3. Relancez: python test_import_url.py")
        return 1

if __name__ == "__main__":
    exit(main())

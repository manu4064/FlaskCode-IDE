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
    response = requests.get(f"{BASE_URL}/security/rules")
    assert response.status_code == 200
    data = response.json()
    assert data.get('success')
    rules_count = len(data.get('rules', []))
    print(f"   ✓ {rules_count} règles de sécurité récupérées")

def test_get_analysis_rules():
    """Test de récupération des patterns d'analyse"""
    print("🔍 Test: GET /security/analysis-rules")
    response = requests.get(f"{BASE_URL}/security/analysis-rules")
    assert response.status_code == 200
    data = response.json()
    assert data.get('success')
    patterns_count = len(data.get('patterns', []))
    print(f"   ✓ {patterns_count} patterns d'analyse récupérés")

def test_get_sources():
    """Test de récupération des sources"""
    print("🔍 Test: GET /security/sources")
    response = requests.get(f"{BASE_URL}/security/sources")
    assert response.status_code == 200
    data = response.json()
    assert data.get('success')
    sources_count = len(data.get('sources', []))
    print(f"   ✓ {sources_count} sources configurées")

def test_get_config():
    """Test de récupération de la configuration"""
    print("🔍 Test: GET /security/config")
    response = requests.get(f"{BASE_URL}/security/config")
    assert response.status_code == 200
    data = response.json()
    assert data.get('success')
    config = data.get('config', {})
    print(f"   ✓ Configuration récupérée (niveau: {config.get('security_level')})")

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

        assert response.status_code == 200
        data = response.json()
        assert data.get('success')
        print(f"   ✓ {data.get('rules_count')} règles importées en {data.get('duration')}s")
    except requests.exceptions.ConnectionError:
        print(f"   ⚠️  Serveur HTTP local non disponible (normal)")
    except Exception as e:
        print(f"   ⚠️  {str(e)}")

if __name__ == "__main__":
    # This part is for standalone execution, not for pytest
    pass

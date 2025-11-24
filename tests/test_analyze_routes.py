#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test des routes d'analyse avec configuration de sécurité
"""

import json
import sys
import os
import io

# Fix encoding for Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flaskcode.security_analyzer import SecurityAnalyzer
from flaskcode.smart_analyzer import SmartAnalyzer

def test_analyze_with_config():
    """Test l'analyse avec la configuration de sécurité"""

    print("=" * 80)
    print("TEST D'ANALYSE AVEC CONFIGURATION")
    print("=" * 80)

    # Code de test
    test_code = """
import os
import pickle
import hashlib

# CRITICAL: SQL Injection
query = "SELECT * FROM users WHERE id = " + user_input

# HIGH: Hardcoded password
password = "admin123"

# MEDIUM: Weak cryptography
hash = hashlib.md5(data).hexdigest()

# LOW: Try except pass
try:
    risky_operation()
except:
    pass
"""

    # Créer l'analyseur avec la configuration
    config = {
        'security': {
            'enabled': True,
            'severity': ['critical', 'high', 'medium', 'low'],
        },
        'errors': {
            'enabled': True,
        }
    }
    analyzer = SmartAnalyzer(config=config)

    # Analyser le code
    result = analyzer.analyze_code(test_code, 'test_file.py')

    print(f"\n✅ Analyse réussie")

    # Afficher les statistiques
    print(f"\n📊 STATISTIQUES:")
    print(f"   🛡️ Problèmes de sécurité: {result.get('issues_found', 0)}")
    print(f"   ❌ Erreurs: {result.get('errors_found', 0)}")
    print(f"   ⚠️  Avertissements: {result.get('warnings_found', 0)}")

    # Afficher quelques problèmes par niveau
    print(f"\n📋 PROBLÈMES DÉTECTÉS:")

    issues_by_severity = {}
    for issue in result['issues']:
        severity = issue['severity']
        if severity not in issues_by_severity:
            issues_by_severity[severity] = []
        issues_by_severity[severity].append(issue)

    for severity in ['critical', 'high', 'medium', 'low']:
        if severity in issues_by_severity:
            issues = issues_by_severity[severity]
            print(f"\n   {severity.upper()} ({len(issues)}):")
            for issue in issues[:3]:  # Afficher max 3 par niveau
                print(f"      • Ligne {issue['line']}: {issue['rule_name']}")
                if issue.get('description'):
                    print(f"        {issue['description']}")

    print("\n" + "=" * 80)

    assert result is not None

def test_json_serialization():
    """Test la sérialisation JSON du résultat"""

    print("\n" + "=" * 80)
    print("TEST DE SÉRIALISATION JSON")
    print("=" * 80)

    test_code = """
import os
query = "SELECT * FROM users WHERE id = " + user_input
password = "admin123"
"""

    analyzer = SmartAnalyzer()
    result = analyzer.analyze_code(test_code, 'test.py')

    # Tenter de sérialiser en JSON
    try:
        json_str = json.dumps(result, indent=2, ensure_ascii=False)
        print(f"\n✅ Sérialisation JSON réussie")
        print(f"\nTaille JSON: {len(json_str)} caractères")

        # Afficher un extrait
        lines = json_str.split('\n')
        print(f"\nExtrait (premières 20 lignes):")
        for line in lines[:20]:
            print(f"   {line}")

        if len(lines) > 20:
            print(f"   ... ({len(lines) - 20} lignes supplémentaires)")

        assert True

    except Exception as e:
        print(f"\n❌ Erreur de sérialisation: {e}")
        assert False

def test_unified_analyze_endpoint():
    """Test the /unified/analyze endpoint"""
    print("\n" + "=" * 80)
    print("TEST DE L'ENDPOINT /unified/analyze")
    print("=" * 80)

    import requests

    test_code = """
import os
query = "SELECT * FROM users WHERE id = " + user_input
password = "admin123"
"""
    config = {
        'security': {
            'enabled': True,
            'severity': ['critical', 'high'],
        },
        'errors': {
            'enabled': True,
        }
    }

    response = requests.post(
        "http://localhost:5001/unified/analyze",
        data={
            'code': test_code,
            'filename': 'test.py',
            'config': json.dumps(config)
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data['success']
    assert 'result' in data

    print("   ✓ Endpoint a répondu avec succès")
    print(f"   🛡️ Problèmes de sécurité trouvés: {data['result']['issues_found']}")
    print(f"   ❌ Erreurs trouvées: {data['result']['errors_found']}")

if __name__ == '__main__':
    print("\n🔍 DÉMARRAGE DES TESTS\n")

    # Test 1: Analyse avec configuration
    test_analyze_with_config()

    # Test 2: Sérialisation JSON
    test_json_serialization()

    print("\n" + "=" * 80)
    print("✅ TOUS LES TESTS SONT PASSÉS!")
    print("=" * 80 + "\n")

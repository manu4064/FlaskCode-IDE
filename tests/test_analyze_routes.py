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
    config_path = 'flaskcode/security_config.json'
    analyzer = SecurityAnalyzer(config_file=config_path)
    
    # Analyser le code
    result = analyzer.analyze_code(test_code, 'test_file.py')
    
    print(f"\n✅ Analyse réussie: {result['success']}")
    
    # Afficher les statistiques
    stats = result['stats']
    print(f"\n📊 STATISTIQUES:")
    print(f"   🔴 Critical: {stats['critical']}")
    print(f"   🟠 High:     {stats['high']}")
    print(f"   🟡 Medium:   {stats['medium']}")
    print(f"   🟢 Low:      {stats['low']}")
    print(f"   📈 Total:    {stats['total']}")
    
    # Afficher la configuration
    config = result.get('config', {})
    print(f"\n⚙️ CONFIGURATION:")
    print(f"   Niveau de sécurité: {config.get('security_level')}")
    print(f"   Règles vérifiées: {config.get('rules_checked')}/{config.get('rules_total')}")
    print(f"   Blocage sauvegarde: {config.get('block_save', False)}")
    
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
    
    # Vérifier le format des données
    print(f"\n🔍 FORMAT DES DONNÉES:")
    if result['issues']:
        first_issue = result['issues'][0]
        print(f"   Champs disponibles: {list(first_issue.keys())}")
        print(f"   Exemple:")
        print(f"      - rule_name: {first_issue.get('rule_name')}")
        print(f"      - description: {first_issue.get('description')}")
        print(f"      - severity: {first_issue.get('severity')}")
        print(f"      - category: {first_issue.get('category')}")
        print(f"      - recommendation: {first_issue.get('recommendation')}")
    
    print("\n" + "=" * 80)
    
    return result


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
    
    analyzer = SecurityAnalyzer(config_file='flaskcode/security_config.json')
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
        
        return True
        
    except Exception as e:
        print(f"\n❌ Erreur de sérialisation: {e}")
        return False


def test_all_severity_levels_in_response():
    """Test que tous les niveaux de sévérité sont présents dans la réponse"""
    
    print("\n" + "=" * 80)
    print("TEST DE TOUS LES NIVEAUX DANS LA RÉPONSE")
    print("=" * 80)
    
    test_code = """
import os
import pickle
import hashlib
import random

# CRITICAL
query = "SELECT * FROM users WHERE id = " + user_input
os.system("ls " + user_input)

# HIGH
password = "admin123"
hash = hashlib.md5(data).hexdigest()

# MEDIUM
token = random.randint(1000, 9999)

# LOW
try:
    risky()
except:
    pass

assert value is not None
"""
    
    analyzer = SecurityAnalyzer(config_file='flaskcode/security_config.json')
    result = analyzer.analyze_code(test_code, 'test.py')
    
    stats = result['stats']
    
    print(f"\n📊 Vérification des niveaux:")
    
    all_present = True
    for severity in ['critical', 'high', 'medium', 'low']:
        count = stats.get(severity, 0)
        status = "✅" if count > 0 else "❌"
        print(f"   {status} {severity.upper()}: {count} problèmes")
        if count == 0:
            all_present = False
    
    print(f"\n{'✅' if all_present else '❌'} Tous les niveaux: {'Présents' if all_present else 'Manquants'}")
    
    # Vérifier que les issues ont bien tous les champs nécessaires
    print(f"\n🔍 Vérification des champs des issues:")
    required_fields = ['line', 'code', 'rule_name', 'severity', 'description', 'recommendation', 'category']
    
    if result['issues']:
        issue = result['issues'][0]
        for field in required_fields:
            has_field = field in issue
            status = "✅" if has_field else "❌"
            value = issue.get(field, 'N/A')
            if isinstance(value, str) and len(value) > 50:
                value = value[:50] + "..."
            print(f"   {status} {field}: {value}")
    
    print("\n" + "=" * 80)
    
    return all_present


if __name__ == '__main__':
    print("\n🔍 DÉMARRAGE DES TESTS\n")
    
    # Test 1: Analyse avec configuration
    result1 = test_analyze_with_config()
    
    # Test 2: Sérialisation JSON
    result2 = test_json_serialization()
    
    # Test 3: Tous les niveaux présents
    result3 = test_all_severity_levels_in_response()
    
    print("\n" + "=" * 80)
    if result2 and result3:
        print("✅ TOUS LES TESTS SONT PASSÉS!")
    else:
        print("❌ CERTAINS TESTS ONT ÉCHOUÉ")
    print("=" * 80 + "\n")

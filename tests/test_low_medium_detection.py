#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test de détection des niveaux LOW et MEDIUM
"""

import json
import sys
import os
import io

# Fix encoding for Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flaskcode.security_analyzer import SecurityAnalyzer

def test_all_levels():
    """Test avec du code qui devrait déclencher tous les niveaux"""
    
    print("=" * 80)
    print("TEST DE DÉTECTION DE TOUS LES NIVEAUX")
    print("=" * 80)
    
    test_code = """
import os
import pickle
import hashlib
import random

# CRITICAL: SQL Injection
query = "SELECT * FROM users WHERE id = " + user_input

# CRITICAL: Command Injection
os.system("ls " + user_input)

# HIGH: Hardcoded password
password = "admin123"

# HIGH: Weak Cryptography
hash = hashlib.md5(data).hexdigest()

# MEDIUM: Insecure Random
token = random.randint(1000, 9999)

# LOW: Try except pass
try:
    risky_operation()
except:
    pass

# LOW: Assert used
assert value is not None

# LOW: Try except continue
for item in items:
    try:
        process(item)
    except:
        continue
"""
    
    # Analyser avec configuration
    analyzer = SecurityAnalyzer(config_file='flaskcode/security_config.json')
    result = analyzer.analyze_code(test_code, 'test.py')
    
    print(f"\n✅ Analyse réussie: {result['success']}")
    
    # Afficher les statistiques
    stats = result['stats']
    print(f"\n📊 STATISTIQUES:")
    print(f"   🔴 Critical: {stats['critical']}")
    print(f"   🟠 High:     {stats['high']}")
    print(f"   🟡 Medium:   {stats['medium']}")
    print(f"   🟢 Low:      {stats['low']}")
    print(f"   📈 Total:    {stats['total']}")
    
    # Vérifier chaque niveau
    print(f"\n🔍 VÉRIFICATION:")
    all_ok = True
    
    if stats['critical'] > 0:
        print(f"   ✅ Critical détecté ({stats['critical']})")
    else:
        print(f"   ❌ Critical NON détecté")
        all_ok = False
    
    if stats['high'] > 0:
        print(f"   ✅ High détecté ({stats['high']})")
    else:
        print(f"   ❌ High NON détecté")
        all_ok = False
    
    if stats['medium'] > 0:
        print(f"   ✅ Medium détecté ({stats['medium']})")
    else:
        print(f"   ❌ Medium NON détecté")
        all_ok = False
    
    if stats['low'] > 0:
        print(f"   ✅ Low détecté ({stats['low']})")
    else:
        print(f"   ❌ Low NON détecté")
        all_ok = False
    
    # Afficher les problèmes par niveau
    print(f"\n📋 PROBLÈMES PAR NIVEAU:")
    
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
            for issue in issues[:5]:
                print(f"      • Ligne {issue['line']}: {issue['rule_id']} - {issue['rule_name']}")
        else:
            print(f"\n   {severity.upper()} (0):")
            print(f"      ⚠️  Aucun problème détecté")
    
    # Vérifier la configuration
    print(f"\n⚙️ CONFIGURATION:")
    config = result['config']
    print(f"   Niveau de sécurité: {config.get('security_level')}")
    print(f"   Règles vérifiées: {config.get('rules_checked')}/{config.get('rules_total')}")
    
    # Vérifier les filtres de sévérité
    print(f"\n🔍 FILTRES DE SÉVÉRITÉ:")
    severity_filters = analyzer.config.get('severity_filters', {})
    for severity in ['critical', 'high', 'medium', 'low']:
        if severity in severity_filters:
            show = severity_filters[severity].get('show_in_editor', True)
            print(f"   {severity.upper()}: show_in_editor = {show}")
        else:
            print(f"   {severity.upper()}: Pas de filtre (affiché par défaut)")
    
    print("\n" + "=" * 80)
    
    if all_ok:
        print("✅ TOUS LES NIVEAUX SONT DÉTECTÉS!")
    else:
        print("❌ CERTAINS NIVEAUX NE SONT PAS DÉTECTÉS")
    
    print("=" * 80)
    
    return all_ok


def check_rules_by_severity():
    """Vérifier les règles disponibles par sévérité"""
    
    print("\n" + "=" * 80)
    print("VÉRIFICATION DES RÈGLES PAR SÉVÉRITÉ")
    print("=" * 80)
    
    with open('flaskcode/security_rules.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    rules = data.get('rules', [])
    
    by_severity = {}
    for rule in rules:
        severity = rule.get('severity', 'unknown')
        if severity not in by_severity:
            by_severity[severity] = []
        by_severity[severity].append(rule)
    
    print(f"\n📊 RÈGLES PAR SÉVÉRITÉ:")
    for severity in ['critical', 'high', 'medium', 'low']:
        count = len(by_severity.get(severity, []))
        print(f"   {severity.upper()}: {count} règles")
        
        if count > 0 and count <= 5:
            print(f"      Exemples:")
            for rule in by_severity[severity][:3]:
                print(f"         • {rule['id']}: {rule['name']}")
    
    print("\n" + "=" * 80)


if __name__ == '__main__':
    print("\n🔍 DÉMARRAGE DES TESTS\n")
    
    # Vérifier les règles disponibles
    check_rules_by_severity()
    
    # Tester la détection
    result = test_all_levels()
    
    print()

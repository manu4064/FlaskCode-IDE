#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test de tous les niveaux de sévérité (critical, high, medium, low)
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

def test_all_severity_levels():
    """Test que tous les niveaux de sévérité sont détectés"""
    
    print("=" * 80)
    print("TEST DES NIVEAUX DE SÉVÉRITÉ")
    print("=" * 80)
    
    # Code de test avec différentes vulnérabilités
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

# LOW: Assert used
assert user_input is not None

# LOW: Try except pass
try:
    risky_operation()
except:
    pass

# LOW: Try except continue
for item in items:
    try:
        process(item)
    except:
        continue

# CRITICAL: Command injection
os.system("ls " + user_input)

# HIGH: Pickle deserialization
data = pickle.loads(untrusted_data)

# MEDIUM: Insecure random
import random
token = random.randint(1000, 9999)

# LOW: Variable naming convention
MyVariable = 123
"""
    
    # Créer l'analyseur
    analyzer = SecurityAnalyzer()
    
    # Analyser le code
    result = analyzer.analyze_code(test_code, 'test_file.py')
    
    if not result['success']:
        print("❌ Erreur d'analyse")
        return False
    
    # Afficher les statistiques
    stats = result['stats']
    print(f"\n📊 STATISTIQUES:")
    print(f"   🔴 Critical: {stats['critical']}")
    print(f"   🟠 High:     {stats['high']}")
    print(f"   🟡 Medium:   {stats['medium']}")
    print(f"   🟢 Low:      {stats['low']}")
    print(f"   📈 Total:    {stats['total']}")
    
    # Vérifier que tous les niveaux sont présents
    print(f"\n✅ VÉRIFICATIONS:")
    
    success = True
    
    if stats['critical'] > 0:
        print(f"   ✓ Niveau CRITICAL détecté ({stats['critical']} problèmes)")
    else:
        print(f"   ✗ Niveau CRITICAL non détecté")
        success = False
    
    if stats['high'] > 0:
        print(f"   ✓ Niveau HIGH détecté ({stats['high']} problèmes)")
    else:
        print(f"   ✗ Niveau HIGH non détecté")
        success = False
    
    if stats['medium'] > 0:
        print(f"   ✓ Niveau MEDIUM détecté ({stats['medium']} problèmes)")
    else:
        print(f"   ✗ Niveau MEDIUM non détecté")
        success = False
    
    if stats['low'] > 0:
        print(f"   ✓ Niveau LOW détecté ({stats['low']} problèmes)")
    else:
        print(f"   ✗ Niveau LOW non détecté")
        success = False
    
    # Afficher les problèmes par sévérité
    print(f"\n📋 DÉTAILS DES PROBLÈMES:")
    
    for severity in ['critical', 'high', 'medium', 'low']:
        issues = [i for i in result['issues'] if i['severity'] == severity]
        if issues:
            print(f"\n   {severity.upper()} ({len(issues)}):")
            for issue in issues:
                print(f"      • Ligne {issue['line']}: {issue['rule_name']}")
                print(f"        {issue['description']}")
    
    # Afficher la configuration
    print(f"\n⚙️ CONFIGURATION:")
    config = result['config']
    print(f"   Niveau de sécurité: {config['security_level']}")
    print(f"   Règles vérifiées: {config['rules_checked']}/{config['rules_total']}")
    print(f"   Blocage sauvegarde: {config.get('block_save', False)}")
    
    print("\n" + "=" * 80)
    
    if success:
        print("✅ TOUS LES NIVEAUX DE SÉVÉRITÉ SONT DÉTECTÉS!")
    else:
        print("❌ CERTAINS NIVEAUX NE SONT PAS DÉTECTÉS")
    
    print("=" * 80)
    
    return success

def test_severity_filtering():
    """Test le filtrage par sévérité"""
    
    print("\n" + "=" * 80)
    print("TEST DU FILTRAGE PAR SÉVÉRITÉ")
    print("=" * 80)
    
    test_code = """
import os
query = "SELECT * FROM users WHERE id = " + user_input
password = "admin123"
"""
    
    # Test avec différentes configurations
    configs = [
        {
            'name': 'Afficher tous les niveaux',
            'config': {
                'severity_filters': {
                    'critical': {'show_in_editor': True},
                    'high': {'show_in_editor': True},
                    'medium': {'show_in_editor': True},
                    'low': {'show_in_editor': True}
                }
            }
        },
        {
            'name': 'Afficher seulement critical et high',
            'config': {
                'severity_filters': {
                    'critical': {'show_in_editor': True},
                    'high': {'show_in_editor': True},
                    'medium': {'show_in_editor': False},
                    'low': {'show_in_editor': False}
                }
            }
        },
        {
            'name': 'Afficher seulement critical',
            'config': {
                'severity_filters': {
                    'critical': {'show_in_editor': True},
                    'high': {'show_in_editor': False},
                    'medium': {'show_in_editor': False},
                    'low': {'show_in_editor': False}
                }
            }
        }
    ]
    
    for test_config in configs:
        print(f"\n📋 {test_config['name']}:")
        
        # Sauvegarder la config temporaire
        config_path = 'flaskcode/security_config_test.json'
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(test_config['config'], f, indent=2)
        
        # Analyser avec cette config
        analyzer = SecurityAnalyzer(config_file=config_path)
        result = analyzer.analyze_code(test_code, 'test.py')
        
        stats = result['stats']
        print(f"   Problèmes détectés: {stats['total']}")
        print(f"   Critical: {stats['critical']}, High: {stats['high']}, Medium: {stats['medium']}, Low: {stats['low']}")
        
        # Nettoyer
        if os.path.exists(config_path):
            os.remove(config_path)
    
    print("\n" + "=" * 80)
    print("✅ TEST DE FILTRAGE TERMINÉ")
    print("=" * 80)

if __name__ == '__main__':
    print("\n🔍 DÉMARRAGE DES TESTS\n")
    
    # Test 1: Tous les niveaux
    success1 = test_all_severity_levels()
    
    # Test 2: Filtrage
    test_severity_filtering()
    
    print("\n" + "=" * 80)
    if success1:
        print("✅ TOUS LES TESTS SONT PASSÉS!")
    else:
        print("❌ CERTAINS TESTS ONT ÉCHOUÉ")
    print("=" * 80 + "\n")

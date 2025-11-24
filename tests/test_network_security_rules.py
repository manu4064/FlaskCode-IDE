#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test des règles de sécurité réseau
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

def test_network_security():
    """Test des règles de sécurité réseau"""
    
    print("=" * 80)
    print("TEST DES RÈGLES DE SÉCURITÉ RÉSEAU")
    print("=" * 80)
    
    # Code de test avec diverses vulnérabilités réseau
    test_code = """
import requests
import urllib.request
from ftplib import FTP

# CRITICAL: HTTP URL non sécurisée
api_url = "http://api.example.com/data"

# CRITICAL: Script CDN non sécurisé
html = '<script src="http://cdn.example.com/lib.js"></script>'

# HIGH: Vérification SSL désactivée
response = requests.get("https://api.com", verify=False)

# HIGH: CDN sans SRI
html2 = '<script src="https://cdn.jsdelivr.net/npm/jquery@3.6.0/dist/jquery.min.js"></script>'

# CRITICAL: URL Injection
user_url = request.args.get('url')
data = requests.get("https://api.com/" + user_url)

# HIGH: WebSocket non sécurisé
ws_url = "ws://example.com/socket"

# MEDIUM: Timeout manquant
response2 = requests.get("https://api.com")

# HIGH: Données sensibles dans URL
login_url = "https://api.com/login?password=secret123&token=abc"

# CRITICAL: SSRF possible
target = request.form.get('target')
result = requests.get(target)

# HIGH: FTP non sécurisé
ftp = FTP('ftp.example.com')
"""
    
    # Analyser avec configuration
    analyzer = SecurityAnalyzer(config_file='flaskcode/security_config.json')
    result = analyzer.analyze_code(test_code, 'test_network.py')
    
    print(f"\n✅ Analyse réussie: {result['success']}")
    
    # Statistiques
    stats = result['stats']
    print(f"\n📊 STATISTIQUES:")
    print(f"   🔴 Critical: {stats['critical']}")
    print(f"   🟠 High:     {stats['high']}")
    print(f"   🟡 Medium:   {stats['medium']}")
    print(f"   🟢 Low:      {stats['low']}")
    print(f"   📈 Total:    {stats['total']}")
    
    # Filtrer les problèmes réseau
    network_issues = [i for i in result['issues'] if i.get('rule_id', '').startswith('NET-')]
    
    print(f"\n🌐 PROBLÈMES RÉSEAU DÉTECTÉS: {len(network_issues)}")
    
    if network_issues:
        # Grouper par sévérité
        by_severity = {}
        for issue in network_issues:
            sev = issue['severity']
            if sev not in by_severity:
                by_severity[sev] = []
            by_severity[sev].append(issue)
        
        # Afficher par sévérité
        for severity in ['critical', 'high', 'medium', 'low']:
            if severity in by_severity:
                issues = by_severity[severity]
                print(f"\n   {severity.upper()} ({len(issues)}):")
                for issue in issues[:5]:
                    print(f"      • Ligne {issue['line']}: {issue['rule_id']} - {issue['rule_name']}")
                    print(f"        {issue['description']}")
                if len(issues) > 5:
                    print(f"      ... et {len(issues) - 5} autres")
    else:
        print("   ⚠️  Aucun problème réseau détecté")
    
    print("\n" + "=" * 80)
    
    return len(network_issues) > 0


def test_specific_patterns():
    """Test de patterns spécifiques"""
    
    print("\n" + "=" * 80)
    print("TEST DE PATTERNS SPÉCIFIQUES")
    print("=" * 80)
    
    test_cases = [
        {
            'name': 'HTTP URL',
            'code': 'url = "http://example.com/api"',
            'expected': 'NET-001'
        },
        {
            'name': 'Insecure CDN',
            'code': '<script src="http://cdn.example.com/lib.js"></script>',
            'expected': 'NET-002'
        },
        {
            'name': 'SSL Verify False',
            'code': 'requests.get("https://api.com", verify=False)',
            'expected': 'NET-004'
        },
        {
            'name': 'WebSocket Insecure',
            'code': 'ws = "ws://example.com/socket"',
            'expected': 'NET-011'
        },
        {
            'name': 'URL Injection',
            'code': 'requests.get("https://api.com/" + user_input)',
            'expected': 'NET-014'
        }
    ]
    
    analyzer = SecurityAnalyzer(config_file='flaskcode/security_config.json')
    
    for test in test_cases:
        result = analyzer.analyze_code(test['code'], 'test.py')
        detected = any(i['rule_id'] == test['expected'] for i in result['issues'])
        status = "✅" if detected else "❌"
        print(f"\n{status} {test['name']}")
        print(f"   Code: {test['code'][:60]}...")
        print(f"   Attendu: {test['expected']}")
        if detected:
            issue = next(i for i in result['issues'] if i['rule_id'] == test['expected'])
            print(f"   Détecté: {issue['rule_name']}")
    
    print("\n" + "=" * 80)


if __name__ == '__main__':
    print("\n🔍 DÉMARRAGE DES TESTS\n")
    
    # Test 1: Analyse complète
    result1 = test_network_security()
    
    # Test 2: Patterns spécifiques
    test_specific_patterns()
    
    print("\n" + "=" * 80)
    if result1:
        print("✅ TESTS RÉUSSIS - Règles réseau fonctionnelles")
    else:
        print("⚠️  Aucun problème réseau détecté dans le test")
    print("=" * 80 + "\n")

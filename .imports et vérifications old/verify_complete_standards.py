#!/usr/bin/env python3
"""
Vérification des standards de sécurité complets importés
"""

import json

def main():
    print("\n" + "="*70)
    print("  VÉRIFICATION DES STANDARDS DE SÉCURITÉ COMPLETS")
    print("="*70 + "\n")
    
    # Charger les règles
    with open('flaskcode/security_rules.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    rules = data['rules']
    total = len(rules)
    
    # Compter par standard
    standards = {}
    for rule in rules:
        standard = rule.get('standard', rule.get('source', 'Unknown'))
        standards[standard] = standards.get(standard, 0) + 1
    
    # Compter par sévérité
    severities = {}
    for rule in rules:
        severity = rule.get('severity', 'unknown')
        severities[severity] = severities.get(severity, 0) + 1
    
    print(f"📊 TOTAL DE RÈGLES: {total}\n")
    
    print("📋 RÉPARTITION PAR STANDARD:")
    print("-" * 70)
    for standard in sorted(standards.keys()):
        count = standards[standard]
        percentage = (count / total) * 100
        print(f"  {standard:30s} : {count:4d} règles ({percentage:5.1f}%)")
    
    print("\n⚠️  RÉPARTITION PAR SÉVÉRITÉ:")
    print("-" * 70)
    severity_order = ['critical', 'high', 'medium', 'low']
    for severity in severity_order:
        if severity in severities:
            count = severities[severity]
            percentage = (count / total) * 100
            emoji = {'critical': '🔴', 'high': '🟠', 'medium': '🟡', 'low': '🟢'}
            print(f"  {emoji.get(severity, '⚪')} {severity.upper():10s} : {count:4d} règles ({percentage:5.1f}%)")
    
    print("\n" + "="*70)
    print("  STANDARDS COMPLETS IMPORTÉS")
    print("="*70)
    
    complete_standards = [
        'OWASP-Complete',
        'SANS-Complete', 
        'CERT-Complete',
        'PCI-DSS-Complete'
    ]
    
    for std in complete_standards:
        if std in standards:
            print(f"  ✅ {std:20s} : {standards[std]} règles")
        else:
            print(f"  ❌ {std:20s} : Non importé")
    
    print("\n" + "="*70)
    print(f"  ✅ SYSTÈME PRÊT AVEC {total} RÈGLES DE SÉCURITÉ")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()

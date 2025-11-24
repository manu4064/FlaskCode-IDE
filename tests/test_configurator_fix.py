#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test du Fix du Configurateur
"""

import requests
import json

BASE_URL = "http://localhost:5001"

def test_rules_structure():
    """Vérifie la structure des règles"""
    print("=" * 70)
    print("🧪 TEST DE LA STRUCTURE DES RÈGLES")
    print("=" * 70)
    
    try:
        response = requests.get(f"{BASE_URL}/api/security/rules", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            rules = data.get('rules', [])
            
            print(f"\n✅ {len(rules)} règles récupérées")
            
            # Vérifier la structure
            valid_rules = 0
            invalid_rules = 0
            missing_fields = {
                'id': 0,
                'name': 0,
                'description': 0,
                'severity': 0
            }
            
            for rule in rules:
                is_valid = True
                
                if not rule.get('id'):
                    missing_fields['id'] += 1
                    is_valid = False
                
                if not rule.get('name'):
                    missing_fields['name'] += 1
                    is_valid = False
                
                if not rule.get('description'):
                    missing_fields['description'] += 1
                
                if not rule.get('severity'):
                    missing_fields['severity'] += 1
                    is_valid = False
                
                if is_valid:
                    valid_rules += 1
                else:
                    invalid_rules += 1
            
            print(f"\n📊 Statistiques:")
            print(f"  ✅ Règles valides: {valid_rules}")
            print(f"  ⚠️  Règles invalides: {invalid_rules}")
            
            print(f"\n📋 Champs manquants:")
            for field, count in missing_fields.items():
                if count > 0:
                    print(f"  • {field}: {count} règles")
            
            # Afficher quelques exemples de règles valides
            print(f"\n📌 Exemples de règles valides:")
            valid_examples = [r for r in rules if r.get('id') and r.get('name')][:5]
            for rule in valid_examples:
                print(f"  • {rule.get('id')}: {rule.get('name')} [{rule.get('severity', 'N/A')}]")
            
            # Afficher quelques exemples de règles problématiques
            invalid_examples = [r for r in rules if not r.get('id') or not r.get('name')][:3]
            if invalid_examples:
                print(f"\n⚠️  Exemples de règles problématiques:")
                for i, rule in enumerate(invalid_examples, 1):
                    print(f"  {i}. {rule}")
            
            if invalid_rules == 0:
                print("\n✅ TOUTES LES RÈGLES SONT VALIDES!")
            else:
                print(f"\n⚠️  {invalid_rules} règles nécessitent une correction")
            
        else:
            print(f"❌ Erreur HTTP: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print("\n" + "=" * 70)

if __name__ == '__main__':
    test_rules_structure()

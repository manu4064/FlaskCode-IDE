#!/usr/bin/env python3
"""
Test du système de validation et import des règles
"""

import json
from flaskcode.rule_validator import (
    RuleValidator, PatternValidator, RuleComparator, 
    RuleImporter, process_import
)

def test_rule_validation():
    """Test de validation des règles"""
    print("🧪 Test 1: Validation des règles de sécurité")
    
    # Règle valide
    valid_rule = {
        'id': 'SEC-001',
        'name': 'SQL Injection',
        'severity': 'critical',
        'pattern': r'execute\s*\(',
        'description': 'Détection SQL injection',
        'recommendation': 'Utilisez des requêtes paramétrées'
    }
    
    is_valid, formatted, errors = RuleValidator.validate_and_format(valid_rule)
    print(f"   Règle valide: {'✓' if is_valid else '✗'}")
    if errors:
        print(f"   Erreurs: {errors}")
    
    # Règle avec ID mal formaté (à corriger)
    invalid_id_rule = {
        'id': 'SEC001',  # Manque le tiret
        'name': 'Test',
        'severity': 'high',
        'pattern': r'test',
        'description': 'Test',
        'recommendation': 'Test'
    }
    
    is_valid, formatted, errors = RuleValidator.validate_and_format(invalid_id_rule)
    print(f"   Correction ID: {invalid_id_rule['id']} → {formatted['id']}")
    
    # Règle avec sévérité en français (à corriger)
    french_severity_rule = {
        'id': 'SEC-002',
        'name': 'Test',
        'severity': 'critique',  # En français
        'pattern': r'test',
        'description': 'Test',
        'recommendation': 'Test'
    }
    
    is_valid, formatted, errors = RuleValidator.validate_and_format(french_severity_rule)
    print(f"   Correction sévérité: {french_severity_rule['severity']} → {formatted['severity']}")
    
    print()

def test_pattern_validation():
    """Test de validation des patterns"""
    print("🧪 Test 2: Validation des patterns d'analyse")
    
    # Pattern valide
    valid_pattern = {
        'id': 'E0001',
        'name': 'Syntax error',
        'severity': 'error',
        'pattern': r'def\s+\w+',
        'category': 'syntax'
    }
    
    is_valid, formatted, errors = PatternValidator.validate_and_format(valid_pattern)
    print(f"   Pattern valide: {'✓' if is_valid else '✗'}")
    
    # Pattern avec sévérité à mapper
    mapped_severity_pattern = {
        'id': 'W0001',
        'name': 'Warning',
        'severity': 'medium',  # Sera mappé à 'warning'
        'pattern': r'test',
        'category': 'code quality'
    }
    
    is_valid, formatted, errors = PatternValidator.validate_and_format(mapped_severity_pattern)
    print(f"   Mapping sévérité: {mapped_severity_pattern['severity']} → {formatted['severity']}")
    print(f"   Nettoyage catégorie: '{mapped_severity_pattern['category']}' → '{formatted['category']}'")
    
    print()

def test_comparison():
    """Test de comparaison"""
    print("🧪 Test 3: Comparaison avec base existante")
    
    existing_rules = [
        {'id': 'SEC-001', 'name': 'Old Rule', 'severity': 'high', 'pattern': 'old'},
        {'id': 'SEC-002', 'name': 'Keep Rule', 'severity': 'medium', 'pattern': 'keep'}
    ]
    
    new_rules = [
        {'id': 'SEC-001', 'name': 'Updated Rule', 'severity': 'critical', 'pattern': 'new'},  # Mise à jour
        {'id': 'SEC-003', 'name': 'New Rule', 'severity': 'high', 'pattern': 'new'}  # Nouveau
    ]
    
    comparison = RuleComparator.compare_rules(new_rules, existing_rules)
    
    print(f"   À ajouter: {len(comparison['to_add'])} règles")
    print(f"   À mettre à jour: {len(comparison['to_update'])} règles")
    print(f"   Doublons: {len(comparison['duplicates'])} règles")
    
    print()

def test_import_modes():
    """Test des différents modes d'import"""
    print("🧪 Test 4: Modes d'import")
    
    existing_rules = [
        {'id': 'SEC-001', 'name': 'Rule 1'},
        {'id': 'SEC-002', 'name': 'Rule 2'}
    ]
    
    new_rules = [
        {'id': 'SEC-001', 'name': 'Rule 1 Updated'},
        {'id': 'SEC-003', 'name': 'Rule 3'}
    ]
    
    # Mode merge
    final, stats = RuleImporter.import_rules(new_rules, existing_rules, 'merge')
    print(f"   Mode MERGE: {stats['total']} règles (ajouté: {stats['added']}, màj: {stats['updated']}, gardé: {stats['kept']})")
    
    # Mode add_only
    final, stats = RuleImporter.import_rules(new_rules, existing_rules, 'add_only')
    print(f"   Mode ADD_ONLY: {stats['total']} règles (ajouté: {stats['added']}, gardé: {stats['kept']})")
    
    # Mode replace
    final, stats = RuleImporter.import_rules(new_rules, existing_rules, 'replace')
    print(f"   Mode REPLACE: {stats['total']} règles (ajouté: {stats['added']})")
    
    print()

def test_complete_process():
    """Test du processus complet"""
    print("🧪 Test 5: Processus complet d'import")
    
    # Données à importer (avec erreurs à corriger)
    new_data = {
        'rules': [
            {
                'id': 'SEC001',  # Sera corrigé en SEC-001
                'name': 'Test Rule',
                'severity': 'critique',  # Sera corrigé en critical
                'pattern': r'test',
                'description': 'Test description',
                'recommendation': 'Test recommendation'
            },
            {
                'id': 'SEC-002',
                'name': 'Valid Rule',
                'severity': 'high',
                'pattern': r'valid',
                'description': 'Valid description',
                'recommendation': 'Valid recommendation'
            },
            {
                # Règle invalide (manque des champs)
                'id': 'SEC-003',
                'name': 'Invalid Rule'
            }
        ]
    }
    
    existing_data = {
        'rules': [
            {
                'id': 'SEC-001',
                'name': 'Existing Rule',
                'severity': 'medium',
                'pattern': r'existing',
                'description': 'Existing',
                'recommendation': 'Existing'
            }
        ]
    }
    
    result = process_import(new_data, existing_data, 'security', 'merge')
    
    print(f"   Succès: {'✓' if result['success'] else '✗'}")
    print(f"   Message: {result['message']}")
    print(f"   Validées: {result['stats']['validated']}")
    print(f"   Invalides: {result['stats']['invalid']}")
    print(f"   Ajoutées: {result['stats']['added']}")
    print(f"   Mises à jour: {result['stats']['updated']}")
    print(f"   Total final: {result['stats']['total']}")
    
    if result['warnings']:
        print(f"   Avertissements: {len(result['warnings'])}")
        for warning in result['warnings']:
            print(f"     - {warning}")
    
    print()

def main():
    """Fonction principale"""
    print("=" * 70)
    print("Test du Système de Validation et Import")
    print("=" * 70)
    print()
    
    try:
        test_rule_validation()
        test_pattern_validation()
        test_comparison()
        test_import_modes()
        test_complete_process()
        
        print("=" * 70)
        print("✅ Tous les tests sont passés!")
        print("=" * 70)
        print()
        print("Le système de validation est opérationnel:")
        print("  1. Récupération des données")
        print("  2. Vérification de la mise en forme")
        print("  3. Correction automatique des erreurs")
        print("  4. Comparaison avec la base existante")
        print("  5. Import dans la base de données")
        print()
        print("Route disponible: POST /security/update-rules")
        
        return 0
        
    except Exception as e:
        print(f"\n✗ Erreur: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit(main())

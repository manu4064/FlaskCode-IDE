"""
Validateur et formateur de règles de sécurité et d'analyse
Suit le processus: Récupération → Vérification → Correction → Comparaison → Import
"""

import re
from typing import Dict, List, Tuple, Any

class RuleValidator:
    """Validateur de règles de sécurité"""
    
    REQUIRED_FIELDS = ['id', 'name', 'severity', 'pattern', 'description', 'recommendation']
    VALID_SEVERITIES = ['critical', 'high', 'medium', 'low']
    
    @staticmethod
    def validate_and_format(rule: Dict[str, Any]) -> Tuple[bool, Dict[str, Any], List[str]]:
        """
        Valide et formate une règle
        Retourne: (is_valid, formatted_rule, errors)
        """
        errors = []
        formatted = rule.copy()
        
        # 1. Vérifier les champs requis
        for field in RuleValidator.REQUIRED_FIELDS:
            if field not in rule or not rule[field]:
                errors.append(f"Champ requis manquant: {field}")
        
        if errors:
            return False, formatted, errors
        
        # 2. Valider et corriger l'ID
        rule_id = str(rule['id']).strip().upper()
        if not re.match(r'^[A-Z]+-\d+$', rule_id):
            # Essayer de corriger
            if re.match(r'^[A-Z]+\d+$', rule_id):
                # Ajouter le tiret manquant
                match = re.match(r'^([A-Z]+)(\d+)$', rule_id)
                if match:
                    rule_id = f"{match.group(1)}-{match.group(2)}"
            else:
                errors.append(f"Format d'ID invalide: {rule_id} (attendu: XXX-NNN)")
        formatted['id'] = rule_id
        
        # 3. Valider et corriger la sévérité
        severity = str(rule['severity']).strip().lower()
        if severity not in RuleValidator.VALID_SEVERITIES:
            # Essayer de mapper
            severity_map = {
                'critique': 'critical',
                'haute': 'high',
                'élevée': 'high',
                'moyenne': 'medium',
                'basse': 'low',
                'faible': 'low',
                'error': 'high',
                'warning': 'medium',
                'info': 'low'
            }
            severity = severity_map.get(severity, 'medium')
        formatted['severity'] = severity
        
        # 4. Valider le pattern regex
        try:
            re.compile(rule['pattern'])
        except re.error as e:
            errors.append(f"Pattern regex invalide: {str(e)}")
        
        # 5. Nettoyer les chaînes
        formatted['name'] = str(rule['name']).strip()
        formatted['description'] = str(rule['description']).strip()
        formatted['recommendation'] = str(rule['recommendation']).strip()
        
        # 6. Ajouter les champs optionnels avec valeurs par défaut
        formatted['cwe'] = rule.get('cwe', '').strip()
        formatted['owasp'] = rule.get('owasp', '').strip()
        formatted['source'] = rule.get('source', 'imported').strip()
        
        return len(errors) == 0, formatted, errors


class PatternValidator:
    """Validateur de patterns d'analyse"""
    
    REQUIRED_FIELDS = ['id', 'name', 'severity', 'pattern', 'category']
    VALID_SEVERITIES = ['error', 'warning', 'info']
    
    @staticmethod
    def validate_and_format(pattern: Dict[str, Any]) -> Tuple[bool, Dict[str, Any], List[str]]:
        """
        Valide et formate un pattern
        Retourne: (is_valid, formatted_pattern, errors)
        """
        errors = []
        formatted = pattern.copy()
        
        # 1. Vérifier les champs requis
        for field in PatternValidator.REQUIRED_FIELDS:
            if field not in pattern or not pattern[field]:
                errors.append(f"Champ requis manquant: {field}")
        
        if errors:
            return False, formatted, errors
        
        # 2. Valider et corriger l'ID
        pattern_id = str(pattern['id']).strip().upper()
        if not re.match(r'^[A-Z]+-?\d+$', pattern_id):
            errors.append(f"Format d'ID invalide: {pattern_id}")
        formatted['id'] = pattern_id
        
        # 3. Valider et corriger la sévérité
        severity = str(pattern['severity']).strip().lower()
        if severity not in PatternValidator.VALID_SEVERITIES:
            # Essayer de mapper
            severity_map = {
                'erreur': 'error',
                'critique': 'error',
                'critical': 'error',
                'high': 'error',
                'avertissement': 'warning',
                'medium': 'warning',
                'information': 'info',
                'low': 'info'
            }
            severity = severity_map.get(severity, 'warning')
        formatted['severity'] = severity
        
        # 4. Valider le pattern regex
        try:
            re.compile(pattern['pattern'])
        except re.error as e:
            errors.append(f"Pattern regex invalide: {str(e)}")
        
        # 5. Nettoyer les chaînes
        formatted['name'] = str(pattern['name']).strip()
        formatted['category'] = str(pattern['category']).strip().lower().replace(' ', '_')
        
        # 6. Ajouter les champs optionnels
        formatted['source'] = pattern.get('source', 'imported').strip()
        
        return len(errors) == 0, formatted, errors


class RuleComparator:
    """Compare les règles avec la base de données existante"""
    
    @staticmethod
    def compare_rules(new_rules: List[Dict], existing_rules: List[Dict]) -> Dict[str, Any]:
        """
        Compare les nouvelles règles avec les existantes
        Retourne: statistiques de comparaison
        """
        existing_ids = {r['id']: r for r in existing_rules}
        
        to_add = []
        to_update = []
        duplicates = []
        
        for rule in new_rules:
            rule_id = rule['id']
            if rule_id in existing_ids:
                # Vérifier si la règle a changé
                if RuleComparator._rules_differ(rule, existing_ids[rule_id]):
                    to_update.append(rule)
                else:
                    duplicates.append(rule_id)
            else:
                to_add.append(rule)
        
        return {
            'to_add': to_add,
            'to_update': to_update,
            'duplicates': duplicates,
            'total_new': len(new_rules),
            'total_existing': len(existing_rules)
        }
    
    @staticmethod
    def _rules_differ(rule1: Dict, rule2: Dict) -> bool:
        """Vérifie si deux règles sont différentes"""
        # Comparer les champs importants
        important_fields = ['name', 'severity', 'pattern', 'description', 'recommendation']
        for field in important_fields:
            if rule1.get(field) != rule2.get(field):
                return True
        return False


class RuleImporter:
    """Importe les règles dans la base de données"""
    
    @staticmethod
    def import_rules(rules: List[Dict], existing_rules: List[Dict], 
                    mode: str = 'merge') -> Tuple[List[Dict], Dict[str, int]]:
        """
        Importe les règles selon le mode spécifié
        Modes: 'merge' (fusionner), 'replace' (remplacer), 'add_only' (ajouter uniquement)
        Retourne: (règles finales, statistiques)
        """
        stats = {
            'added': 0,
            'updated': 0,
            'kept': 0,
            'total': 0
        }
        
        if mode == 'replace':
            # Remplacer complètement
            stats['added'] = len(rules)
            stats['total'] = len(rules)
            return rules, stats
        
        # Créer un dictionnaire des règles existantes
        existing_dict = {r['id']: r for r in existing_rules}
        
        if mode == 'add_only':
            # Ajouter uniquement les nouvelles
            final_rules = existing_rules.copy()
            for rule in rules:
                if rule['id'] not in existing_dict:
                    final_rules.append(rule)
                    stats['added'] += 1
                else:
                    stats['kept'] += 1
        else:  # mode == 'merge'
            # Fusionner (ajouter nouvelles + mettre à jour existantes)
            final_rules = []
            processed_ids = set()
            
            # Traiter les nouvelles règles
            for rule in rules:
                rule_id = rule['id']
                if rule_id in existing_dict:
                    # Mettre à jour
                    final_rules.append(rule)
                    stats['updated'] += 1
                else:
                    # Ajouter
                    final_rules.append(rule)
                    stats['added'] += 1
                processed_ids.add(rule_id)
            
            # Garder les règles existantes non traitées
            for rule in existing_rules:
                if rule['id'] not in processed_ids:
                    final_rules.append(rule)
                    stats['kept'] += 1
        
        stats['total'] = len(final_rules)
        return final_rules, stats


def process_import(data: Dict[str, Any], existing_data: Dict[str, Any], 
                  rule_type: str = 'security', mode: str = 'merge') -> Dict[str, Any]:
    """
    Processus complet d'import:
    1. Récupération
    2. Vérification
    3. Correction
    4. Comparaison
    5. Import
    
    Args:
        data: Données à importer (dict avec 'rules' ou 'patterns')
        existing_data: Données existantes
        rule_type: 'security' ou 'analysis'
        mode: 'merge', 'replace', ou 'add_only'
    
    Returns:
        Dict avec résultats et statistiques
    """
    result = {
        'success': False,
        'message': '',
        'stats': {},
        'errors': [],
        'warnings': []
    }
    
    # 1. RÉCUPÉRATION
    if rule_type == 'security':
        new_items = data.get('rules', [])
        existing_items = existing_data.get('rules', [])
        validator = RuleValidator
        item_name = 'règles'
    else:
        new_items = data.get('patterns', [])
        existing_items = existing_data.get('patterns', [])
        validator = PatternValidator
        item_name = 'patterns'
    
    if not new_items:
        result['message'] = f'Aucun {item_name} à importer'
        return result
    
    # 2. VÉRIFICATION et 3. CORRECTION
    validated_items = []
    validation_errors = []
    
    for i, item in enumerate(new_items):
        is_valid, formatted_item, errors = validator.validate_and_format(item)
        if is_valid:
            validated_items.append(formatted_item)
        else:
            validation_errors.append({
                'index': i,
                'id': item.get('id', 'unknown'),
                'errors': errors
            })
            result['warnings'].append(f"{item_name.capitalize()} {i+1} ignoré: {', '.join(errors)}")
    
    if not validated_items:
        result['message'] = f'Aucun {item_name} valide à importer'
        result['errors'] = validation_errors
        return result
    
    # 4. COMPARAISON
    comparison = RuleComparator.compare_rules(validated_items, existing_items)
    
    # 5. IMPORT
    final_items, import_stats = RuleImporter.import_rules(
        validated_items, existing_items, mode
    )
    
    # Résultat
    result['success'] = True
    result['message'] = f'{import_stats["added"]} {item_name} ajouté(s), {import_stats["updated"]} mis à jour'
    result['stats'] = {
        **import_stats,
        'validated': len(validated_items),
        'invalid': len(validation_errors),
        'comparison': comparison
    }
    result['data'] = {
        'rules' if rule_type == 'security' else 'patterns': final_items
    }
    
    return result

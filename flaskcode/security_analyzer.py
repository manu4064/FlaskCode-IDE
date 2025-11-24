"""
Analyseur de sécurité pour le code Python
Détecte les vulnérabilités et problèmes de sécurité
"""
import re
import os
import json

class SecurityAnalyzer:
    """Analyse le code Python pour détecter les problèmes de sécurité"""
    
    def __init__(self, rules_file=None, config_file=None):
        self.issues = []
        self.rules = self._load_rules(rules_file)
        self.config = self._load_config(config_file)
        self.filtered_rules = self._filter_rules()
    
    def _load_rules(self, rules_file=None):
        """Charge les règles de sécurité depuis le fichier JSON"""
        if rules_file is None:
            # Chemin par défaut
            rules_file = os.path.join(os.path.dirname(__file__), 'security_rules.json')
        
        try:
            with open(rules_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('rules', [])
        except Exception as e:
            print(f"Erreur chargement règles: {e}")
            return []
    
    def _load_config(self, config_file=None):
        """Charge la configuration de sécurité"""
        if config_file is None:
            config_file = os.path.join(os.path.dirname(__file__), 'security_config.json')
        
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Erreur chargement config: {e}")
            # Configuration par défaut
            return {
                'security_level': 'medium',
                'enabled_categories': [],
                'severity_filters': {
                    'critical': {'show_in_editor': True},
                    'high': {'show_in_editor': True},
                    'medium': {'show_in_editor': True},
                    'low': {'show_in_editor': False}
                },
                'standards': {}
            }
    
    def _filter_rules(self):
        """Filtre les règles selon la configuration"""
        filtered = []
        
        for rule in self.rules:
            # Filtrer par catégorie
            enabled_categories = self.config.get('enabled_categories', [])
            if enabled_categories and rule.get('category') not in enabled_categories:
                continue
            
            # Filtrer par standard
            standards = self.config.get('standards', {})
            rule_source = rule.get('source', '')
            if standards:
                # Vérifier si le standard de la règle est activé
                standard_enabled = False
                for standard, enabled in standards.items():
                    if enabled and standard in rule_source:
                        standard_enabled = True
                        break
                if not standard_enabled and rule_source:
                    continue
            
            # Filtrer par sévérité
            severity = rule.get('severity', 'medium')
            severity_filters = self.config.get('severity_filters', {})
            if severity in severity_filters:
                if not severity_filters[severity].get('show_in_editor', True):
                    continue
            
            filtered.append(rule)
        
        return filtered
        
    def analyze_code(self, code, filename='<string>'):
        """Analyse le code et retourne les problèmes de sécurité"""
        self.issues = []
        
        if not code or not code.strip():
            return {
                'success': True,
                'issues': [],
                'stats': {'critical': 0, 'high': 0, 'medium': 0, 'low': 0, 'total': 0},
                'config': {
                    'security_level': self.config.get('security_level'),
                    'block_on_critical': self.config.get('block_on_critical', False)
                }
            }
        
        lines = code.split('\n')
        
        # Utiliser les règles filtrées selon la configuration
        rules_to_check = self.filtered_rules if self.filtered_rules else self.rules
        
        # Vérifier chaque règle
        for rule in rules_to_check:
            pattern = rule.get('pattern', '')
            if not pattern:
                continue
                
            try:
                regex = re.compile(pattern, re.MULTILINE | re.IGNORECASE)
                
                for line_num, line in enumerate(lines, 1):
                    if regex.search(line):
                        issue = {
                            'line': line_num,
                            'code': line.strip(),
                            'rule_id': rule.get('id'),
                            'rule_name': rule.get('name'),
                            'severity': rule.get('severity', 'medium'),
                            'description': rule.get('description'),
                            'recommendation': rule.get('recommendation'),
                            'category': rule.get('category'),
                            'source': rule.get('source', 'Custom'),
                            'quality': rule.get('quality', 'security'),
                            'standard': rule.get('standard', 'Custom')
                        }
                        
                        # Vérifier si cette sévérité doit être affichée
                        severity_filters = self.config.get('severity_filters', {})
                        if issue['severity'] in severity_filters:
                            if severity_filters[issue['severity']].get('show_in_editor', True):
                                self.issues.append(issue)
                        else:
                            self.issues.append(issue)
                            
            except re.error:
                continue
        
        # Calculer les statistiques
        stats = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0, 'total': 0}
        for issue in self.issues:
            severity = issue.get('severity', 'medium')
            stats[severity] = stats.get(severity, 0) + 1
            stats['total'] += 1
        
        # Déterminer si on doit bloquer la sauvegarde
        should_block = False
        if self.config.get('block_on_critical') and stats['critical'] > 0:
            should_block = True
        if self.config.get('block_on_high') and stats['high'] > 0:
            should_block = True
        
        return {
            'success': True,
            'issues': self.issues,
            'stats': stats,
            'config': {
                'security_level': self.config.get('security_level'),
                'block_save': should_block,
                'block_reason': 'Vulnérabilités critiques détectées' if should_block else None,
                'rules_checked': len(rules_to_check),
                'rules_total': len(self.rules)
            }
        }

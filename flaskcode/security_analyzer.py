"""
Analyseur de sécurité pour le code Python
Détecte les vulnérabilités et problèmes de sécurité
"""
import re
import os
import json

class SecurityAnalyzer:
    """Analyse le code Python pour détecter les problèmes de sécurité"""

    def __init__(self, rules_file=None, config: dict = None):
        self.issues = []
        self.rules = self._load_rules(rules_file)
        self.config = config or self._get_default_config()
        self.filtered_rules = self._filter_rules()

    def _get_default_config(self):
        """Retourne la configuration par défaut"""
        return {
            'enabled': True,
            'severity': ['critical', 'high', 'medium'],
            'categories': [],
            'standards': [],
        }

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

    def _filter_rules(self):
        """Filtre les règles selon la configuration"""

        # Si l'analyse de sécurité est désactivée, ne rien retourner
        if not self.config.get('enabled', True):
            return []

        filtered = []

        # Récupérer les filtres depuis la configuration
        enabled_severities = self.config.get('severity', ['critical', 'high', 'medium'])
        enabled_categories = self.config.get('categories', [])
        enabled_standards = self.config.get('standards', [])

        for rule in self.rules:
            # Filtrer par sévérité
            if rule.get('severity') not in enabled_severities:
                continue

            # Filtrer par catégorie (si des catégories sont spécifiées)
            if enabled_categories and rule.get('category') not in enabled_categories:
                continue

            # Filtrer par standard (si des standards sont spécifiés)
            if enabled_standards:
                rule_source = rule.get('source', '').lower()
                standard_match = any(std.lower() in rule_source for std in enabled_standards)
                if not standard_match:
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

"""
Analyseur de projet complet - Erreurs et Sécurité
Analyse tous les fichiers Python d'un projet
"""

import os
from typing import Dict, List, Any
from .error_analyzer import ErrorAnalyzer
from .security_analyzer import SecurityAnalyzer


class ProjectAnalyzer:
    """Analyseur de projet complet"""
    
    def __init__(self, project_path: str, config_file: str = None):
        self.project_path = project_path
        self.error_analyzer = ErrorAnalyzer()
        
        # Utiliser la configuration de sécurité si fournie
        if config_file is None:
            config_file = os.path.join(os.path.dirname(__file__), 'security_config.json')
        self.security_analyzer = SecurityAnalyzer(config_file=config_file)
        
        self.results = {
            'errors': [],
            'warnings': [],
            'security_issues': []
        }
    
    def analyze_project(self) -> Dict[str, Any]:
        """
        Analyse tous les fichiers Python du projet
        
        Returns:
            Dict avec tous les résultats
        """
        python_files = self._find_python_files()
        
        total_errors = []
        total_warnings = []
        total_security = []
        
        file_results = []
        
        for file_path in python_files:
            relative_path = os.path.relpath(file_path, self.project_path)
            
            # Analyser les erreurs
            error_result = self._analyze_file_errors(file_path, relative_path)
            
            # Analyser la sécurité
            security_result = self._analyze_file_security(file_path, relative_path)
            
            # Ajouter aux totaux
            total_errors.extend(error_result['errors'])
            total_warnings.extend(error_result['warnings'])
            total_security.extend(security_result['issues'])
            
            # Résultat par fichier
            file_results.append({
                'file': relative_path,
                'error_count': len(error_result['errors']),
                'warning_count': len(error_result['warnings']),
                'security_count': len(security_result['issues']),
                'errors': error_result['errors'],
                'warnings': error_result['warnings'],
                'security_issues': security_result['issues']
            })
        
        # Calculer les statistiques de sécurité par niveau
        security_stats = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0, 'total': 0}
        for issue in total_security:
            severity = issue.get('severity', 'low')
            security_stats[severity] = security_stats.get(severity, 0) + 1
            security_stats['total'] += 1
        
        return {
            'success': True,
            'project_path': self.project_path,
            'files_analyzed': len(python_files),
            'total_errors': len(total_errors),
            'total_warnings': len(total_warnings),
            'total_security_issues': len(total_security),
            'errors': total_errors,
            'warnings': total_warnings,
            'security_issues': total_security,
            'files': file_results,
            'stats': security_stats,  # Statistiques par niveau
            'config': {
                'security_level': self.security_analyzer.config.get('security_level', 'medium'),
                'rules_checked': len(self.security_analyzer.filtered_rules),
                'rules_total': len(self.security_analyzer.rules),
                'severity_filters': self.security_analyzer.config.get('severity_filters', {}),
                'notify_critical': self.security_analyzer.config.get('notify_critical', True),
                'notify_high': self.security_analyzer.config.get('notify_high', True),
                'notify_medium': self.security_analyzer.config.get('notify_medium', True),
                'notify_low': self.security_analyzer.config.get('notify_low', True),
                'block_on_critical': self.security_analyzer.config.get('block_on_critical', False),
                'block_on_high': self.security_analyzer.config.get('block_on_high', False)
            },
            'summary': self._generate_summary(total_errors, total_warnings, total_security)
        }
    
    def _find_python_files(self) -> List[str]:
        """Trouve tous les fichiers Python dans le projet"""
        python_files = []
        
        for root, dirs, files in os.walk(self.project_path):
            # Ignorer les dossiers cachés et venv
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['venv', '__pycache__', 'node_modules']]
            
            for file in files:
                if file.endswith('.py'):
                    python_files.append(os.path.join(root, file))
        
        return python_files
    
    def _analyze_file_errors(self, file_path: str, relative_path: str) -> Dict[str, Any]:
        """Analyse les erreurs d'un fichier"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
            
            result = self.error_analyzer.analyze_code(code, relative_path)
            
            # Ajouter le nom du fichier à chaque erreur
            for error in result.get('errors', []):
                error['file'] = relative_path
            
            for warning in result.get('warnings', []):
                warning['file'] = relative_path
            
            return result
        except Exception as e:
            return {
                'success': False,
                'errors': [{
                    'type': 'FileError',
                    'message': f'Erreur de lecture: {str(e)}',
                    'file': relative_path,
                    'line': 1,
                    'column': 0,
                    'severity': 'error'
                }],
                'warnings': []
            }
    
    def _analyze_file_security(self, file_path: str, relative_path: str) -> Dict[str, Any]:
        """Analyse la sécurité d'un fichier"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
            
            result = self.security_analyzer.analyze_code(code, relative_path)
            
            # Ajouter le nom du fichier à chaque problème
            for issue in result.get('issues', []):
                issue['file'] = relative_path
            
            return result
        except Exception as e:
            return {
                'success': False,
                'issues': [{
                    'severity': 'error',
                    'message': f'Erreur de lecture: {str(e)}',
                    'file': relative_path,
                    'line': 1
                }]
            }
    
    def _generate_summary(self, errors: List, warnings: List, security: List) -> Dict[str, Any]:
        """Génère un résumé des analyses"""
        # Compter par type d'erreur
        error_types = {}
        for error in errors:
            error_type = error.get('type', 'Unknown')
            error_types[error_type] = error_types.get(error_type, 0) + 1
        
        # Compter par sévérité de sécurité
        security_severity = {
            'critical': 0,
            'high': 0,
            'medium': 0,
            'low': 0
        }
        for issue in security:
            severity = issue.get('severity', 'low')
            security_severity[severity] = security_severity.get(severity, 0) + 1
        
        # Calculer le score de déployabilité
        deployability_score = self._calculate_deployability_score(len(errors), len(warnings), security_severity)
        
        # Vérifier la conformité
        compliance = self._check_compliance(len(errors), security_severity)
        
        return {
            'total_issues': len(errors) + len(warnings) + len(security),
            'error_types': error_types,
            'security_severity': security_severity,
            'has_critical_issues': security_severity['critical'] > 0,
            'has_syntax_errors': any(e.get('type') in ['SyntaxError', 'IndentationError'] for e in errors),
            'deployability_score': deployability_score,
            'compliance': compliance
        }

    def _calculate_deployability_score(self, error_count: int, warning_count: int, security_severity: Dict[str, int]) -> int:
        """
        Calcule un score de déployabilité sur 100
        
        Pénalités:
        - Critique: 25 points
        - Élevé: 10 points
        - Moyen: 5 points
        - Faible: 1 point
        - Erreur Syntaxe: 20 points
        - Avertissement: 1 point
        """
        score = 100
        
        # Pénalités de sécurité
        score -= security_severity.get('critical', 0) * 25
        score -= security_severity.get('high', 0) * 10
        score -= security_severity.get('medium', 0) * 5
        score -= security_severity.get('low', 0) * 1
        
        # Pénalités de code
        score -= error_count * 20
        score -= warning_count * 1
        
        return max(0, score)

    def _check_compliance(self, error_count: int, security_severity: Dict[str, int]) -> Dict[str, bool]:
        """Vérifie la conformité aux standards"""
        return {
            'pcidss': security_severity.get('critical', 0) == 0 and security_severity.get('high', 0) == 0,
            'pep8': error_count == 0,  # Simplification: pas d'erreurs de syntaxe = base PEP8 respectée
            'security_baseline': security_severity.get('critical', 0) == 0
        }


def analyze_project_path(project_path: str) -> Dict[str, Any]:
    """
    Fonction helper pour analyser un projet
    
    Args:
        project_path: Chemin du projet
    
    Returns:
        Dict avec les résultats
    """
    if not os.path.isdir(project_path):
        return {
            'success': False,
            'message': f'Le chemin {project_path} n\'existe pas ou n\'est pas un dossier'
        }
    
    analyzer = ProjectAnalyzer(project_path)
    return analyzer.analyze_project()

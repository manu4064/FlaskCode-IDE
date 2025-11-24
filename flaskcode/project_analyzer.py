"""
Analyseur de projet complet - Erreurs et Sécurité
Analyse tous les fichiers Python d'un projet
"""

import os
from typing import Dict, List, Any
from .smart_analyzer import SmartAnalyzer


class ProjectAnalyzer:
    """Analyseur de projet complet"""

    def __init__(self, project_path: str, config: Dict = None):
        self.project_path = project_path
        self.config = config or self._get_default_config()
        self.smart_analyzer = SmartAnalyzer(config=self.config)

        self.results = {
            'errors': [],
            'warnings': [],
            'security_issues': []
        }

    def _get_default_config(self):
        """Retourne la configuration par défaut pour l'analyse de projet"""
        return {
            'security': {'enabled': True},
            'errors': {'enabled': True},
            'quality': {'enabled': False}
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

            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                result = self.smart_analyzer.analyze_code(content, file_path)

                # Ajouter le nom du fichier aux résultats
                for issue in result.get('issues', []):
                    issue['file'] = relative_path
                for error in result.get('errors', []):
                    error['file'] = relative_path
                for warning in result.get('warnings', []):
                    warning['file'] = relative_path

                # Ajouter aux totaux
                total_errors.extend(result.get('errors', []))
                total_warnings.extend(result.get('warnings', []))
                total_security.extend(result.get('issues', []))

                # Résultat par fichier
                file_results.append({
                    'file': relative_path,
                    'error_count': result.get('errors_found', 0),
                    'warning_count': result.get('warnings_found', 0),
                    'security_count': result.get('issues_found', 0),
                    'errors': result.get('errors', []),
                    'warnings': result.get('warnings', []),
                    'security_issues': result.get('issues', [])
                })
            except Exception as e:
                # Gérer les erreurs de lecture de fichier
                error_info = {
                    'type': 'FileReadError',
                    'message': str(e),
                    'line': 0,
                    'file': relative_path,
                    'severity': 'error'
                }
                total_errors.append(error_info)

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
            'stats': security_stats,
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
            'pep8': error_count == 0,
            'security_baseline': security_severity.get('critical', 0) == 0
        }


def analyze_project_path(project_path: str) -> Dict[str, Any]:
    """
    Fonction helper pour analyser un projet
    """
    if not os.path.isdir(project_path):
        return {
            'success': False,
            'message': f'Le chemin {project_path} n\'existe pas ou n\'est pas un dossier'
        }

    analyzer = ProjectAnalyzer(project_path)
    return analyzer.analyze_project()

#!/usr/bin/env python3
"""
Analyseur intelligent optimisé
- Applique uniquement les règles pertinentes selon le type de fichier
- Analyse tous les fichiers HTML, JS, CSS dans l'arborescence
- Détecte automatiquement la version Python
"""

import os
import re
import json
import sys
from pathlib import Path
from typing import List, Dict, Set

# Import des analyseurs spécialisés
from .security_analyzer import SecurityAnalyzer
from .error_analyzer import ErrorAnalyzer

class SmartAnalyzer:
    """Analyseur intelligent avec filtrage des règles par type de fichier"""

    # Mapping des extensions vers les langages
    LANGUAGE_MAP = {
        '.py': 'python',
        '.js': 'javascript',
        '.jsx': 'javascript',
        '.ts': 'javascript',
        '.tsx': 'javascript',
        '.php': 'php',
        '.html': 'html',
        '.htm': 'html',
        '.css': 'css',
        '.scss': 'css',
        '.sass': 'css',
        '.sh': 'bash',
        '.bash': 'bash',
        '.zsh': 'bash',
    }

    def __init__(self, config: Dict = None):
        """
        Initialise l'analyseur avec une configuration unifiée.

        Args:
            config: Dictionnaire de configuration pour les analyseurs.
        """
        self.config = config or {}
        self.python_version = self._detect_python_version()

        # Initialiser les analyseurs spécialisés avec la config
        self.security_analyzer = SecurityAnalyzer(config=self.config.get('security'))
        self.error_analyzer = ErrorAnalyzer(config=self.config.get('errors'))

    def _detect_python_version(self) -> tuple:
        """Détecte la version de Python utilisée"""
        return sys.version_info[:2]

    def get_language_from_file(self, filepath: str) -> str:
        """Détermine le langage à partir de l'extension du fichier"""
        ext = Path(filepath).suffix.lower()
        return self.LANGUAGE_MAP.get(ext, 'unknown')

    def analyze_code(self, code: str, filepath: str) -> Dict:
        """
        Analyse un fichier avec les analyseurs appropriés.

        Args:
            code: Contenu du fichier à analyser.
            filepath: Chemin du fichier pour déterminer le langage.

        Returns:
            Dictionnaire unifié des résultats.
        """
        language = self.get_language_from_file(filepath)

        if language == 'unknown':
            return {
                'file': filepath,
                'language': language,
                'issues': [],
                'errors': [],
                'warnings': [],
                'message': 'Type de fichier non supporté'
            }

        # Analyser avec les analyseurs spécialisés
        all_issues = []
        all_errors = []
        all_warnings = []

        # --- Analyse de Sécurité ---
        if self.config.get('security', {}).get('enabled', True) and language == 'python':
            security_result = self.security_analyzer.analyze_code(code, filepath)
            if security_result.get('success'):
                all_issues.extend(security_result.get('issues', []))

        # --- Analyse d'Erreurs ---
        if self.config.get('errors', {}).get('enabled', True) and language == 'python':
            error_result = self.error_analyzer.analyze_code(code, filepath)
            if error_result.get('success'):
                all_errors.extend(error_result.get('errors', []))
                all_warnings.extend(error_result.get('warnings', []))

        return {
            'file': filepath,
            'language': language,
            'issues_found': len(all_issues),
            'errors_found': len(all_errors),
            'warnings_found': len(all_warnings),
            'issues': all_issues,
            'errors': all_errors,
            'warnings': all_warnings
        }

    def find_files_to_analyze(self, root_dir: str,
                             extensions: Set[str] = None,
                             exclude_dirs: Set[str] = None) -> List[str]:
        """Trouve tous les fichiers à analyser dans l'arborescence"""
        if extensions is None:
            extensions = {'.py', '.js', '.html', '.css', '.php', '.sh'}

        if exclude_dirs is None:
            exclude_dirs = {
                '__pycache__', '.git', '.venv', 'venv', 'env',
                'node_modules', '.pytest_cache', '.mypy_cache',
                'dist', 'build', '.eggs', '*.egg-info'
            }

        files_to_analyze = []

        for root, dirs, files in os.walk(root_dir):
            # Exclure les répertoires
            dirs[:] = [d for d in dirs if d not in exclude_dirs]

            for file in files:
                ext = Path(file).suffix.lower()
                if ext in extensions:
                    filepath = os.path.join(root, file)
                    files_to_analyze.append(filepath)

        return files_to_analyze

    def analyze_project(self, root_dir: str = '.') -> Dict:
        """Analyse tout le projet"""
        print(f"\n🔍 Analyse du projet: {root_dir}")
        print(f"🐍 Python version: {self.python_version[0]}.{self.python_version[1]}")

        # Trouver tous les fichiers
        files = self.find_files_to_analyze(root_dir)
        print(f"📁 Fichiers trouvés: {len(files)}")

        # Grouper par langage
        files_by_language = {}
        for filepath in files:
            lang = self.get_language_from_file(filepath)
            if lang not in files_by_language:
                files_by_language[lang] = []
            files_by_language[lang].append(filepath)

        print("\n📊 Répartition par langage:")
        for lang, lang_files in sorted(files_by_language.items()):
            print(f"  {lang:12s}: {len(lang_files):3d} fichiers")

        # Analyser chaque fichier
        results = []
        total_issues = 0

        print("\n⚙️  Analyse en cours...")
        for i, filepath in enumerate(files, 1):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                result = self.analyze_code(content, filepath)
                results.append(result)
                total_issues += result.get('issues_found', 0)
            except Exception as e:
                print(f"Erreur d'analyse du fichier {filepath}: {e}")

            if i % 10 == 0:
                print(f"  Progression: {i}/{len(files)} fichiers")

        # Statistiques
        stats = self._generate_statistics(results)

        return {
            'total_files': len(files),
            'files_by_language': {k: len(v) for k, v in files_by_language.items()},
            'total_issues': total_issues,
            'statistics': stats,
            'results': results
        }

    def _generate_statistics(self, results: List[Dict]) -> Dict:
        """Génère des statistiques sur les résultats"""
        stats = {
            'by_severity': {},
            'by_category': {},
            'by_language': {},
            'top_issues': {}
        }

        for result in results:
            lang = result.get('language', 'unknown')

            if lang not in stats['by_language']:
                stats['by_language'][lang] = 0
            stats['by_language'][lang] += result.get('issues_found', 0)

            for issue in result.get('issues', []):
                severity = issue.get('severity', 'info')
                category = issue.get('category', 'general')
                rule_id = issue.get('rule_id', 'unknown')

                stats['by_severity'][severity] = stats['by_severity'].get(severity, 0) + 1
                stats['by_category'][category] = stats['by_category'].get(category, 0) + 1
                stats['top_issues'][rule_id] = stats['top_issues'].get(rule_id, 0) + 1

        # Top 10 des problèmes les plus fréquents
        stats['top_issues'] = dict(sorted(
            stats['top_issues'].items(),
            key=lambda x: x[1],
            reverse=True
        )[:10])

        return stats

    def print_summary(self, analysis_result: Dict):
        """Affiche un résumé de l'analyse"""
        print("\n" + "="*70)
        print("  RÉSUMÉ DE L'ANALYSE")
        print("="*70)

        print(f"\n📁 Fichiers analysés: {analysis_result['total_files']}")
        print(f"⚠️  Problèmes trouvés: {analysis_result['total_issues']}")

        stats = analysis_result['statistics']

        print("\n📊 Par Sévérité:")
        severity_order = ['critical', 'error', 'high', 'warning', 'medium', 'low', 'info']
        for severity in severity_order:
            count = stats['by_severity'].get(severity, 0)
            if count > 0:
                emoji = {
                    'critical': '🔴',
                    'error': '🔴',
                    'high': '🟠',
                    'warning': '🟡',
                    'medium': '🟡',
                    'low': '🟢',
                    'info': '🔵'
                }
                print(f"  {emoji.get(severity, '⚪')} {severity.upper():10s}: {count:4d}")

        print("\n📂 Par Langage:")
        for lang, count in sorted(stats['by_language'].items()):
            if count > 0:
                print(f"  {lang:12s}: {count:4d} problèmes")

        print("\n🔝 Top 10 des Problèmes:")
        for i, (rule_id, count) in enumerate(stats['top_issues'].items(), 1):
            print(f"  {i:2d}. {rule_id:20s}: {count:3d} occurrences")

        print("\n" + "="*70)

    def export_results(self, analysis_result: Dict, output_file: str = 'analysis_report.json'):
        """Exporte les résultats en JSON"""
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(analysis_result, f, indent=2, ensure_ascii=False)
        print(f"\n💾 Rapport exporté: {output_file}")


def main():
    """Fonction principale"""
    import argparse

    parser = argparse.ArgumentParser(description='Analyseur intelligent de code')
    parser.add_argument('path', nargs='?', default='.', help='Chemin à analyser')
    parser.add_argument('--export', '-e', help='Fichier d\'export JSON')
    parser.add_argument('--file', '-f', help='Analyser un seul fichier')

    args = parser.parse_args()

    # Pour le CLI, on peut utiliser une config par défaut
    analyzer = SmartAnalyzer(config={
        'security': {'enabled': True},
        'errors': {'enabled': True}
    })

    if args.file:
        # Analyser un seul fichier
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                content = f.read()
            result = analyzer.analyze_code(content, args.file)
            print(f"\n📄 Fichier: {result['file']}")
            print(f"🔤 Langage: {result['language']}")
            print(f"🛡️ Problèmes de sécurité: {result.get('issues_found', 0)}")
            print(f"❌ Erreurs: {result.get('errors_found', 0)}")
            print(f"⚠️  Avertissements: {result.get('warnings_found', 0)}")

            if result.get('issues') or result.get('errors') or result.get('warnings'):
                print("\n🔍 Détails:")
                for issue in result['issues']:
                    print(f"  Ligne {issue['line']}: [{issue['severity']}] {issue['name']}")
                for error in result['errors']:
                    print(f"  Ligne {error['line']}: [ERROR] {error['message']}")
                for warning in result['warnings']:
                    print(f"  Ligne {warning['line']}: [WARNING] {warning['message']}")
        except Exception as e:
            print(f"Erreur: {e}")
    else:
        # Analyser le projet
        result = analyzer.analyze_project(args.path)
        analyzer.print_summary(result)

        if args.export:
            analyzer.export_results(result, args.export)


if __name__ == '__main__':
    main()

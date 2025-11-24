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
    
    def __init__(self, rules_file='flaskcode/analysis_rules.json', 
                 security_rules_file='flaskcode/security_rules.json'):
        """Initialise l'analyseur avec les fichiers de règles"""
        self.analysis_rules = self._load_rules(rules_file, 'patterns')
        self.security_rules = self._load_rules(security_rules_file, 'rules')
        self.python_version = self._detect_python_version()
        
    def _load_rules(self, filename: str, key: str) -> List[Dict]:
        """Charge les règles depuis un fichier JSON"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get(key, [])
        except FileNotFoundError:
            print(f"⚠️  Fichier {filename} non trouvé")
            return []
        except json.JSONDecodeError as e:
            print(f"❌ Erreur de parsing JSON dans {filename}: {e}")
            return []
    
    def _detect_python_version(self) -> tuple:
        """Détecte la version de Python utilisée"""
        return sys.version_info[:2]
    
    def get_language_from_file(self, filepath: str) -> str:
        """Détermine le langage à partir de l'extension du fichier"""
        ext = Path(filepath).suffix.lower()
        return self.LANGUAGE_MAP.get(ext, 'unknown')
    
    def filter_rules_for_language(self, language: str, rules: List[Dict]) -> List[Dict]:
        """Filtre les règles applicables pour un langage donné"""
        filtered = []
        
        for rule in rules:
            rule_lang = rule.get('language', 'unknown')
            
            # Règles universelles (all)
            if rule_lang == 'all':
                filtered.append(rule)
            # Règles spécifiques au langage
            elif rule_lang == language:
                filtered.append(rule)
            # Règles sans langage spécifié (anciennes règles)
            elif rule_lang == 'unknown' and language == 'python':
                # Par défaut, les règles sans langage sont pour Python
                filtered.append(rule)
        
        return filtered
    
    def filter_rules_for_python_version(self, rules: List[Dict]) -> List[Dict]:
        """Filtre les règles selon la version de Python"""
        filtered = []
        major, minor = self.python_version
        
        for rule in rules:
            # Vérifier si la règle a des restrictions de version
            min_version = rule.get('min_python_version')
            max_version = rule.get('max_python_version')
            
            if min_version:
                min_major, min_minor = map(int, min_version.split('.'))
                if (major, minor) < (min_major, min_minor):
                    continue
            
            if max_version:
                max_major, max_minor = map(int, max_version.split('.'))
                if (major, minor) > (max_major, max_minor):
                    continue
            
            filtered.append(rule)
        
        return filtered
    
    def analyze_file(self, filepath: str) -> Dict:
        """Analyse un fichier avec les règles appropriées"""
        language = self.get_language_from_file(filepath)
        
        if language == 'unknown':
            return {
                'file': filepath,
                'language': language,
                'issues': [],
                'message': 'Type de fichier non supporté'
            }
        
        # Filtrer les règles par langage
        analysis_rules = self.filter_rules_for_language(language, self.analysis_rules)
        security_rules = self.filter_rules_for_language(language, self.security_rules)
        
        # Filtrer par version Python si applicable
        if language == 'python':
            analysis_rules = self.filter_rules_for_python_version(analysis_rules)
            security_rules = self.filter_rules_for_python_version(security_rules)
        
        # Lire le contenu du fichier
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            return {
                'file': filepath,
                'language': language,
                'issues': [],
                'error': f"Erreur de lecture: {e}"
            }
        
        # Analyser avec les règles filtrées
        issues = []
        issues.extend(self._apply_rules(content, analysis_rules, filepath))
        issues.extend(self._apply_rules(content, security_rules, filepath))
        
        return {
            'file': filepath,
            'language': language,
            'rules_applied': len(analysis_rules) + len(security_rules),
            'issues_found': len(issues),
            'issues': issues
        }
    
    def _apply_rules(self, content: str, rules: List[Dict], filepath: str) -> List[Dict]:
        """Applique les règles sur le contenu"""
        issues = []
        lines = content.split('\n')
        
        for rule in rules:
            pattern = rule.get('pattern', '')
            if not pattern:
                continue
            
            try:
                # Recherche multi-lignes
                for match in re.finditer(pattern, content, re.MULTILINE):
                    line_num = content[:match.start()].count('\n') + 1
                    
                    issues.append({
                        'rule_id': rule.get('id'),
                        'name': rule.get('name'),
                        'severity': rule.get('severity', 'info'),
                        'line': line_num,
                        'message': rule.get('description', rule.get('name')),
                        'recommendation': rule.get('recommendation', ''),
                        'category': rule.get('category', 'general')
                    })
            except re.error as e:
                # Pattern regex invalide, ignorer
                pass
        
        return issues
    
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
            result = self.analyze_file(filepath)
            results.append(result)
            total_issues += result.get('issues_found', 0)
            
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
    
    analyzer = SmartAnalyzer()
    
    if args.file:
        # Analyser un seul fichier
        result = analyzer.analyze_file(args.file)
        print(f"\n📄 Fichier: {result['file']}")
        print(f"🔤 Langage: {result['language']}")
        print(f"📏 Règles appliquées: {result.get('rules_applied', 0)}")
        print(f"⚠️  Problèmes: {result.get('issues_found', 0)}")
        
        if result.get('issues'):
            print("\n🔍 Détails:")
            for issue in result['issues']:
                print(f"  Ligne {issue['line']}: [{issue['severity']}] {issue['name']}")
                print(f"    → {issue['message']}")
                if issue.get('recommendation'):
                    print(f"    💡 {issue['recommendation']}")
    else:
        # Analyser le projet
        result = analyzer.analyze_project(args.path)
        analyzer.print_summary(result)
        
        if args.export:
            analyzer.export_results(result, args.export)


if __name__ == '__main__':
    main()

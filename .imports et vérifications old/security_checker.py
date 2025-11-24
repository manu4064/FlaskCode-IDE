#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Security Checker - Vérification Complète des Règles de Sécurité
Analyse les fichiers Python pour détecter les vulnérabilités
"""

import os
import re
import json
import sys
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Tuple
import argparse

class SecurityChecker:
    """Analyseur de sécurité pour code Python"""
    
    def __init__(self, rules_file='flaskcode/security_rules.json'):
        self.rules = []
        self.analysis_patterns = []
        self.load_rules(rules_file)
        self.load_analysis_patterns('flaskcode/analysis_rules.json')
        
    def load_rules(self, rules_file):
        """Charge les règles de sécurité"""
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.rules = data.get('rules', [])
        
    def load_analysis_patterns(self, patterns_file):
        """Charge les patterns d'analyse"""
        if os.path.exists(patterns_file):
            with open(patterns_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.analysis_patterns = data.get('patterns', [])
    
    def analyze_file(self, filepath: str) -> Dict:
        """Analyse un fichier Python"""
        results = {
            'file': filepath,
            'security_issues': [],
            'analysis_issues': [],
            'stats': {
                'critical': 0,
                'high': 0,
                'medium': 0,
                'low': 0,
                'total': 0
            }
        }
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                lines = content.split('\n')
                
            # Vérifier les règles de sécurité
            for rule in self.rules:
                matches = self.check_rule(content, lines, rule)
                if matches:
                    results['security_issues'].extend(matches)
                    for match in matches:
                        severity = rule.get('severity', 'medium')
                        results['stats'][severity] = results['stats'].get(severity, 0) + 1
                        results['stats']['total'] += 1
            
            # Vérifier les patterns d'analyse
            for pattern in self.analysis_patterns:
                matches = self.check_pattern(content, lines, pattern)
                if matches:
                    results['analysis_issues'].extend(matches)
                    
        except Exception as e:
            results['error'] = str(e)
        
        return results
    
    def check_rule(self, content: str, lines: List[str], rule: Dict) -> List[Dict]:
        """Vérifie une règle de sécurité"""
        matches = []
        pattern = rule.get('pattern', '')
        
        try:
            regex = re.compile(pattern, re.MULTILINE | re.IGNORECASE)
            
            for line_num, line in enumerate(lines, 1):
                if regex.search(line):
                    matches.append({
                        'line': line_num,
                        'code': line.strip(),
                        'rule_id': rule.get('id'),
                        'rule_name': rule.get('name'),
                        'severity': rule.get('severity', 'medium'),
                        'description': rule.get('description'),
                        'recommendation': rule.get('recommendation'),
                        'category': rule.get('category'),
                        'source': rule.get('source', 'Custom')
                    })
        except re.error:
            pass
        
        return matches
    
    def check_pattern(self, content: str, lines: List[str], pattern: Dict) -> List[Dict]:
        """Vérifie un pattern d'analyse"""
        matches = []
        pattern_regex = pattern.get('pattern', '')
        
        try:
            regex = re.compile(pattern_regex, re.MULTILINE)
            
            for line_num, line in enumerate(lines, 1):
                if regex.search(line):
                    matches.append({
                        'line': line_num,
                        'code': line.strip(),
                        'pattern_id': pattern.get('id'),
                        'pattern_name': pattern.get('name'),
                        'severity': pattern.get('severity', 'warning'),
                        'category': pattern.get('category')
                    })
        except re.error:
            pass
        
        return matches
    
    def analyze_directory(self, directory: str, recursive: bool = True) -> List[Dict]:
        """Analyse un répertoire"""
        results = []
        
        if recursive:
            for root, dirs, files in os.walk(directory):
                # Ignorer certains répertoires
                dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__', 'node_modules', 'venv', '.venv']]
                
                for file in files:
                    if file.endswith('.py'):
                        filepath = os.path.join(root, file)
                        result = self.analyze_file(filepath)
                        if result['stats']['total'] > 0 or result.get('analysis_issues'):
                            results.append(result)
        else:
            for file in os.listdir(directory):
                if file.endswith('.py'):
                    filepath = os.path.join(directory, file)
                    if os.path.isfile(filepath):
                        result = self.analyze_file(filepath)
                        if result['stats']['total'] > 0 or result.get('analysis_issues'):
                            results.append(result)
        
        return results
    
    def generate_report(self, results: List[Dict], format: str = 'text') -> str:
        """Génère un rapport"""
        if format == 'json':
            return json.dumps(results, indent=2, ensure_ascii=False)
        elif format == 'html':
            return self.generate_html_report(results)
        else:
            return self.generate_text_report(results)
    
    def generate_text_report(self, results: List[Dict]) -> str:
        """Génère un rapport texte"""
        report = []
        report.append("=" * 80)
        report.append("RAPPORT D'ANALYSE DE SÉCURITÉ")
        report.append("=" * 80)
        report.append(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Fichiers analysés: {len(results)}")
        report.append("")
        
        # Statistiques globales
        total_critical = sum(r['stats'].get('critical', 0) for r in results)
        total_high = sum(r['stats'].get('high', 0) for r in results)
        total_medium = sum(r['stats'].get('medium', 0) for r in results)
        total_low = sum(r['stats'].get('low', 0) for r in results)
        total_issues = sum(r['stats'].get('total', 0) for r in results)
        
        report.append("📊 STATISTIQUES GLOBALES")
        report.append("-" * 80)
        report.append(f"  🔴 Critique: {total_critical}")
        report.append(f"  🟠 Élevé:    {total_high}")
        report.append(f"  🟡 Moyen:    {total_medium}")
        report.append(f"  🟢 Bas:      {total_low}")
        report.append(f"  📊 Total:    {total_issues}")
        report.append("")
        
        # Détails par fichier
        for result in results:
            if result['stats']['total'] > 0:
                report.append("=" * 80)
                report.append(f"📁 {result['file']}")
                report.append("-" * 80)
                report.append(f"Issues: {result['stats']['total']} "
                            f"(🔴 {result['stats'].get('critical', 0)} "
                            f"🟠 {result['stats'].get('high', 0)} "
                            f"🟡 {result['stats'].get('medium', 0)} "
                            f"🟢 {result['stats'].get('low', 0)})")
                report.append("")
                
                # Issues de sécurité
                if result['security_issues']:
                    report.append("🛡️  VULNÉRABILITÉS DE SÉCURITÉ:")
                    report.append("")
                    
                    for issue in result['security_issues']:
                        severity_icon = {
                            'critical': '🔴',
                            'high': '🟠',
                            'medium': '🟡',
                            'low': '🟢'
                        }.get(issue['severity'], '⚪')
                        
                        report.append(f"  {severity_icon} Ligne {issue['line']}: {issue['rule_name']} [{issue['rule_id']}]")
                        report.append(f"     Sévérité: {issue['severity'].upper()}")
                        report.append(f"     Code: {issue['code']}")
                        report.append(f"     Description: {issue['description']}")
                        report.append(f"     Recommandation: {issue['recommendation']}")
                        if issue.get('source'):
                            report.append(f"     Source: {issue['source']}")
                        report.append("")
                
                # Issues d'analyse
                if result.get('analysis_issues'):
                    report.append("🐛 PROBLÈMES D'ANALYSE:")
                    report.append("")
                    
                    for issue in result['analysis_issues'][:10]:  # Limiter à 10
                        report.append(f"  ⚠️  Ligne {issue['line']}: {issue['pattern_name']}")
                        report.append(f"     Code: {issue['code']}")
                        report.append("")
        
        report.append("=" * 80)
        report.append("FIN DU RAPPORT")
        report.append("=" * 80)
        
        return "\n".join(report)
    
    def generate_html_report(self, results: List[Dict]) -> str:
        """Génère un rapport HTML"""
        total_critical = sum(r['stats'].get('critical', 0) for r in results)
        total_high = sum(r['stats'].get('high', 0) for r in results)
        total_medium = sum(r['stats'].get('medium', 0) for r in results)
        total_low = sum(r['stats'].get('low', 0) for r in results)
        total_issues = sum(r['stats'].get('total', 0) for r in results)
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Rapport d'Analyse de Sécurité</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; border-bottom: 3px solid #667eea; padding-bottom: 10px; }}
        .stats {{ display: flex; gap: 20px; margin: 20px 0; }}
        .stat-box {{ flex: 1; padding: 15px; border-radius: 6px; text-align: center; }}
        .stat-critical {{ background: #fee2e2; color: #991b1b; }}
        .stat-high {{ background: #fef3c7; color: #92400e; }}
        .stat-medium {{ background: #dbeafe; color: #1e40af; }}
        .stat-low {{ background: #d1fae5; color: #065f46; }}
        .stat-total {{ background: #e0e7ff; color: #3730a3; }}
        .file-section {{ margin: 20px 0; padding: 15px; background: #f9fafb; border-left: 4px solid #667eea; border-radius: 4px; }}
        .issue {{ margin: 10px 0; padding: 10px; background: white; border-radius: 4px; border-left: 4px solid #ccc; }}
        .issue-critical {{ border-left-color: #ef4444; }}
        .issue-high {{ border-left-color: #f59e0b; }}
        .issue-medium {{ border-left-color: #3b82f6; }}
        .issue-low {{ border-left-color: #10b981; }}
        .code {{ background: #f3f4f6; padding: 8px; border-radius: 4px; font-family: monospace; margin: 5px 0; }}
        .badge {{ display: inline-block; padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: bold; }}
        .badge-critical {{ background: #fee2e2; color: #991b1b; }}
        .badge-high {{ background: #fef3c7; color: #92400e; }}
        .badge-medium {{ background: #dbeafe; color: #1e40af; }}
        .badge-low {{ background: #d1fae5; color: #065f46; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🛡️ Rapport d'Analyse de Sécurité</h1>
        <p><strong>Date:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p><strong>Fichiers analysés:</strong> {len(results)}</p>
        
        <h2>📊 Statistiques Globales</h2>
        <div class="stats">
            <div class="stat-box stat-critical">
                <h3>{total_critical}</h3>
                <p>Critique</p>
            </div>
            <div class="stat-box stat-high">
                <h3>{total_high}</h3>
                <p>Élevé</p>
            </div>
            <div class="stat-box stat-medium">
                <h3>{total_medium}</h3>
                <p>Moyen</p>
            </div>
            <div class="stat-box stat-low">
                <h3>{total_low}</h3>
                <p>Bas</p>
            </div>
            <div class="stat-box stat-total">
                <h3>{total_issues}</h3>
                <p>Total</p>
            </div>
        </div>
        
        <h2>📁 Détails par Fichier</h2>
"""
        
        for result in results:
            if result['stats']['total'] > 0:
                html += f"""
        <div class="file-section">
            <h3>{result['file']}</h3>
            <p><strong>Issues:</strong> {result['stats']['total']} 
               (🔴 {result['stats'].get('critical', 0)} 
                🟠 {result['stats'].get('high', 0)} 
                🟡 {result['stats'].get('medium', 0)} 
                🟢 {result['stats'].get('low', 0)})</p>
"""
                
                for issue in result['security_issues']:
                    html += f"""
            <div class="issue issue-{issue['severity']}">
                <p><strong>Ligne {issue['line']}:</strong> {issue['rule_name']} 
                   <span class="badge badge-{issue['severity']}">{issue['severity'].upper()}</span></p>
                <div class="code">{issue['code']}</div>
                <p><strong>Description:</strong> {issue['description']}</p>
                <p><strong>Recommandation:</strong> {issue['recommendation']}</p>
                <p><small><strong>Source:</strong> {issue.get('source', 'Custom')}</small></p>
            </div>
"""
                
                html += """
        </div>
"""
        
        html += """
    </div>
</body>
</html>
"""
        return html


def main():
    """Point d'entrée principal"""
    parser = argparse.ArgumentParser(
        description='Security Checker - Vérification des règles de sécurité',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  %(prog)s file.py                    # Analyser un fichier
  %(prog)s .                          # Analyser le répertoire courant
  %(prog)s -r src/                    # Analyser récursivement
  %(prog)s -f json file.py            # Rapport JSON
  %(prog)s -f html -o report.html .   # Rapport HTML
        """
    )
    
    parser.add_argument('path', help='Fichier ou répertoire à analyser')
    parser.add_argument('-r', '--recursive', action='store_true', 
                       help='Analyser récursivement les sous-répertoires')
    parser.add_argument('-f', '--format', choices=['text', 'json', 'html'], 
                       default='text', help='Format du rapport (défaut: text)')
    parser.add_argument('-o', '--output', help='Fichier de sortie (défaut: stdout)')
    parser.add_argument('--rules', default='flaskcode/security_rules.json',
                       help='Fichier de règles de sécurité')
    
    args = parser.parse_args()
    
    # Créer le checker
    checker = SecurityChecker(args.rules)
    
    print("🔍 Analyse de sécurité en cours...")
    print(f"📁 Cible: {args.path}")
    print(f"📊 Règles chargées: {len(checker.rules)}")
    print()
    
    # Analyser
    if os.path.isfile(args.path):
        results = [checker.analyze_file(args.path)]
    elif os.path.isdir(args.path):
        results = checker.analyze_directory(args.path, args.recursive)
    else:
        print(f"❌ Erreur: {args.path} n'existe pas")
        sys.exit(1)
    
    # Générer le rapport
    report = checker.generate_report(results, args.format)
    
    # Sauvegarder ou afficher
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"✅ Rapport sauvegardé: {args.output}")
    else:
        print(report)
    
    # Code de sortie
    total_critical = sum(r['stats'].get('critical', 0) for r in results)
    total_high = sum(r['stats'].get('high', 0) for r in results)
    
    if total_critical > 0:
        sys.exit(2)  # Vulnérabilités critiques
    elif total_high > 0:
        sys.exit(1)  # Vulnérabilités élevées
    else:
        sys.exit(0)  # OK


if __name__ == '__main__':
    main()

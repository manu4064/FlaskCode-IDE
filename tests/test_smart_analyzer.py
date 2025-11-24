#!/usr/bin/env python3
"""
Test de l'analyseur intelligent sur quelques fichiers
"""

from flaskcode.smart_analyzer import SmartAnalyzer

def test_single_files():
    """Test sur des fichiers individuels"""
    analyzer = SmartAnalyzer()

    test_files = [
        'flaskcode/views.py',
        'flaskcode/static/js/code-analyzer.js',
        'flaskcode/templates/flaskcode/index.html',
        'flaskcode/static/css/styles.css'
    ]

    print("="*70)
    print("  TEST DE L'ANALYSEUR INTELLIGENT")
    print("="*70)

    for filepath in test_files:
        print(f"\n{'='*70}")
        print(f"📄 Fichier: {filepath}")
        print('='*70)

        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        result = analyzer.analyze_code(content, filepath)

        print(f"🔤 Langage détecté: {result['language']}")
        print(f"🛡️ Problèmes de sécurité: {result.get('issues_found', 0)}")
        print(f"❌ Erreurs: {result.get('errors_found', 0)}")
        print(f"⚠️  Avertissements: {result.get('warnings_found', 0)}")

        if result.get('error'):
            print(f"❌ Erreur: {result['error']}")
            continue

        # Afficher les 5 premiers problèmes
        issues = result.get('issues', [])
        if issues:
            print(f"\n🔍 Premiers problèmes (max 5):")
            for issue in issues[:5]:
                severity_emoji = {
                    'critical': '🔴',
                    'error': '🔴',
                    'high': '🟠',
                    'warning': '🟡',
                    'medium': '🟡',
                    'low': '🟢',
                    'info': '🔵'
                }
                emoji = severity_emoji.get(issue['severity'], '⚪')
                print(f"\n  {emoji} Ligne {issue['line']}: {issue['rule_name']}")
                print(f"     Sévérité: {issue['severity']}")
                print(f"     Message: {issue['description']}")
                if issue.get('recommendation'):
                    print(f"     💡 Recommandation: {issue['recommendation']}")
        else:
            print("\n✅ Aucun problème de sécurité détecté!")

def test_file_discovery():
    """Test de la découverte de fichiers"""
    analyzer = SmartAnalyzer()

    print("\n" + "="*70)
    print("  TEST DE LA DÉCOUVERTE DE FICHIERS")
    print("="*70)

    files = analyzer.find_files_to_analyze('flaskcode')

    print(f"\n📁 Total de fichiers trouvés: {len(files)}")

    # Grouper par extension
    by_ext = {}
    for filepath in files:
        ext = filepath.split('.')[-1]
        by_ext[ext] = by_ext.get(ext, 0) + 1

    print("\n📊 Répartition par extension:")
    for ext, count in sorted(by_ext.items(), key=lambda x: x[1], reverse=True):
        print(f"  .{ext:10s}: {count:3d} fichiers")

if __name__ == '__main__':
    test_file_discovery()
    test_single_files()

#!/usr/bin/env python3
"""
Démonstration de l'optimisation de l'analyseur
Compare l'approche non optimisée vs optimisée
"""

from flaskcode.smart_analyzer import SmartAnalyzer
import time

def demo_optimization():
    """Démontre les gains de l'optimisation"""
    
    print("="*70)
    print("  DÉMONSTRATION DE L'OPTIMISATION")
    print("="*70)
    
    analyzer = SmartAnalyzer()
    
    # Fichiers de test
    test_files = {
        'flaskcode/views.py': 'python',
        'flaskcode/static/js/code-analyzer.js': 'javascript',
        'flaskcode/templates/flaskcode/index.html': 'html',
        'flaskcode/static/css/styles.css': 'css'
    }
    
    print(f"\n🐍 Python version détectée: {analyzer.python_version[0]}.{analyzer.python_version[1]}")
    print(f"\n📊 Règles totales disponibles:")
    print(f"  - Analyse: {len(analyzer.analysis_rules)} règles")
    print(f"  - Sécurité: {len(analyzer.security_rules)} règles")
    print(f"  - TOTAL: {len(analyzer.analysis_rules) + len(analyzer.security_rules)} règles")
    
    print("\n" + "="*70)
    print("  COMPARAISON: NON OPTIMISÉ vs OPTIMISÉ")
    print("="*70)
    
    total_rules_unoptimized = 0
    total_rules_optimized = 0
    
    for filepath, expected_lang in test_files.items():
        print(f"\n📄 {filepath}")
        print(f"   Langage: {expected_lang}")
        
        # Non optimisé : toutes les règles
        all_rules = len(analyzer.analysis_rules) + len(analyzer.security_rules)
        total_rules_unoptimized += all_rules
        
        # Optimisé : règles filtrées
        lang = analyzer.get_language_from_file(filepath)
        analysis_filtered = analyzer.filter_rules_for_language(lang, analyzer.analysis_rules)
        security_filtered = analyzer.filter_rules_for_language(lang, analyzer.security_rules)
        
        if lang == 'python':
            analysis_filtered = analyzer.filter_rules_for_python_version(analysis_filtered)
            security_filtered = analyzer.filter_rules_for_python_version(security_filtered)
        
        optimized_rules = len(analysis_filtered) + len(security_filtered)
        total_rules_optimized += optimized_rules
        
        reduction = ((all_rules - optimized_rules) / all_rules) * 100
        
        print(f"   ❌ Non optimisé: {all_rules} règles")
        print(f"   ✅ Optimisé: {optimized_rules} règles")
        print(f"   📉 Réduction: {reduction:.1f}%")
    
    print("\n" + "="*70)
    print("  RÉSUMÉ GLOBAL")
    print("="*70)
    
    total_reduction = ((total_rules_unoptimized - total_rules_optimized) / total_rules_unoptimized) * 100
    
    print(f"\n📊 Total de vérifications:")
    print(f"   ❌ Non optimisé: {total_rules_unoptimized:,} vérifications")
    print(f"   ✅ Optimisé: {total_rules_optimized:,} vérifications")
    print(f"   📉 Réduction: {total_reduction:.1f}%")
    
    # Estimation pour tout le projet
    files = analyzer.find_files_to_analyze('flaskcode')
    
    print(f"\n🚀 Projection sur tout le projet ({len(files)} fichiers):")
    
    # Compter par langage
    files_by_lang = {}
    for f in files:
        lang = analyzer.get_language_from_file(f)
        files_by_lang[lang] = files_by_lang.get(lang, 0) + 1
    
    project_unoptimized = len(files) * (len(analyzer.analysis_rules) + len(analyzer.security_rules))
    project_optimized = 0
    
    for lang, count in files_by_lang.items():
        analysis_filtered = analyzer.filter_rules_for_language(lang, analyzer.analysis_rules)
        security_filtered = analyzer.filter_rules_for_language(lang, analyzer.security_rules)
        
        if lang == 'python':
            analysis_filtered = analyzer.filter_rules_for_python_version(analysis_filtered)
            security_filtered = analyzer.filter_rules_for_python_version(security_filtered)
        
        lang_rules = len(analysis_filtered) + len(security_filtered)
        project_optimized += count * lang_rules
    
    project_reduction = ((project_unoptimized - project_optimized) / project_unoptimized) * 100
    
    print(f"   ❌ Non optimisé: {project_unoptimized:,} vérifications")
    print(f"   ✅ Optimisé: {project_optimized:,} vérifications")
    print(f"   📉 Réduction: {project_reduction:.1f}%")
    
    # Estimation de temps
    time_per_check = 0.001  # 1ms par vérification (estimation)
    time_unoptimized = project_unoptimized * time_per_check
    time_optimized = project_optimized * time_per_check
    
    print(f"\n⏱️  Estimation de temps d'analyse:")
    print(f"   ❌ Non optimisé: {time_unoptimized:.1f} secondes")
    print(f"   ✅ Optimisé: {time_optimized:.1f} secondes")
    print(f"   ⚡ Gain de temps: {time_unoptimized - time_optimized:.1f} secondes")
    
    print("\n" + "="*70)
    print("  BÉNÉFICES DE L'OPTIMISATION")
    print("="*70)
    
    print(f"""
✅ Réduction de {project_reduction:.0f}% des vérifications
✅ Gain de temps de {time_unoptimized - time_optimized:.0f} secondes
✅ Moins de faux positifs
✅ Règles adaptées au langage
✅ Support de la version Python
✅ Analyse de toute l'arborescence
    """)

if __name__ == '__main__':
    demo_optimization()

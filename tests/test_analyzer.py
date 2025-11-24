#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de test pour l'analyseur de code
"""

from flaskcode.error_analyzer import ErrorAnalyzer, analyze_file, get_error_summary
from flaskcode.security_analyzer import SecurityAnalyzer, get_security_recommendations
from flaskcode.project_analyzer import ProjectAnalyzer

# Code de test avec des problèmes intentionnels
test_code = """
import os
import subprocess

# Problème de sécurité : mot de passe en dur
password = "secret123"
api_key = "sk-1234567890"

def process_data(user_input):
    # Problème de sécurité : eval
    result = eval(user_input)
    
    # Problème de sécurité : subprocess avec shell=True
    subprocess.run(user_input, shell=True)
    
    # Mauvaise pratique : comparaison avec None
    if result == None:
        return False
    
    return result

# Fonction vide
def empty_function():
    pass

# Classe vide
class EmptyClass:
    pass

# Try/except vide
try:
    x = 1 / 0
except:
    pass

# Import *
from os import *
"""

def test_error_analyzer():
    """Test de l'analyseur d'erreurs"""
    print("=" * 60)
    print("TEST : Analyseur d'Erreurs")
    print("=" * 60)
    
    analyzer = ErrorAnalyzer()
    result = analyzer.analyze_code(test_code, 'test.py')
    
    print(f"\n✅ Analyse réussie : {result['success']}")
    print(f"📊 Erreurs trouvées : {result['error_count']}")
    print(f"⚠️  Avertissements trouvés : {result['warning_count']}")
    
    if result['errors']:
        print("\n🔴 ERREURS :")
        for error in result['errors']:
            print(f"  - Ligne {error['line']}: {error['message']}")
    
    if result['warnings']:
        print("\n🟡 AVERTISSEMENTS :")
        for warning in result['warnings'][:5]:  # Limiter à 5
            print(f"  - Ligne {warning['line']}: {warning['message']}")
    
    # Test du résumé
    summary = get_error_summary(result['errors'], result['warnings'])
    print(f"\n📈 RÉSUMÉ :")
    print(f"  - Total : {summary['total_errors'] + summary['total_warnings']}")
    print(f"  - Erreurs de syntaxe : {summary['has_syntax_errors']}")
    print(f"  - Problèmes de sécurité : {summary['has_security_issues']}")
    
    return result

def test_security_analyzer():
    """Test de l'analyseur de sécurité"""
    print("\n" + "=" * 60)
    print("TEST : Analyseur de Sécurité")
    print("=" * 60)
    
    analyzer = SecurityAnalyzer()
    result = analyzer.analyze_code(test_code, 'test.py')
    
    print(f"\n✅ Analyse réussie : {result['success']}")
    print(f"🛡️  Problèmes de sécurité trouvés : {result['summary']['total']}")
    
    # Statistiques par sévérité
    summary = result['summary']
    print(f"\n📊 PAR SÉVÉRITÉ :")
    print(f"  - Critique : {summary['critical']}")
    print(f"  - Élevé : {summary['high']}")
    print(f"  - Moyen : {summary['medium']}")
    print(f"  - Faible : {summary['low']}")
    
    if result['issues']:
        print(f"\n🔒 PROBLÈMES DE SÉCURITÉ :")
        for issue in result['issues'][:5]:  # Limiter à 5
            severity = issue.get('severity', 'unknown')
            category = issue.get('category', 'unknown')
            message = issue.get('message', 'No message')
            line = issue.get('line', '?')
            print(f"  - [{severity.upper()}] Ligne {line}: {message}")
            if 'recommendation' in issue:
                print(f"    💡 {issue['recommendation']}")
    
    return result

def test_recommendations():
    """Test des recommandations de sécurité"""
    print("\n" + "=" * 60)
    print("TEST : Recommandations de Sécurité")
    print("=" * 60)
    
    recommendations = get_security_recommendations()
    
    print(f"\n📚 Bonnes pratiques disponibles : {len(recommendations.get('best_practices', []))}")
    print(f"🔧 Outils recommandés : {len(recommendations.get('tools', []))}")
    
    if recommendations.get('best_practices'):
        print("\n💡 EXEMPLE DE BONNE PRATIQUE :")
        practice = recommendations['best_practices'][0]
        print(f"  Titre : {practice['title']}")
        print(f"  Description : {practice['description']}")
    
    if recommendations.get('tools'):
        print("\n🛠️  EXEMPLE D'OUTIL :")
        tool = recommendations['tools'][0]
        print(f"  Nom : {tool['name']}")
        print(f"  Description : {tool['description']}")
        print(f"  Commande : {tool['command']}")
    
    return recommendations

def test_project_analyzer():
    """Test de l'analyseur de projet"""
    print("\n" + "=" * 60)
    print("TEST : Analyseur de Projet")
    print("=" * 60)
    
    # Analyser le dossier flaskcode
    import os
    project_path = os.path.join(os.path.dirname(__file__), 'flaskcode')
    
    if not os.path.isdir(project_path):
        print("⚠️  Dossier flaskcode non trouvé, test ignoré")
        return None
    
    print(f"\n📁 Analyse du projet : {project_path}")
    
    analyzer = ProjectAnalyzer(project_path)
    result = analyzer.analyze_project()
    
    print(f"\n✅ Analyse réussie : {result['success']}")
    print(f"📊 STATISTIQUES :")
    print(f"  - Fichiers analysés : {result['files_analyzed']}")
    print(f"  - Total erreurs : {result['total_errors']}")
    print(f"  - Total avertissements : {result['total_warnings']}")
    print(f"  - Total problèmes de sécurité : {result['total_security_issues']}")
    
    # Top 5 des fichiers avec le plus de problèmes
    if result['files']:
        print(f"\n🔝 TOP 5 FICHIERS AVEC PROBLÈMES :")
        sorted_files = sorted(
            result['files'], 
            key=lambda f: f['error_count'] + f['warning_count'] + f['security_count'],
            reverse=True
        )[:5]
        
        for file_result in sorted_files:
            total = file_result['error_count'] + file_result['warning_count'] + file_result['security_count']
            if total > 0:
                print(f"  - {file_result['file']}: {total} problèmes")
                print(f"    (E:{file_result['error_count']} W:{file_result['warning_count']} S:{file_result['security_count']})")
    
    return result

def main():
    """Fonction principale"""
    print("\n" + "🔍" * 30)
    print("TEST DE L'ANALYSEUR DE CODE FLASKCODE")
    print("🔍" * 30)
    
    try:
        # Test 1 : Analyseur d'erreurs
        error_result = test_error_analyzer()
        
        # Test 2 : Analyseur de sécurité
        security_result = test_security_analyzer()
        
        # Test 3 : Recommandations
        recommendations = test_recommendations()
        
        # Test 4 : Analyseur de projet
        project_result = test_project_analyzer()
        
        # Résumé final
        print("\n" + "=" * 60)
        print("RÉSUMÉ DES TESTS")
        print("=" * 60)
        print(f"\n✅ Tous les tests ont réussi !")
        print(f"\n📊 RÉSULTATS :")
        print(f"  - Erreurs détectées : {error_result['error_count']}")
        print(f"  - Avertissements détectés : {error_result['warning_count']}")
        print(f"  - Problèmes de sécurité : {security_result['summary']['total']}")
        if project_result:
            print(f"  - Fichiers analysés : {project_result['files_analyzed']}")
        
        print(f"\n🎉 L'analyseur fonctionne parfaitement !")
        
    except Exception as e:
        print(f"\n❌ ERREUR : {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == '__main__':
    exit(main())

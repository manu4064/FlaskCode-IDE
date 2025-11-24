#!/usr/bin/env python3
"""
Script de vérification de l'implémentation du filtrage
"""

import os
import re

def check_file_exists(filepath):
    """Vérifie qu'un fichier existe"""
    exists = os.path.exists(filepath)
    status = "✅" if exists else "❌"
    print(f"{status} {filepath}")
    return exists

def check_pattern_in_file(filepath, pattern, description):
    """Vérifie qu'un pattern existe dans un fichier"""
    if not os.path.exists(filepath):
        print(f"❌ {description} - Fichier non trouvé: {filepath}")
        return False
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        found = re.search(pattern, content, re.MULTILINE | re.DOTALL)
        status = "✅" if found else "❌"
        print(f"{status} {description}")
        return found is not None

def main():
    print("=" * 70)
    print("🔍 VÉRIFICATION DE L'IMPLÉMENTATION DU FILTRAGE")
    print("=" * 70)
    print()
    
    # Vérifier les fichiers modifiés
    print("📁 Fichiers JavaScript modifiés:")
    files_ok = True
    files_ok &= check_file_exists("flaskcode/static/js/code-analyzer.js")
    files_ok &= check_file_exists("flaskcode/static/js/unified-analysis-modal.js")
    files_ok &= check_file_exists("flaskcode/static/js/unified-analysis-config.js")
    print()
    
    # Vérifier les fichiers de documentation
    print("📚 Fichiers de documentation:")
    docs_ok = True
    docs_ok &= check_file_exists("FILTRAGE_MODAL_COMPLETE.md")
    docs_ok &= check_file_exists("INTEGRATION_FILTRAGE_COMPLETE.md")
    docs_ok &= check_file_exists("GUIDE_TEST_FILTRAGE.md")
    docs_ok &= check_file_exists("FILTRAGE_PRET.txt")
    print()
    
    # Vérifier les fichiers de test
    print("🧪 Fichiers de test:")
    tests_ok = True
    tests_ok &= check_file_exists("test_filtrage_integration.html")
    print()
    
    # Vérifier les modifications dans code-analyzer.js
    print("🔧 Modifications dans code-analyzer.js:")
    analyzer_ok = True
    
    # Vérifier updateSecurityStats avec filtrage
    analyzer_ok &= check_pattern_in_file(
        "flaskcode/static/js/code-analyzer.js",
        r"function updateSecurityStats\(\).*filterSecurityResults\(currentAnalysisResults\.security\)",
        "updateSecurityStats() utilise filterSecurityResults()"
    )
    
    # Vérifier l'écouteur d'événement
    analyzer_ok &= check_pattern_in_file(
        "flaskcode/static/js/code-analyzer.js",
        r"\$\(document\)\.on\('analysisConfigChanged'",
        "Écouteur 'analysisConfigChanged' présent"
    )
    
    # Vérifier le log d'initialisation
    analyzer_ok &= check_pattern_in_file(
        "flaskcode/static/js/code-analyzer.js",
        r"Code analyzer initialisé avec écouteur",
        "Log d'initialisation présent"
    )
    
    # Vérifier renderSecurityList avec filtrage
    analyzer_ok &= check_pattern_in_file(
        "flaskcode/static/js/code-analyzer.js",
        r"function renderSecurityList\(\).*FILTRAGE SELON LA CONFIGURATION",
        "renderSecurityList() applique le filtrage"
    )
    print()
    
    # Vérifier les modifications dans unified-analysis-modal.js
    print("🔧 Modifications dans unified-analysis-modal.js:")
    modal_ok = True
    
    # Vérifier saveUIToConfig avec paramètre triggerEvent
    modal_ok &= check_pattern_in_file(
        "flaskcode/static/js/unified-analysis-modal.js",
        r"function saveUIToConfig\(triggerEvent\)",
        "saveUIToConfig() accepte le paramètre triggerEvent"
    )
    
    # Vérifier le déclenchement d'événement
    modal_ok &= check_pattern_in_file(
        "flaskcode/static/js/unified-analysis-modal.js",
        r"if \(triggerEvent !== false\).*\$\(document\)\.trigger\('analysisConfigChanged'",
        "Déclenchement conditionnel de l'événement"
    )
    
    # Vérifier les boutons
    modal_ok &= check_pattern_in_file(
        "flaskcode/static/js/unified-analysis-modal.js",
        r"saveUIToConfig\(true\)",
        "Boutons déclenchent l'événement avec saveUIToConfig(true)"
    )
    
    modal_ok &= check_pattern_in_file(
        "flaskcode/static/js/unified-analysis-modal.js",
        r"saveUIToConfig\(false\)",
        "Changements ne déclenchent pas l'événement avec saveUIToConfig(false)"
    )
    print()
    
    # Vérifier unified-analysis-config.js
    print("🔧 Vérifications dans unified-analysis-config.js:")
    config_ok = True
    
    config_ok &= check_pattern_in_file(
        "flaskcode/static/js/unified-analysis-config.js",
        r"save:.*function\(\).*\$\(document\)\.trigger\('analysisConfigChanged'",
        "save() déclenche l'événement 'analysisConfigChanged'"
    )
    
    config_ok &= check_pattern_in_file(
        "flaskcode/static/js/unified-analysis-config.js",
        r"filterResults:.*function\(results\)",
        "filterResults() est présent"
    )
    print()
    
    # Résumé
    print("=" * 70)
    print("📊 RÉSUMÉ")
    print("=" * 70)
    
    all_ok = files_ok and docs_ok and tests_ok and analyzer_ok and modal_ok and config_ok
    
    if all_ok:
        print("✅ Toutes les vérifications sont passées !")
        print()
        print("🎉 L'implémentation du filtrage est complète et opérationnelle !")
        print()
        print("📝 Prochaines étapes :")
        print("   1. Ouvrir test_filtrage_integration.html dans un navigateur")
        print("   2. Cliquer sur 'Lancer Tous les Tests'")
        print("   3. Vérifier que tous les tests passent (5/5)")
        print("   4. Tester dans l'éditeur FlaskCode")
        print()
        print("📚 Documentation :")
        print("   • FILTRAGE_PRET.txt : Guide rapide")
        print("   • GUIDE_TEST_FILTRAGE.md : Guide de test détaillé")
        print("   • FILTRAGE_MODAL_COMPLETE.md : Documentation technique")
        return 0
    else:
        print("❌ Certaines vérifications ont échoué.")
        print()
        print("🔍 Vérifiez les erreurs ci-dessus et corrigez les problèmes.")
        return 1

if __name__ == "__main__":
    exit(main())

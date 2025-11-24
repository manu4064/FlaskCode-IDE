#!/usr/bin/env python3
"""
Vérification finale du filtrage dans l'application
"""

import os
import re

def check_pattern(filepath, pattern, description):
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
    print("═" * 70)
    print("🔍 VÉRIFICATION FINALE DU FILTRAGE DANS L'APPLICATION")
    print("═" * 70)
    print()
    
    all_ok = True
    
    # Vérifications dans code-analyzer.js
    print("📄 code-analyzer.js")
    print("─" * 70)
    
    all_ok &= check_pattern(
        "flaskcode/static/js/code-analyzer.js",
        r"function filterSecurityResults\(results\)",
        "1. Fonction filterSecurityResults() existe"
    )
    
    all_ok &= check_pattern(
        "flaskcode/static/js/code-analyzer.js",
        r"function updateSecurityStats\(\).*filterSecurityResults\(currentAnalysisResults\.security\)",
        "2. updateSecurityStats() utilise filterSecurityResults()"
    )
    
    all_ok &= check_pattern(
        "flaskcode/static/js/code-analyzer.js",
        r"function renderSecurityList\(\).*FILTRAGE SELON LA CONFIGURATION",
        "3. renderSecurityList() applique le filtrage"
    )
    
    all_ok &= check_pattern(
        "flaskcode/static/js/code-analyzer.js",
        r"\$\(document\)\.on\('analysisConfigChanged'.*function\(event, config\)",
        "4. Écouteur analysisConfigChanged présent"
    )
    
    all_ok &= check_pattern(
        "flaskcode/static/js/code-analyzer.js",
        r"updateSecurityStats\(\).*renderSecurityList\(\)",
        "5. Écouteur appelle updateSecurityStats() et renderSecurityList()"
    )
    
    print()
    
    # Vérifications dans unified-analysis-modal.js
    print("📄 unified-analysis-modal.js")
    print("─" * 70)
    
    all_ok &= check_pattern(
        "flaskcode/static/js/unified-analysis-modal.js",
        r"function saveUIToConfig\(triggerEvent\)",
        "1. saveUIToConfig() accepte le paramètre triggerEvent"
    )
    
    all_ok &= check_pattern(
        "flaskcode/static/js/unified-analysis-modal.js",
        r"if \(triggerEvent !== false\).*\$\(document\)\.trigger\('analysisConfigChanged'",
        "2. Déclenchement conditionnel de l'événement"
    )
    
    all_ok &= check_pattern(
        "flaskcode/static/js/unified-analysis-modal.js",
        r"saveUIToConfig\(true\)",
        "3. Boutons déclenchent l'événement avec saveUIToConfig(true)"
    )
    
    all_ok &= check_pattern(
        "flaskcode/static/js/unified-analysis-modal.js",
        r"saveUIToConfig\(false\)",
        "4. Changements ne déclenchent pas avec saveUIToConfig(false)"
    )
    
    print()
    
    # Vérifications dans unified-analysis-config.js
    print("📄 unified-analysis-config.js")
    print("─" * 70)
    
    all_ok &= check_pattern(
        "flaskcode/static/js/unified-analysis-config.js",
        r"save:.*function\(\).*\$\(document\)\.trigger\('analysisConfigChanged'",
        "1. save() déclenche l'événement analysisConfigChanged"
    )
    
    all_ok &= check_pattern(
        "flaskcode/static/js/unified-analysis-config.js",
        r"filterResults:.*function\(results\)",
        "2. filterResults() est présent"
    )
    
    print()
    print("═" * 70)
    
    if all_ok:
        print("✅ TOUTES LES VÉRIFICATIONS SONT PASSÉES !")
        print()
        print("🎉 Le filtrage est correctement appliqué à l'application !")
        print()
        print("📝 Prochaines étapes :")
        print("   1. Lancer l'application : python run.py")
        print("   2. Ouvrir dans le navigateur : http://localhost:5000")
        print("   3. Ouvrir la console (F12)")
        print("   4. Copier-coller le contenu de : test_filtrage_application.js")
        print("   5. Vérifier que tous les tests passent")
        print()
        print("📚 Documentation :")
        print("   • FILTRAGE_APPLIQUE.txt : Résumé")
        print("   • VALIDATION_FILTRAGE_APPLICATION.md : Guide complet")
        print("   • INDEX_FILTRAGE.md : Navigation")
        print()
        return 0
    else:
        print("❌ CERTAINES VÉRIFICATIONS ONT ÉCHOUÉ")
        print()
        print("🔍 Actions à entreprendre :")
        print("   1. Vérifier les erreurs ci-dessus")
        print("   2. Relire les fichiers modifiés")
        print("   3. Vérifier que l'autofix n'a pas supprimé de code")
        print("   4. Réexécuter ce script après correction")
        print()
        return 1

if __name__ == "__main__":
    exit(main())

#!/usr/bin/env python3
"""
Import de TOUS les standards de sécurité complets
Exécute tous les imports en une seule commande
"""

import subprocess
import sys

def run_import(script_name, description):
    """Exécute un script d'import"""
    print(f"\n{'='*60}")
    print(f"  {description}")
    print(f"{'='*60}\n")
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=True,
            text=True,
            encoding='utf-8'
        )
        
        print(result.stdout)
        
        if result.returncode != 0:
            print(f"❌ ERREUR lors de l'exécution de {script_name}")
            print(result.stderr)
            return False
        
        return True
    except Exception as e:
        print(f"❌ ERREUR: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("  IMPORT COMPLET DE TOUS LES STANDARDS DE SÉCURITÉ")
    print("="*60)
    
    imports = [
        ("import_complete_owasp.py", "OWASP - Toutes les vulnérabilités web"),
        ("import_complete_sans.py", "SANS - Toutes les erreurs dangereuses"),
        ("import_complete_cert.py", "CERT - Toutes les règles de codage sécurisé"),
        ("import_complete_pcidss.py", "PCI-DSS - Toutes les exigences de paiement"),
    ]
    
    success_count = 0
    total_count = len(imports)
    
    for script, description in imports:
        if run_import(script, description):
            success_count += 1
    
    print("\n" + "="*60)
    print("  RÉSUMÉ FINAL")
    print("="*60)
    print(f"\nImports réussis: {success_count}/{total_count}")
    
    if success_count == total_count:
        print("\n✅ TOUS LES STANDARDS ONT ÉTÉ IMPORTÉS AVEC SUCCÈS!")
        print("\nStandards importés:")
        print("  • OWASP Complete - Toutes les vulnérabilités web")
        print("  • SANS Complete - Toutes les erreurs de programmation")
        print("  • CERT Complete - Toutes les règles de codage sécurisé Python")
        print("  • PCI-DSS Complete - Toutes les exigences de sécurité des paiements")
    else:
        print(f"\n⚠️  {total_count - success_count} import(s) ont échoué")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())

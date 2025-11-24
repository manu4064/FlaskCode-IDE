#!/usr/bin/env python3
"""
Script de vérification rapide de l'import des règles
"""

import json
import os
from pathlib import Path

def check_file(filepath, expected_key, min_count):
    """Vérifie un fichier JSON"""
    if not os.path.exists(filepath):
        return False, f"Fichier manquant: {filepath}"
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if expected_key not in data:
            return False, f"Clé '{expected_key}' manquante"
        
        count = len(data[expected_key])
        if count < min_count:
            return False, f"Seulement {count} éléments (attendu: {min_count}+)"
        
        return True, f"{count} éléments"
    
    except json.JSONDecodeError as e:
        return False, f"JSON invalide: {str(e)}"
    except Exception as e:
        return False, f"Erreur: {str(e)}"

def main():
    print("=" * 60)
    print("Vérification de l'Import des Règles")
    print("=" * 60)
    print()
    
    checks = [
        ("flaskcode/security_rules.json", "rules", 20, "Règles de sécurité"),
        ("flaskcode/analysis_rules.json", "patterns", 30, "Patterns d'analyse"),
        ("flaskcode/security_sources.json", "sources", 3, "Sources web"),
    ]
    
    all_ok = True
    
    for filepath, key, min_count, name in checks:
        success, message = check_file(filepath, key, min_count)
        
        if success:
            print(f"✓ {name:25} {message}")
        else:
            print(f"✗ {name:25} {message}")
            all_ok = False
    
    print()
    
    # Vérifier les scripts
    scripts = [
        "import_all_rules.py",
        "test_security_routes.py",
        "example_security_rules.json",
        "example_analysis_rules.json"
    ]
    
    print("Fichiers auxiliaires:")
    for script in scripts:
        if os.path.exists(script):
            size = os.path.getsize(script)
            print(f"✓ {script:30} ({size:,} bytes)")
        else:
            print(f"✗ {script:30} MANQUANT")
            all_ok = False
    
    print()
    print("=" * 60)
    
    if all_ok:
        print("✅ Tout est en ordre!")
        print()
        print("Prochaines étapes:")
        print("1. python run.py")
        print("2. Ouvrir http://localhost:5000/security-manager")
        print("3. Vérifier les règles dans l'interface")
        return 0
    else:
        print("⚠️  Certains fichiers sont manquants ou invalides")
        print()
        print("Pour réimporter:")
        print("python import_all_rules.py")
        return 1

if __name__ == "__main__":
    exit(main())

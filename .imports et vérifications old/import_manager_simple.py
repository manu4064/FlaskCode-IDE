#!/usr/bin/env python3
"""
Gestionnaire d'Import Simple et Complet
Permet de gérer facilement les imports de règles de sécurité et d'analyse
"""

import json
import os
from pathlib import Path
import sys

# Chemins des fichiers
SECURITY_RULES_FILE = Path("flaskcode/security_rules.json")
ANALYSIS_RULES_FILE = Path("flaskcode/analysis_rules.json")
SOURCES_FILE = Path("flaskcode/security_sources.json")

def charger_regles_securite():
    """Charge les règles de sécurité"""
    if SECURITY_RULES_FILE.exists():
        with open(SECURITY_RULES_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('rules', [])
    return []

def charger_patterns_analyse():
    """Charge les patterns d'analyse"""
    if ANALYSIS_RULES_FILE.exists():
        with open(ANALYSIS_RULES_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('patterns', [])
    return []

def charger_sources():
    """Charge les sources configurées"""
    if SOURCES_FILE.exists():
        with open(SOURCES_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('sources', [])
    return []

def sauvegarder_regles_securite(rules):
    """Sauvegarde les règles de sécurité"""
    with open(SECURITY_RULES_FILE, 'w', encoding='utf-8') as f:
        json.dump({'rules': rules, 'total': len(rules)}, f, indent=2, ensure_ascii=False)

def sauvegarder_patterns_analyse(patterns):
    """Sauvegarde les patterns d'analyse"""
    with open(ANALYSIS_RULES_FILE, 'w', encoding='utf-8') as f:
        json.dump({'patterns': patterns, 'total': len(patterns)}, f, indent=2, ensure_ascii=False)

def sauvegarder_sources(sources):
    """Sauvegarde les sources"""
    with open(SOURCES_FILE, 'w', encoding='utf-8') as f:
        json.dump({'sources': sources}, f, indent=2, ensure_ascii=False)

def afficher_menu_principal():
    """Affiche le menu principal"""
    print("\n" + "=" * 70)
    print("GESTIONNAIRE D'IMPORT - RÈGLES DE SÉCURITÉ & ANALYSE")
    print("=" * 70)
    print()
    print("1. 📊 Voir l'état actuel")
    print("2. 📥 Lancer un import")
    print("3. 🌐 Gérer les sources")
    print("4. 🗑️  Supprimer des règles")
    print("5. 🔄 Réinitialiser tout")
    print("6. ❌ Quitter")
    print()

def afficher_etat():
    """Affiche l'état actuel"""
    rules = charger_regles_securite()
    patterns = charger_patterns_analyse()
    sources = charger_sources()
    
    print("\n📊 ÉTAT ACTUEL")
    print("=" * 70)
    print(f"Règles de sécurité: {len(rules)}")
    print(f"Patterns d'analyse: {len(patterns)}")
    print(f"Sources configurées: {len(sources)}")
    print()
    
    if sources:
        print("Sources disponibles:")
        for i, source in enumerate(sources, 1):
            status = "✓ Activé" if source.get('enabled', True) else "✗ Désactivé"
            print(f"  {i}. {source['name']} ({source['type']}) - {status}")

def menu_import():
    """Menu d'import"""
    print("\n📥 LANCER UN IMPORT")
    print("=" * 70)
    print("1. Import depuis fichier local (Bandit)")
    print("2. Import depuis fichier local (Pylint)")
    print("3. Import toutes les règles de base")
    print("4. Import alertes et erreurs")
    print("5. Retour")
    print()
    
    choix = input("Votre choix: ").strip()
    
    if choix == '1':
        import_bandit()
    elif choix == '2':
        import_pylint()
    elif choix == '3':
        import_toutes_regles()
    elif choix == '4':
        import_alertes_erreurs()

def import_bandit():
    """Importe les règles Bandit"""
    print("\n📥 Import des règles Bandit...")
    try:
        from flaskcode.rule_validator import process_import
        
        # Charger le fichier Bandit
        with open('sources_json/security_rules_bandit.json', 'r', encoding='utf-8') as f:
            bandit_data = json.load(f)
        
        # Charger les règles existantes
        existing_data = {'rules': charger_regles_securite()}
        
        # Importer
        result = process_import(bandit_data, existing_data, 'security', 'merge')
        
        if result['success']:
            # Sauvegarder
            sauvegarder_regles_securite(result['data']['rules'])
            print(f"✓ {result['message']}")
            print(f"  Total: {result['stats']['total']} règles")
        else:
            print(f"✗ Échec: {result['message']}")
    except FileNotFoundError:
        print("✗ Fichier sources_json/security_rules_bandit.json non trouvé")
    except Exception as e:
        print(f"✗ Erreur: {str(e)}")

def import_pylint():
    """Importe les patterns Pylint"""
    print("\n📥 Import des patterns Pylint...")
    try:
        from flaskcode.rule_validator import process_import
        
        # Charger le fichier Pylint
        with open('sources_json/analysis_patterns_pylint.json', 'r', encoding='utf-8') as f:
            pylint_data = json.load(f)
        
        # Charger les patterns existants
        existing_data = {'patterns': charger_patterns_analyse()}
        
        # Importer
        result = process_import(pylint_data, existing_data, 'analysis', 'merge')
        
        if result['success']:
            # Sauvegarder
            sauvegarder_patterns_analyse(result['data']['patterns'])
            print(f"✓ {result['message']}")
            print(f"  Total: {result['stats']['total']} patterns")
        else:
            print(f"✗ Échec: {result['message']}")
    except FileNotFoundError:
        print("✗ Fichier sources_json/analysis_patterns_pylint.json non trouvé")
    except Exception as e:
        print(f"✗ Erreur: {str(e)}")

def import_toutes_regles():
    """Importe toutes les règles de base"""
    print("\n📥 Import de toutes les règles de base...")
    try:
        os.system('python import_all_rules.py')
    except Exception as e:
        print(f"✗ Erreur: {str(e)}")

def import_alertes_erreurs():
    """Importe les alertes et erreurs"""
    print("\n📥 Import des alertes et erreurs...")
    try:
        os.system('python import_alertes_erreurs.py')
    except Exception as e:
        print(f"✗ Erreur: {str(e)}")

def menu_sources():
    """Menu de gestion des sources"""
    while True:
        print("\n🌐 GÉRER LES SOURCES")
        print("=" * 70)
        
        sources = charger_sources()
        
        if sources:
            for i, source in enumerate(sources, 1):
                status = "✓" if source.get('enabled', True) else "✗"
                print(f"{i}. [{status}] {source['name']} ({source['type']})")
        else:
            print("Aucune source configurée")
        
        print()
        print("a. Ajouter une source")
        print("d. Supprimer une source")
        print("e. Activer/Désactiver une source")
        print("r. Retour")
        print()
        
        choix = input("Votre choix: ").strip().lower()
        
        if choix == 'a':
            ajouter_source()
        elif choix == 'd':
            supprimer_source()
        elif choix == 'e':
            toggle_source()
        elif choix == 'r':
            break

def ajouter_source():
    """Ajoute une nouvelle source"""
    print("\n➕ AJOUTER UNE SOURCE")
    print("=" * 70)
    
    name = input("Nom de la source: ").strip()
    if not name:
        print("✗ Nom requis")
        return
    
    print("Type: 1=security, 2=analysis")
    type_choice = input("Type: ").strip()
    source_type = 'security' if type_choice == '1' else 'analysis'
    
    url = input("URL (optionnel): ").strip()
    description = input("Description: ").strip()
    
    nouvelle_source = {
        'name': name,
        'type': source_type,
        'url': url if url else '',
        'description': description if description else '',
        'enabled': True
    }
    
    sources = charger_sources()
    sources.append(nouvelle_source)
    sauvegarder_sources(sources)
    
    print(f"✓ Source '{name}' ajoutée")

def supprimer_source():
    """Supprime une source"""
    sources = charger_sources()
    if not sources:
        print("✗ Aucune source à supprimer")
        return
    
    try:
        index = int(input("Numéro de la source à supprimer: ")) - 1
        if 0 <= index < len(sources):
            source = sources.pop(index)
            sauvegarder_sources(sources)
            print(f"✓ Source '{source['name']}' supprimée")
        else:
            print("✗ Numéro invalide")
    except ValueError:
        print("✗ Numéro invalide")

def toggle_source():
    """Active/Désactive une source"""
    sources = charger_sources()
    if not sources:
        print("✗ Aucune source disponible")
        return
    
    try:
        index = int(input("Numéro de la source: ")) - 1
        if 0 <= index < len(sources):
            sources[index]['enabled'] = not sources[index].get('enabled', True)
            sauvegarder_sources(sources)
            status = "activée" if sources[index]['enabled'] else "désactivée"
            print(f"✓ Source '{sources[index]['name']}' {status}")
        else:
            print("✗ Numéro invalide")
    except ValueError:
        print("✗ Numéro invalide")

def menu_suppression():
    """Menu de suppression"""
    print("\n🗑️  SUPPRIMER DES RÈGLES")
    print("=" * 70)
    print("1. Supprimer une règle de sécurité par ID")
    print("2. Supprimer un pattern d'analyse par ID")
    print("3. Supprimer toutes les règles de sécurité")
    print("4. Supprimer tous les patterns d'analyse")
    print("5. Retour")
    print()
    
    choix = input("Votre choix: ").strip()
    
    if choix == '1':
        supprimer_regle_par_id()
    elif choix == '2':
        supprimer_pattern_par_id()
    elif choix == '3':
        if input("Confirmer la suppression de TOUTES les règles? (oui/non): ").lower() == 'oui':
            sauvegarder_regles_securite([])
            print("✓ Toutes les règles supprimées")
    elif choix == '4':
        if input("Confirmer la suppression de TOUS les patterns? (oui/non): ").lower() == 'oui':
            sauvegarder_patterns_analyse([])
            print("✓ Tous les patterns supprimés")

def supprimer_regle_par_id():
    """Supprime une règle par ID"""
    rule_id = input("ID de la règle à supprimer: ").strip().upper()
    rules = charger_regles_securite()
    
    initial_count = len(rules)
    rules = [r for r in rules if r.get('id') != rule_id]
    
    if len(rules) < initial_count:
        sauvegarder_regles_securite(rules)
        print(f"✓ Règle {rule_id} supprimée")
    else:
        print(f"✗ Règle {rule_id} non trouvée")

def supprimer_pattern_par_id():
    """Supprime un pattern par ID"""
    pattern_id = input("ID du pattern à supprimer: ").strip().upper()
    patterns = charger_patterns_analyse()
    
    initial_count = len(patterns)
    patterns = [p for p in patterns if p.get('id') != pattern_id]
    
    if len(patterns) < initial_count:
        sauvegarder_patterns_analyse(patterns)
        print(f"✓ Pattern {pattern_id} supprimé")
    else:
        print(f"✗ Pattern {pattern_id} non trouvé")

def reinitialiser_tout():
    """Réinitialise tout"""
    print("\n🔄 RÉINITIALISER TOUT")
    print("=" * 70)
    print("Cela va:")
    print("  - Supprimer toutes les règles de sécurité")
    print("  - Supprimer tous les patterns d'analyse")
    print("  - Réimporter les règles de base")
    print()
    
    if input("Confirmer? (oui/non): ").lower() == 'oui':
        print("\n🔄 Réinitialisation en cours...")
        try:
            os.system('python import_all_rules.py')
            print("✓ Réinitialisation terminée")
        except Exception as e:
            print(f"✗ Erreur: {str(e)}")

def main():
    """Fonction principale"""
    while True:
        afficher_menu_principal()
        choix = input("Votre choix: ").strip()
        
        if choix == '1':
            afficher_etat()
            input("\nAppuyez sur Entrée pour continuer...")
        elif choix == '2':
            menu_import()
        elif choix == '3':
            menu_sources()
        elif choix == '4':
            menu_suppression()
        elif choix == '5':
            reinitialiser_tout()
        elif choix == '6':
            print("\n👋 Au revoir!")
            break
        else:
            print("✗ Choix invalide")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Au revoir!")
        sys.exit(0)

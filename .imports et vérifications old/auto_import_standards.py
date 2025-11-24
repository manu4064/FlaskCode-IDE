#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Auto-Import des Standards de Sécurité
Lance automatiquement l'import des règles au démarrage
"""

import os
import sys
import json
from datetime import datetime, timedelta

def verifier_besoin_import():
    """Vérifie si un import est nécessaire"""
    
    rules_file = os.path.join('flaskcode', 'security_rules.json')
    
    # Si le fichier n'existe pas, import nécessaire
    if not os.path.exists(rules_file):
        return True, "Fichier de règles inexistant"
    
    # Vérifier la date de dernière mise à jour
    try:
        with open(rules_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            last_updated = data.get('last_updated')
            
            if not last_updated:
                return True, "Pas de date de mise à jour"
            
            # Convertir la date
            last_date = datetime.fromisoformat(last_updated)
            now = datetime.now()
            
            # Si plus de 7 jours, mettre à jour
            if (now - last_date) > timedelta(days=7):
                return True, f"Dernière mise à jour: {last_date.strftime('%Y-%m-%d')}"
            
            # Vérifier le nombre de règles
            rules_count = len(data.get('rules', []))
            if rules_count < 70:  # Moins de 70 règles = import incomplet
                return True, f"Seulement {rules_count} règles (attendu: 76+)"
            
            return False, f"{rules_count} règles à jour"
            
    except Exception as e:
        return True, f"Erreur de lecture: {e}"

def lancer_import_auto():
    """Lance l'import automatique si nécessaire"""
    
    print("🔍 Vérification des règles de sécurité...")
    
    besoin_import, raison = verifier_besoin_import()
    
    if besoin_import:
        print(f"📥 Import nécessaire: {raison}")
        print("🚀 Lancement de l'import automatique...")
        print()
        
        # Importer le module
        try:
            import import_standards_securite
            import_standards_securite.importer_toutes_les_regles()
            return True
        except Exception as e:
            print(f"❌ Erreur lors de l'import: {e}")
            return False
    else:
        print(f"✅ Règles à jour: {raison}")
        return True

if __name__ == '__main__':
    success = lancer_import_auto()
    sys.exit(0 if success else 1)

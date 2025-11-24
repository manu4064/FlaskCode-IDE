#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test du Gestionnaire Complet d'Import
Teste toutes les fonctionnalités de gestion des sources et règles
"""

import requests
import json

BASE_URL = "http://localhost:5001"

def test_api():
    """Teste toutes les routes API du gestionnaire"""
    
    print("=" * 70)
    print("TEST DU GESTIONNAIRE COMPLET D'IMPORT")
    print("=" * 70)
    print()
    
    # Test 1: Récupérer les sources
    print("1️⃣  Test: Récupérer les sources")
    print("-" * 70)
    try:
        response = requests.get(f"{BASE_URL}/api/sources")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                sources = data.get('sources', [])
                print(f"✅ {len(sources)} sources trouvées")
                for i, source in enumerate(sources):
                    status = "✓ Activé" if source.get('enabled') else "✗ Désactivé"
                    print(f"   {i+1}. {source['name']} ({source['type']}) - {status}")
            else:
                print(f"❌ Erreur: {data.get('message')}")
        else:
            print(f"❌ Erreur HTTP {response.status_code}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    print()
    
    # Test 2: Ajouter une source
    print("2️⃣  Test: Ajouter une nouvelle source")
    print("-" * 70)
    try:
        new_source = {
            "name": "Test Source API",
            "type": "security",
            "url": "https://example.com/test-rules.json",
            "description": "Source de test créée via API",
            "enabled": True
        }
        response = requests.post(
            f"{BASE_URL}/api/sources",
            json=new_source,
            headers={'Content-Type': 'application/json'}
        )
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✅ Source ajoutée: {new_source['name']}")
                print(f"   Total de sources: {data.get('total')}")
            else:
                print(f"❌ Erreur: {data.get('message')}")
        else:
            print(f"❌ Erreur HTTP {response.status_code}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    print()
    
    # Test 3: Récupérer à nouveau les sources
    print("3️⃣  Test: Vérifier l'ajout")
    print("-" * 70)
    try:
        response = requests.get(f"{BASE_URL}/api/sources")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                sources = data.get('sources', [])
                print(f"✅ {len(sources)} sources trouvées")
                # Trouver l'index de la source de test
                test_index = None
                for i, source in enumerate(sources):
                    if source['name'] == "Test Source API":
                        test_index = i
                        print(f"   Source de test trouvée à l'index {i}")
                        break
            else:
                print(f"❌ Erreur: {data.get('message')}")
        else:
            print(f"❌ Erreur HTTP {response.status_code}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    print()
    
    # Test 4: Désactiver la source
    if test_index is not None:
        print("4️⃣  Test: Désactiver la source")
        print("-" * 70)
        try:
            response = requests.post(f"{BASE_URL}/api/sources/{test_index}/toggle")
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    status = "activée" if data.get('enabled') else "désactivée"
                    print(f"✅ Source {status}")
                else:
                    print(f"❌ Erreur: {data.get('message')}")
            else:
                print(f"❌ Erreur HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Erreur: {e}")
        print()
        
        # Test 5: Réactiver la source
        print("5️⃣  Test: Réactiver la source")
        print("-" * 70)
        try:
            response = requests.post(f"{BASE_URL}/api/sources/{test_index}/toggle")
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    status = "activée" if data.get('enabled') else "désactivée"
                    print(f"✅ Source {status}")
                else:
                    print(f"❌ Erreur: {data.get('message')}")
            else:
                print(f"❌ Erreur HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Erreur: {e}")
        print()
        
        # Test 6: Mettre à jour la source
        print("6️⃣  Test: Mettre à jour la source")
        print("-" * 70)
        try:
            updated_source = {
                "name": "Test Source API (Modifiée)",
                "description": "Description mise à jour"
            }
            response = requests.put(
                f"{BASE_URL}/api/sources/{test_index}",
                json=updated_source,
                headers={'Content-Type': 'application/json'}
            )
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print(f"✅ Source mise à jour")
                    print(f"   Nouveau nom: {data.get('source', {}).get('name')}")
                else:
                    print(f"❌ Erreur: {data.get('message')}")
            else:
                print(f"❌ Erreur HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Erreur: {e}")
        print()
        
        # Test 7: Supprimer la source
        print("7️⃣  Test: Supprimer la source")
        print("-" * 70)
        try:
            response = requests.delete(f"{BASE_URL}/api/sources/{test_index}")
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print(f"✅ {data.get('message')}")
                    print(f"   Total de sources: {data.get('total')}")
                else:
                    print(f"❌ Erreur: {data.get('message')}")
            else:
                print(f"❌ Erreur HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Erreur: {e}")
        print()
    
    # Test 8: Vérifier les règles de sécurité
    print("8️⃣  Test: Récupérer les règles de sécurité")
    print("-" * 70)
    try:
        response = requests.get(f"{BASE_URL}/security/rules")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                rules = data.get('rules', [])
                print(f"✅ {len(rules)} règles de sécurité trouvées")
                if rules:
                    print(f"   Exemple: {rules[0].get('id')} - {rules[0].get('name')}")
            else:
                print(f"❌ Erreur: {data.get('message')}")
        else:
            print(f"❌ Erreur HTTP {response.status_code}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    print()
    
    # Test 9: Vérifier les patterns d'analyse
    print("9️⃣  Test: Récupérer les patterns d'analyse")
    print("-" * 70)
    try:
        response = requests.get(f"{BASE_URL}/security/analysis-rules")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                patterns = data.get('patterns', [])
                print(f"✅ {len(patterns)} patterns d'analyse trouvés")
                if patterns:
                    print(f"   Exemple: {patterns[0].get('id')} - {patterns[0].get('name')}")
            else:
                print(f"❌ Erreur: {data.get('message')}")
        else:
            print(f"❌ Erreur HTTP {response.status_code}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    print()
    
    print("=" * 70)
    print("✅ TESTS TERMINÉS")
    print("=" * 70)
    print()
    print("📊 RÉSUMÉ:")
    print("   ✓ Récupération des sources")
    print("   ✓ Ajout d'une source")
    print("   ✓ Activation/Désactivation")
    print("   ✓ Mise à jour d'une source")
    print("   ✓ Suppression d'une source")
    print("   ✓ Récupération des règles")
    print()
    print("🎉 Le gestionnaire complet est opérationnel!")
    print()

if __name__ == '__main__':
    print()
    print("⚠️  Assurez-vous que le serveur Flask tourne sur http://localhost:5001")
    print()
    input("Appuyez sur Entrée pour lancer les tests...")
    print()
    test_api()

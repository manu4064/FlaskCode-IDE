#!/usr/bin/env python3
"""
Script d'import standardisé depuis des sources JSON
Supporte les fichiers locaux et les URLs distantes
"""

import json
import os
from pathlib import Path
import http.server
import socketserver
import threading
import time

# Sources locales disponibles
SOURCES_LOCALES = {
    "security": [
        {
            "name": "Bandit Security Rules",
            "file": "sources_json/security_rules_bandit.json",
            "description": "Règles de sécurité de Bandit (analyseur Python)"
        }
    ],
    "analysis": [
        {
            "name": "Pylint Analysis Patterns",
            "file": "sources_json/analysis_patterns_pylint.json",
            "description": "Patterns d'analyse de Pylint"
        }
    ]
}

def charger_fichier_local(filepath):
    """Charge un fichier JSON local"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"✗ Erreur lors du chargement de {filepath}: {str(e)}")
        return None

def importer_sources_locales():
    """Importe toutes les sources locales disponibles"""
    
    # Charger les règles existantes
    security_file = Path("flaskcode/security_rules.json")
    analysis_file = Path("flaskcode/analysis_rules.json")
    
    if security_file.exists():
        with open(security_file, 'r', encoding='utf-8') as f:
            security_data = json.load(f)
            existing_security = security_data.get('rules', [])
    else:
        existing_security = []
    
    if analysis_file.exists():
        with open(analysis_file, 'r', encoding='utf-8') as f:
            analysis_data = json.load(f)
            existing_analysis = analysis_data.get('patterns', [])
    else:
        existing_analysis = []
    
    # Importer les règles de sécurité
    security_imported = 0
    for source in SOURCES_LOCALES["security"]:
        print(f"\n📥 Import: {source['name']}")
        print(f"   {source['description']}")
        
        data = charger_fichier_local(source['file'])
        if data and 'rules' in data:
            new_rules = data['rules']
            # Éviter les doublons par ID
            existing_ids = {r.get('id') for r in existing_security}
            for rule in new_rules:
                if rule.get('id') not in existing_ids:
                    existing_security.append(rule)
                    security_imported += 1
            print(f"   ✓ {len(new_rules)} règles trouvées, {security_imported} nouvelles importées")
    
    # Importer les patterns d'analyse
    analysis_imported = 0
    for source in SOURCES_LOCALES["analysis"]:
        print(f"\n📥 Import: {source['name']}")
        print(f"   {source['description']}")
        
        data = charger_fichier_local(source['file'])
        if data and 'patterns' in data:
            new_patterns = data['patterns']
            # Éviter les doublons par ID
            existing_ids = {p.get('id') for p in existing_analysis}
            for pattern in new_patterns:
                if pattern.get('id') not in existing_ids:
                    existing_analysis.append(pattern)
                    analysis_imported += 1
            print(f"   ✓ {len(new_patterns)} patterns trouvés, {analysis_imported} nouveaux importés")
    
    # Sauvegarder les règles combinées
    with open(security_file, 'w', encoding='utf-8') as f:
        json.dump({
            'rules': existing_security,
            'total': len(existing_security),
            'last_import': time.strftime('%Y-%m-%d %H:%M:%S')
        }, f, indent=2, ensure_ascii=False)
    
    with open(analysis_file, 'w', encoding='utf-8') as f:
        json.dump({
            'patterns': existing_analysis,
            'total': len(existing_analysis),
            'last_import': time.strftime('%Y-%m-%d %H:%M:%S')
        }, f, indent=2, ensure_ascii=False)
    
    return {
        'security_total': len(existing_security),
        'security_imported': security_imported,
        'analysis_total': len(existing_analysis),
        'analysis_imported': analysis_imported
    }

def demarrer_serveur_http(port=8888):
    """Démarre un serveur HTTP local pour servir les fichiers JSON"""
    
    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            pass  # Désactiver les logs
    
    try:
        with socketserver.TCPServer(("", port), Handler) as httpd:
            print(f"\n🌐 Serveur HTTP démarré sur http://localhost:{port}")
            print(f"   Les fichiers JSON sont accessibles via:")
            print(f"   - http://localhost:{port}/sources_json/security_rules_bandit.json")
            print(f"   - http://localhost:{port}/sources_json/analysis_patterns_pylint.json")
            print(f"\n   Utilisez ces URLs dans l'interface web pour tester l'import!")
            print(f"   Appuyez sur Ctrl+C pour arrêter le serveur\n")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n✓ Serveur HTTP arrêté")
    except OSError as e:
        print(f"\n✗ Erreur: Le port {port} est déjà utilisé")
        print(f"   Essayez avec un autre port ou arrêtez le processus utilisant ce port")

def main():
    """Fonction principale"""
    import sys
    
    print("=" * 70)
    print("Import Standardisé depuis Sources JSON")
    print("=" * 70)
    
    if len(sys.argv) > 1 and sys.argv[1] == "--server":
        # Mode serveur HTTP
        port = int(sys.argv[2]) if len(sys.argv) > 2 else 8888
        demarrer_serveur_http(port)
        return 0
    
    # Mode import local
    print("\n📦 Import depuis les sources locales...")
    
    try:
        result = importer_sources_locales()
        
        print("\n" + "=" * 70)
        print("✅ Import terminé avec succès!")
        print("=" * 70)
        
        print(f"\n📊 Règles de sécurité:")
        print(f"   Total: {result['security_total']} règles")
        print(f"   Nouvelles: {result['security_imported']} règles importées")
        
        print(f"\n📊 Patterns d'analyse:")
        print(f"   Total: {result['analysis_total']} patterns")
        print(f"   Nouveaux: {result['analysis_imported']} patterns importés")
        
        print(f"\n📁 Fichiers mis à jour:")
        print(f"   - flaskcode/security_rules.json")
        print(f"   - flaskcode/analysis_rules.json")
        
        print(f"\n🌐 Pour tester l'import depuis URL:")
        print(f"   1. Lancez: python import_depuis_sources.py --server")
        print(f"   2. Accédez à: http://localhost:5001/security-manager")
        print(f"   3. Utilisez l'URL: http://localhost:8888/sources_json/...")
        
        print(f"\n🔄 Rechargez http://localhost:5001/security-manager")
        
        return 0
        
    except Exception as e:
        print(f"\n✗ Erreur: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit(main())

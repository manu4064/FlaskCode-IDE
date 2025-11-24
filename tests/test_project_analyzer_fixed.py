#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test du ProjectAnalyzer avec configuration de sécurité
"""

import json
import sys
import os
import io

# Fix encoding for Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flaskcode.project_analyzer import ProjectAnalyzer

def test_project_analyzer_with_config():
    """Test le ProjectAnalyzer avec la configuration"""

    print("=" * 80)
    print("TEST DU PROJECT ANALYZER AVEC CONFIGURATION")
    print("=" * 80)

    # Créer un dossier de test temporaire
    test_dir = 'test_project_temp'
    os.makedirs(test_dir, exist_ok=True)

    # Créer un fichier de test
    test_file = os.path.join(test_dir, 'test.py')
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write("""
import os
import pickle
import hashlib
import random

# CRITICAL: SQL Injection
query = "SELECT * FROM users WHERE id = " + user_input

# CRITICAL: Command Injection
os.system("ls " + user_input)

# HIGH: Hardcoded password
password = "admin123"

# HIGH: Weak cryptography
hash = hashlib.md5(data).hexdigest()

# MEDIUM: Insecure Random
token = random.randint(1000, 9999)

# LOW: Try except pass
try:
    risky_operation()
except:
    pass

# LOW: Assert used
assert value is not None
""")

    try:
        # Créer l'analyseur avec configuration
        config = {
            'security': {'enabled': True},
            'errors': {'enabled': True}
        }
        analyzer = ProjectAnalyzer(test_dir, config=config)

        # Analyser le projet
        result = analyzer.analyze_project()

        print(f"\n✅ Analyse réussie: {result['success']}")
        print(f"\n📁 Projet: {result['project_path']}")
        print(f"   Fichiers analysés: {result['files_analyzed']}")

        # Afficher les statistiques de sécurité
        if 'stats' in result:
            stats = result['stats']
            print(f"\n📊 STATISTIQUES DE SÉCURITÉ:")
            print(f"   🔴 Critical: {stats.get('critical', 0)}")
            print(f"   🟠 High:     {stats.get('high', 0)}")
            print(f"   🟡 Medium:   {stats.get('medium', 0)}")
            print(f"   🟢 Low:      {stats.get('low', 0)}")
            print(f"   📈 Total:    {stats.get('total', 0)}")
        else:
            print(f"\n⚠️  Pas de statistiques par niveau")
            print(f"   Total security issues: {result.get('total_security_issues', 0)}")

        # Vérifier que tous les niveaux sont présents
        print(f"\n🔍 VÉRIFICATION DES NIVEAUX:")
        all_present = True
        if 'stats' in result:
            for severity in ['critical', 'high', 'medium']:
                count = result['stats'].get(severity, 0)
                status = "✅" if count > 0 else "⚪"
                print(f"   {status} {severity.upper()}: {count} problèmes")
                if count == 0:
                    all_present = False

        # Afficher quelques problèmes
        if result.get('security_issues'):
            print(f"\n📋 EXEMPLES DE PROBLÈMES:")
            for issue in result['security_issues'][:5]:
                print(f"   • [{issue.get('severity', 'unknown').upper()}] Ligne {issue.get('line')}: {issue.get('rule_name')}")

        print("\n" + "=" * 80)

        assert all_present

    finally:
        # Nettoyer
        import shutil
        if os.path.exists(test_dir):
            shutil.rmtree(test_dir)


def test_json_serialization():
    """Test la sérialisation JSON du résultat"""

    print("\n" + "=" * 80)
    print("TEST DE SÉRIALISATION JSON")
    print("=" * 80)

    # Créer un dossier de test temporaire
    test_dir = 'test_project_temp2'
    os.makedirs(test_dir, exist_ok=True)

    # Créer un fichier de test
    test_file = os.path.join(test_dir, 'test.py')
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write('import os\npassword = "admin123"')

    try:
        analyzer = ProjectAnalyzer(test_dir)
        result = analyzer.analyze_project()

        # Tenter de sérialiser en JSON
        try:
            json_str = json.dumps(result, indent=2, ensure_ascii=False)
            print(f"\n✅ Sérialisation JSON réussie")
            print(f"   Taille: {len(json_str)} caractères")

            # Vérifier les champs clés
            data = json.loads(json_str)
            print(f"\n🔍 Champs présents:")
            assert data.get('success')
            assert 'stats' in data
            assert 'summary' in data

        except Exception as e:
            print(f"\n❌ Erreur de sérialisation: {e}")
            assert False

    finally:
        # Nettoyer
        import shutil
        if os.path.exists(test_dir):
            shutil.rmtree(test_dir)


if __name__ == '__main__':
    print("\n🔍 DÉMARRAGE DES TESTS\n")

    # Test 1: Analyse avec configuration
    test_project_analyzer_with_config()

    # Test 2: Sérialisation JSON
    test_json_serialization()

    print("\n" + "=" * 80)
    print("✅ TOUS LES TESTS SONT PASSÉS!")
    print("=" * 80 + "\n")

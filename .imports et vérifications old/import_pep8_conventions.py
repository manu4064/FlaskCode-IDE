#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Import des Règles PEP8 et Conventions de Nommage
Règles de style, qualité de code et conventions Python
"""

import json
import os
from datetime import datetime

def generer_regles_pep8():
    """Génère les règles PEP8 (Python Enhancement Proposal 8)"""
    
    pep8_rules = [
        # PEP 8 - Naming Conventions
        {
            "id": "PEP8-N001",
            "name": "Class Names (CapWords)",
            "severity": "low",
            "pattern": r"class\s+[a-z_][a-z0-9_]*\s*[\(:]",
            "description": "Les noms de classe doivent utiliser CapWords (PascalCase)",
            "recommendation": "Utilisez CapWords: class MyClass au lieu de class my_class",
            "category": "naming",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Naming Conventions"
        },
        {
            "id": "PEP8-N002",
            "name": "Function Names (snake_case)",
            "severity": "low",
            "pattern": r"def\s+[A-Z][a-zA-Z0-9]*\s*\(",
            "description": "Les noms de fonction doivent utiliser snake_case",
            "recommendation": "Utilisez snake_case: def my_function au lieu de def MyFunction",
            "category": "naming",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Naming Conventions"
        },
        {
            "id": "PEP8-N003",
            "name": "Constant Names (UPPER_CASE)",
            "severity": "low",
            "pattern": r"^[a-z][a-z0-9_]*\s*=\s*['\"].*['\"]$",
            "description": "Les constantes doivent être en UPPER_CASE",
            "recommendation": "Utilisez UPPER_CASE: MAX_SIZE au lieu de max_size pour les constantes",
            "category": "naming",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Naming Conventions"
        },
        {
            "id": "PEP8-N004",
            "name": "Module Names (lowercase)",
            "severity": "low",
            "pattern": r"import\s+[A-Z][a-zA-Z0-9]*",
            "description": "Les noms de module doivent être en minuscules",
            "recommendation": "Utilisez des minuscules: import mymodule au lieu de import MyModule",
            "category": "naming",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Naming Conventions"
        },
        {
            "id": "PEP8-N005",
            "name": "Private Names (leading underscore)",
            "severity": "low",
            "pattern": r"(def|class)\s+[a-z][a-z0-9_]*(?<!_)\s*[\(:]",
            "description": "Les méthodes/attributs privés doivent commencer par _",
            "recommendation": "Utilisez _private_method pour les méthodes privées",
            "category": "naming",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Naming Conventions"
        },
        
        # PEP 8 - Code Layout
        {
            "id": "PEP8-L001",
            "name": "Line Too Long",
            "severity": "low",
            "pattern": r"^.{80,}$",
            "description": "Les lignes ne doivent pas dépasser 79 caractères",
            "recommendation": "Limitez les lignes à 79 caractères (ou 99 pour le code)",
            "category": "layout",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Maximum Line Length"
        },
        {
            "id": "PEP8-L002",
            "name": "Multiple Statements on One Line",
            "severity": "low",
            "pattern": r";\s*\w+",
            "description": "Évitez plusieurs instructions sur une même ligne",
            "recommendation": "Placez chaque instruction sur une ligne séparée",
            "category": "layout",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Other Recommendations"
        },
        {
            "id": "PEP8-L003",
            "name": "Trailing Whitespace",
            "severity": "low",
            "pattern": r"\s+$",
            "description": "Espaces en fin de ligne",
            "recommendation": "Supprimez les espaces en fin de ligne",
            "category": "layout",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Whitespace"
        },
        {
            "id": "PEP8-L004",
            "name": "Missing Blank Lines",
            "severity": "low",
            "pattern": r"(def|class)\s+\w+.*\n(def|class)",
            "description": "Manque de lignes vides entre les définitions",
            "recommendation": "Ajoutez 2 lignes vides avant les classes et fonctions de niveau module",
            "category": "layout",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Blank Lines"
        },
        
        # PEP 8 - Imports
        {
            "id": "PEP8-I001",
            "name": "Multiple Imports on One Line",
            "severity": "low",
            "pattern": r"import\s+\w+\s*,\s*\w+",
            "description": "Imports multiples sur une ligne",
            "recommendation": "Placez chaque import sur une ligne séparée",
            "category": "imports",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Imports"
        },
        {
            "id": "PEP8-I002",
            "name": "Wildcard Import",
            "severity": "medium",
            "pattern": r"from\s+\w+\s+import\s+\*",
            "description": "Import avec wildcard (*)",
            "recommendation": "Importez explicitement les noms nécessaires",
            "category": "imports",
            "quality": "maintainability",
            "standard": "PEP8",
            "source": "PEP 8 - Imports"
        },
        {
            "id": "PEP8-I003",
            "name": "Import Order",
            "severity": "low",
            "pattern": r"from\s+\.\w+\s+import.*\nimport\s+\w+",
            "description": "Ordre des imports incorrect",
            "recommendation": "Ordre: stdlib, third-party, local (séparés par une ligne vide)",
            "category": "imports",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Imports"
        },
        
        # PEP 8 - Comments
        {
            "id": "PEP8-C001",
            "name": "Inline Comment Spacing",
            "severity": "low",
            "pattern": r"\S#",
            "description": "Manque d'espace avant le commentaire inline",
            "recommendation": "Ajoutez au moins 2 espaces avant # pour les commentaires inline",
            "category": "comments",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Comments"
        },
        {
            "id": "PEP8-C002",
            "name": "Block Comment Format",
            "severity": "low",
            "pattern": r"^#[^ ]",
            "description": "Format de commentaire bloc incorrect",
            "recommendation": "Ajoutez un espace après # dans les commentaires",
            "category": "comments",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Comments"
        },
        
        # PEP 8 - Whitespace
        {
            "id": "PEP8-W001",
            "name": "Whitespace Before Punctuation",
            "severity": "low",
            "pattern": r"\s+[,;:]",
            "description": "Espace avant la ponctuation",
            "recommendation": "Pas d'espace avant , ; :",
            "category": "whitespace",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Whitespace"
        },
        {
            "id": "PEP8-W002",
            "name": "Missing Whitespace After Comma",
            "severity": "low",
            "pattern": r",[^\s\n]",
            "description": "Manque d'espace après la virgule",
            "recommendation": "Ajoutez un espace après les virgules",
            "category": "whitespace",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Whitespace"
        },
        {
            "id": "PEP8-W003",
            "name": "Whitespace Around Operators",
            "severity": "low",
            "pattern": r"\w+[+\-*/]=\w+",
            "description": "Manque d'espace autour des opérateurs",
            "recommendation": "Ajoutez des espaces autour des opérateurs: a = b + c",
            "category": "whitespace",
            "quality": "style",
            "standard": "PEP8",
            "source": "PEP 8 - Whitespace"
        }
    ]
    
    return pep8_rules

def generer_regles_pep257():
    """Génère les règles PEP257 (Docstring Conventions)"""
    
    pep257_rules = [
        {
            "id": "PEP257-D001",
            "name": "Missing Docstring",
            "severity": "low",
            "pattern": r"(def|class)\s+\w+.*:\s*\n\s*(?![\"\'])",
            "description": "Docstring manquante",
            "recommendation": "Ajoutez une docstring pour documenter la fonction/classe",
            "category": "documentation",
            "quality": "documentation",
            "standard": "PEP257",
            "source": "PEP 257 - Docstring Conventions"
        },
        {
            "id": "PEP257-D002",
            "name": "One-line Docstring Format",
            "severity": "low",
            "pattern": r'"""[^"]*\n',
            "description": "Format de docstring une ligne incorrect",
            "recommendation": "Les docstrings d'une ligne doivent être sur une seule ligne",
            "category": "documentation",
            "quality": "documentation",
            "standard": "PEP257",
            "source": "PEP 257 - One-line Docstrings"
        },
        {
            "id": "PEP257-D003",
            "name": "Multi-line Docstring Format",
            "severity": "low",
            "pattern": r'""".+"""',
            "description": "Format de docstring multi-lignes incorrect",
            "recommendation": "Les docstrings multi-lignes doivent avoir un résumé sur la première ligne",
            "category": "documentation",
            "quality": "documentation",
            "standard": "PEP257",
            "source": "PEP 257 - Multi-line Docstrings"
        }
    ]
    
    return pep257_rules

def generer_regles_qualite_code():
    """Génère des règles de qualité de code"""
    
    quality_rules = [
        # Complexité
        {
            "id": "QUALITY-C001",
            "name": "Too Many Arguments",
            "severity": "medium",
            "pattern": r"def\s+\w+\([^)]*,\s*[^)]*,\s*[^)]*,\s*[^)]*,\s*[^)]*,\s*[^)]*\)",
            "description": "Trop d'arguments dans la fonction (>5)",
            "recommendation": "Limitez le nombre d'arguments ou utilisez un objet de configuration",
            "category": "complexity",
            "quality": "maintainability",
            "standard": "Best Practices",
            "source": "Code Quality"
        },
        {
            "id": "QUALITY-C002",
            "name": "Deep Nesting",
            "severity": "medium",
            "pattern": r"^\s{16,}",
            "description": "Imbrication trop profonde (>4 niveaux)",
            "recommendation": "Réduisez la complexité en extrayant des fonctions",
            "category": "complexity",
            "quality": "maintainability",
            "standard": "Best Practices",
            "source": "Code Quality"
        },
        {
            "id": "QUALITY-C003",
            "name": "Long Function",
            "severity": "low",
            "pattern": r"def\s+\w+.*:(?:\n(?!\n\s*def|\n\s*class).){50,}",
            "description": "Fonction trop longue (>50 lignes)",
            "recommendation": "Divisez en fonctions plus petites et spécialisées",
            "category": "complexity",
            "quality": "maintainability",
            "standard": "Best Practices",
            "source": "Code Quality"
        },
        
        # Lisibilité
        {
            "id": "QUALITY-R001",
            "name": "Magic Numbers",
            "severity": "low",
            "pattern": r"[^=\s]\s*[+\-*/]\s*\d{2,}",
            "description": "Nombre magique (constante non nommée)",
            "recommendation": "Utilisez des constantes nommées pour les valeurs littérales",
            "category": "readability",
            "quality": "maintainability",
            "standard": "Best Practices",
            "source": "Code Quality"
        },
        {
            "id": "QUALITY-R002",
            "name": "Single Letter Variable",
            "severity": "low",
            "pattern": r"^\s*[a-z]\s*=",
            "description": "Variable d'une seule lettre (sauf i, j, k dans les boucles)",
            "recommendation": "Utilisez des noms de variables descriptifs",
            "category": "readability",
            "quality": "maintainability",
            "standard": "Best Practices",
            "source": "Code Quality"
        },
        {
            "id": "QUALITY-R003",
            "name": "Unclear Variable Name",
            "severity": "low",
            "pattern": r"(tmp|temp|data|info|obj)\d*\s*=",
            "description": "Nom de variable peu clair (tmp, temp, data)",
            "recommendation": "Utilisez des noms descriptifs qui expliquent le contenu",
            "category": "readability",
            "quality": "maintainability",
            "standard": "Best Practices",
            "source": "Code Quality"
        },
        
        # Bonnes pratiques
        {
            "id": "QUALITY-B001",
            "name": "Mutable Default Argument",
            "severity": "high",
            "pattern": r"def\s+\w+\([^)]*=\s*(\[\]|\{\})",
            "description": "Argument par défaut mutable (liste ou dict)",
            "recommendation": "Utilisez None comme défaut et créez l'objet dans la fonction",
            "category": "best_practices",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Code Quality"
        },
        {
            "id": "QUALITY-B002",
            "name": "Bare Except",
            "severity": "medium",
            "pattern": r"except\s*:",
            "description": "Clause except sans type d'exception",
            "recommendation": "Spécifiez le type d'exception à capturer",
            "category": "best_practices",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Code Quality"
        },
        {
            "id": "QUALITY-B003",
            "name": "Assert in Production",
            "severity": "medium",
            "pattern": r"^\s*assert\s+",
            "description": "Utilisation d'assert (désactivé avec -O)",
            "recommendation": "Utilisez des exceptions explicites pour la validation",
            "category": "best_practices",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Code Quality"
        },
        {
            "id": "QUALITY-B004",
            "name": "Global Statement",
            "severity": "medium",
            "pattern": r"^\s*global\s+",
            "description": "Utilisation de global (mauvaise pratique)",
            "recommendation": "Évitez les variables globales, utilisez des classes ou des paramètres",
            "category": "best_practices",
            "quality": "maintainability",
            "standard": "Python Best Practices",
            "source": "Code Quality"
        },
        
        # Performance
        {
            "id": "QUALITY-P001",
            "name": "String Concatenation in Loop",
            "severity": "medium",
            "pattern": r"for\s+.*:\s*\n\s*\w+\s*\+=\s*['\"]",
            "description": "Concaténation de chaînes dans une boucle",
            "recommendation": "Utilisez join() ou une liste pour de meilleures performances",
            "category": "performance",
            "quality": "performance",
            "standard": "Performance Best Practices",
            "source": "Code Quality"
        },
        {
            "id": "QUALITY-P002",
            "name": "List Comprehension vs Loop",
            "severity": "low",
            "pattern": r"for\s+\w+\s+in\s+.*:\s*\n\s*\w+\.append\(",
            "description": "Boucle avec append (list comprehension possible)",
            "recommendation": "Utilisez une list comprehension pour plus de clarté et de performance",
            "category": "performance",
            "quality": "performance",
            "standard": "Performance Best Practices",
            "source": "Code Quality"
        }
    ]
    
    return quality_rules

def generer_regles_google_style():
    """Génère des règles du Google Python Style Guide"""
    
    google_rules = [
        {
            "id": "GOOGLE-001",
            "name": "Line Length (80 chars)",
            "severity": "low",
            "pattern": r"^.{81,}$",
            "description": "Ligne trop longue (>80 caractères selon Google)",
            "recommendation": "Limitez les lignes à 80 caractères",
            "category": "layout",
            "quality": "style",
            "standard": "Google Style Guide",
            "source": "Google Python Style Guide"
        },
        {
            "id": "GOOGLE-002",
            "name": "TODO Format",
            "severity": "low",
            "pattern": r"#\s*TODO(?!\()",
            "description": "Format TODO incorrect",
            "recommendation": "Utilisez: # TODO(username): description",
            "category": "comments",
            "quality": "documentation",
            "standard": "Google Style Guide",
            "source": "Google Python Style Guide"
        },
        {
            "id": "GOOGLE-003",
            "name": "Type Hints Required",
            "severity": "low",
            "pattern": r"def\s+\w+\([^)]*\)(?!\s*->)",
            "description": "Type hints manquants",
            "recommendation": "Ajoutez des type hints pour les paramètres et le retour",
            "category": "typing",
            "quality": "documentation",
            "standard": "Google Style Guide",
            "source": "Google Python Style Guide"
        }
    ]
    
    return google_rules

def importer_toutes_les_conventions():
    """Importe toutes les règles de conventions et qualité"""
    
    print("=" * 70)
    print("IMPORT DES RÈGLES PEP8 ET CONVENTIONS DE NOMMAGE")
    print("=" * 70)
    print()
    
    # Générer toutes les règles
    all_rules = []
    
    print("📥 Génération des règles PEP8...")
    pep8_rules = generer_regles_pep8()
    all_rules.extend(pep8_rules)
    print(f"   ✅ {len(pep8_rules)} règles PEP8 générées")
    
    print("📥 Génération des règles PEP257 (Docstrings)...")
    pep257_rules = generer_regles_pep257()
    all_rules.extend(pep257_rules)
    print(f"   ✅ {len(pep257_rules)} règles PEP257 générées")
    
    print("📥 Génération des règles de qualité de code...")
    quality_rules = generer_regles_qualite_code()
    all_rules.extend(quality_rules)
    print(f"   ✅ {len(quality_rules)} règles de qualité générées")
    
    print("📥 Génération des règles Google Style Guide...")
    google_rules = generer_regles_google_style()
    all_rules.extend(google_rules)
    print(f"   ✅ {len(google_rules)} règles Google générées")
    
    print()
    print(f"📊 Total: {len(all_rules)} règles de conventions générées")
    print()
    
    # Charger les règles existantes d'analyse
    patterns_file = os.path.join('flaskcode', 'analysis_rules.json')
    existing_patterns = []
    
    if os.path.exists(patterns_file):
        with open(patterns_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            existing_patterns = data.get('patterns', [])
        print(f"📂 {len(existing_patterns)} patterns existants trouvés")
    
    # Fusionner (éviter doublons)
    existing_ids = {p['id'] for p in existing_patterns}
    new_patterns = [r for r in all_rules if r['id'] not in existing_ids]
    existing_patterns.extend(new_patterns)
    
    if new_patterns:
        print(f"➕ {len(new_patterns)} nouvelles règles à ajouter")
    else:
        print("ℹ️  Aucune nouvelle règle (toutes déjà présentes)")
    
    # Sauvegarder
    output_data = {
        'patterns': existing_patterns,
        'total': len(existing_patterns),
        'last_updated': datetime.now().isoformat(),
        'standards': ['PEP8', 'PEP257', 'Google Style Guide', 'Code Quality Best Practices']
    }
    
    with open(patterns_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print()
    print("=" * 70)
    print("✅ IMPORT TERMINÉ")
    print("=" * 70)
    print()
    print(f"📊 Statistiques finales:")
    print(f"   • Total de patterns: {len(existing_patterns)}")
    print(f"   • Nouveaux patterns: {len(new_patterns)}")
    print(f"   • PEP8: {len(pep8_rules)}")
    print(f"   • PEP257: {len(pep257_rules)}")
    print(f"   • Qualité: {len(quality_rules)}")
    print(f"   • Google: {len(google_rules)}")
    print()
    print("📋 Catégories:")
    print("   ✅ Naming Conventions (PEP8)")
    print("   ✅ Code Layout (PEP8)")
    print("   ✅ Imports (PEP8)")
    print("   ✅ Comments (PEP8)")
    print("   ✅ Whitespace (PEP8)")
    print("   ✅ Docstrings (PEP257)")
    print("   ✅ Complexity (Quality)")
    print("   ✅ Readability (Quality)")
    print("   ✅ Best Practices (Quality)")
    print("   ✅ Performance (Quality)")
    print("   ✅ Type Hints (Google)")
    print()
    print(f"📁 Fichier: {patterns_file}")
    print()
    print("🎉 Les règles de conventions et qualité sont maintenant disponibles!")
    print()

if __name__ == '__main__':
    importer_toutes_les_conventions()

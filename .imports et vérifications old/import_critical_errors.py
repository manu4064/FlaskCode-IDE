#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Import des Règles d'Erreurs Critiques
Détection des problèmes d'import et erreurs potentiellement critiques
"""

import json
import os
from datetime import datetime

def generer_regles_import_critiques():
    """Génère les règles de détection d'erreurs d'import critiques"""
    
    import_rules = [
        # Imports manquants ou incorrects
        {
            "id": "IMPORT-E001",
            "name": "Undefined Name Usage",
            "severity": "critical",
            "pattern": r"(?<!def\s)(?<!class\s)\b([A-Z][a-zA-Z0-9_]*)\(",
            "description": "Utilisation d'un nom non défini (possiblement non importé)",
            "recommendation": "Vérifiez que la fonction/classe est importée ou définie",
            "category": "import",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        {
            "id": "IMPORT-E002",
            "name": "Import from Non-existent Module",
            "severity": "critical",
            "pattern": r"from\s+(\w+)\s+import",
            "description": "Import depuis un module potentiellement inexistant",
            "recommendation": "Vérifiez que le module existe et est installé",
            "category": "import",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        {
            "id": "IMPORT-E003",
            "name": "Circular Import",
            "severity": "high",
            "pattern": r"from\s+\.\s+import",
            "description": "Import relatif pouvant causer des imports circulaires",
            "recommendation": "Restructurez le code pour éviter les imports circulaires",
            "category": "import",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        {
            "id": "IMPORT-E004",
            "name": "Import Inside Function",
            "severity": "medium",
            "pattern": r"^\s{4,}import\s+\w+",
            "description": "Import à l'intérieur d'une fonction",
            "recommendation": "Placez les imports en haut du fichier sauf si nécessaire",
            "category": "import",
            "quality": "maintainability",
            "standard": "PEP8",
            "source": "Critical Errors"
        },
        {
            "id": "IMPORT-E005",
            "name": "Shadowing Built-in",
            "severity": "high",
            "pattern": r"(list|dict|str|int|float|set|tuple|type|object|id|input|open|file|range|zip|map|filter|sum|min|max|len|all|any)\s*=",
            "description": "Redéfinition d'un built-in Python",
            "recommendation": "Utilisez un nom différent pour éviter de masquer le built-in",
            "category": "naming",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        
        # Erreurs d'attributs
        {
            "id": "ATTR-E001",
            "name": "Undefined Attribute Access",
            "severity": "critical",
            "pattern": r"\.\w+\(",
            "description": "Accès à un attribut potentiellement non défini",
            "recommendation": "Vérifiez que l'objet possède cet attribut/méthode",
            "category": "attribute",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        {
            "id": "ATTR-E002",
            "name": "Accessing Private Attribute",
            "severity": "medium",
            "pattern": r"\.__\w+",
            "description": "Accès à un attribut privé (name mangling)",
            "recommendation": "Évitez d'accéder aux attributs privés depuis l'extérieur",
            "category": "attribute",
            "quality": "maintainability",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        
        # Erreurs de typage
        {
            "id": "TYPE-E001",
            "name": "None Type Operation",
            "severity": "critical",
            "pattern": r"None\.",
            "description": "Opération sur None (AttributeError garanti)",
            "recommendation": "Vérifiez que la valeur n'est pas None avant l'opération",
            "category": "type",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        {
            "id": "TYPE-E002",
            "name": "String Concatenation with Non-String",
            "severity": "high",
            "pattern": r'["\'][^"\']*["\'].*\+.*\w+(?!\s*["\'])',
            "description": "Concaténation de chaîne avec un non-string",
            "recommendation": "Convertissez en string avec str() ou utilisez f-strings",
            "category": "type",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        {
            "id": "TYPE-E003",
            "name": "Division by Zero Risk",
            "severity": "critical",
            "pattern": r"/\s*0(?!\d)",
            "description": "Division par zéro",
            "recommendation": "Vérifiez que le diviseur n'est pas zéro",
            "category": "type",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        {
            "id": "TYPE-E004",
            "name": "Modulo by Zero Risk",
            "severity": "critical",
            "pattern": r"%\s*0(?!\d)",
            "description": "Modulo par zéro",
            "recommendation": "Vérifiez que le diviseur n'est pas zéro",
            "category": "type",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        
        # Erreurs de syntaxe courantes
        {
            "id": "SYNTAX-E001",
            "name": "Missing Colon",
            "severity": "critical",
            "pattern": r"(if|elif|else|for|while|def|class|try|except|finally|with)\s+[^:]*$",
            "description": "Deux-points manquant après une déclaration",
            "recommendation": "Ajoutez ':' à la fin de la ligne",
            "category": "syntax",
            "quality": "correctness",
            "standard": "Python Syntax",
            "source": "Critical Errors"
        },
        {
            "id": "SYNTAX-E002",
            "name": "Unmatched Parentheses",
            "severity": "critical",
            "pattern": r"\([^)]*$",
            "description": "Parenthèse non fermée",
            "recommendation": "Fermez toutes les parenthèses ouvertes",
            "category": "syntax",
            "quality": "correctness",
            "standard": "Python Syntax",
            "source": "Critical Errors"
        },
        {
            "id": "SYNTAX-E003",
            "name": "Unmatched Brackets",
            "severity": "critical",
            "pattern": r"\[[^\]]*$",
            "description": "Crochet non fermé",
            "recommendation": "Fermez tous les crochets ouverts",
            "category": "syntax",
            "quality": "correctness",
            "standard": "Python Syntax",
            "source": "Critical Errors"
        },
        {
            "id": "SYNTAX-E004",
            "name": "Unmatched Braces",
            "severity": "critical",
            "pattern": r"\{[^}]*$",
            "description": "Accolade non fermée",
            "recommendation": "Fermez toutes les accolades ouvertes",
            "category": "syntax",
            "quality": "correctness",
            "standard": "Python Syntax",
            "source": "Critical Errors"
        },
        
        # Erreurs de variables
        {
            "id": "VAR-E001",
            "name": "Undefined Variable",
            "severity": "critical",
            "pattern": r"^\s*print\(\w+\)(?!.*=)",
            "description": "Variable potentiellement non définie",
            "recommendation": "Définissez la variable avant de l'utiliser",
            "category": "variable",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        {
            "id": "VAR-E002",
            "name": "Variable Used Before Assignment",
            "severity": "critical",
            "pattern": r"(\w+)\s*\+=",
            "description": "Variable utilisée avant assignation (+=, -=, etc.)",
            "recommendation": "Initialisez la variable avant de l'utiliser",
            "category": "variable",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        {
            "id": "VAR-E003",
            "name": "Unused Variable",
            "severity": "low",
            "pattern": r"^\s*(\w+)\s*=.*\n(?!.*\1)",
            "description": "Variable définie mais jamais utilisée",
            "recommendation": "Supprimez la variable ou utilisez-la",
            "category": "variable",
            "quality": "maintainability",
            "standard": "Code Quality",
            "source": "Critical Errors"
        },
        
        # Erreurs de fonction
        {
            "id": "FUNC-E001",
            "name": "Missing Return Statement",
            "severity": "medium",
            "pattern": r"def\s+\w+\([^)]*\)\s*->(?!.*return)",
            "description": "Fonction avec type hint de retour mais sans return",
            "recommendation": "Ajoutez une instruction return",
            "category": "function",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        {
            "id": "FUNC-E002",
            "name": "Unreachable Code",
            "severity": "medium",
            "pattern": r"return.*\n\s+\w+",
            "description": "Code inaccessible après return",
            "recommendation": "Supprimez le code après return ou restructurez",
            "category": "function",
            "quality": "correctness",
            "standard": "Code Quality",
            "source": "Critical Errors"
        },
        {
            "id": "FUNC-E003",
            "name": "Recursive Function Without Base Case",
            "severity": "critical",
            "pattern": r"def\s+(\w+)\([^)]*\):(?:(?!if|return).)*\1\(",
            "description": "Fonction récursive sans cas de base apparent",
            "recommendation": "Ajoutez un cas de base pour éviter la récursion infinie",
            "category": "function",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        
        # Erreurs de boucles
        {
            "id": "LOOP-E001",
            "name": "Infinite Loop Risk",
            "severity": "high",
            "pattern": r"while\s+True:(?!.*break)",
            "description": "Boucle infinie sans break apparent",
            "recommendation": "Ajoutez une condition de sortie avec break",
            "category": "loop",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        {
            "id": "LOOP-E002",
            "name": "Modifying List During Iteration",
            "severity": "critical",
            "pattern": r"for\s+\w+\s+in\s+(\w+):.*\n.*\1\.(append|remove|pop|insert)",
            "description": "Modification d'une liste pendant l'itération",
            "recommendation": "Itérez sur une copie: for item in list.copy():",
            "category": "loop",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        
        # Erreurs de fichiers
        {
            "id": "FILE-E001",
            "name": "File Not Closed",
            "severity": "high",
            "pattern": r"open\([^)]*\)(?!.*with)",
            "description": "Fichier ouvert sans 'with' (risque de fuite de ressources)",
            "recommendation": "Utilisez 'with open(...) as f:' pour fermer automatiquement",
            "category": "file",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        {
            "id": "FILE-E002",
            "name": "File Path Not Validated",
            "severity": "high",
            "pattern": r"open\([^)]*request\.",
            "description": "Chemin de fichier non validé depuis une requête",
            "recommendation": "Validez et nettoyez le chemin avant d'ouvrir le fichier",
            "category": "file",
            "quality": "security",
            "standard": "Security Best Practices",
            "source": "Critical Errors"
        },
        
        # Erreurs de dictionnaires
        {
            "id": "DICT-E001",
            "name": "KeyError Risk",
            "severity": "high",
            "pattern": r"\w+\[['\"][^'\"]+['\"]\](?!\s*=)",
            "description": "Accès à une clé de dictionnaire sans vérification",
            "recommendation": "Utilisez .get() ou vérifiez l'existence de la clé",
            "category": "dict",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        {
            "id": "DICT-E002",
            "name": "Mutable Key in Dict",
            "severity": "critical",
            "pattern": r"\{.*\[.*\].*:",
            "description": "Utilisation d'un type mutable comme clé de dictionnaire",
            "recommendation": "Utilisez des types immuables (str, int, tuple) comme clés",
            "category": "dict",
            "quality": "correctness",
            "standard": "Python Runtime",
            "source": "Critical Errors"
        },
        
        # Erreurs de comparaison
        {
            "id": "COMP-E001",
            "name": "Assignment in Condition",
            "severity": "critical",
            "pattern": r"if\s+\w+\s*=\s*",
            "description": "Assignation dans une condition (devrait être ==)",
            "recommendation": "Utilisez == pour comparer, = pour assigner",
            "category": "comparison",
            "quality": "correctness",
            "standard": "Python Syntax",
            "source": "Critical Errors"
        },
        {
            "id": "COMP-E002",
            "name": "Comparing with 'is' Instead of '=='",
            "severity": "medium",
            "pattern": r"is\s+['\"]",
            "description": "Comparaison avec 'is' au lieu de '=='",
            "recommendation": "Utilisez == pour comparer les valeurs, 'is' pour l'identité",
            "category": "comparison",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        },
        {
            "id": "COMP-E003",
            "name": "Comparing with 'is' for Numbers",
            "severity": "medium",
            "pattern": r"is\s+\d+",
            "description": "Comparaison de nombres avec 'is'",
            "recommendation": "Utilisez == pour comparer les nombres",
            "category": "comparison",
            "quality": "correctness",
            "standard": "Python Best Practices",
            "source": "Critical Errors"
        }
    ]
    
    return import_rules

def importer_erreurs_critiques():
    """Importe les règles d'erreurs critiques"""
    
    print("=" * 70)
    print("IMPORT DES RÈGLES D'ERREURS CRITIQUES")
    print("=" * 70)
    print()
    
    # Générer les règles
    print("📥 Génération des règles d'erreurs critiques...")
    critical_rules = generer_regles_import_critiques()
    print(f"   ✅ {len(critical_rules)} règles critiques générées")
    print()
    
    # Charger les patterns existants
    patterns_file = os.path.join('flaskcode', 'analysis_rules.json')
    existing_patterns = []
    
    if os.path.exists(patterns_file):
        with open(patterns_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            existing_patterns = data.get('patterns', [])
        print(f"📂 {len(existing_patterns)} patterns existants trouvés")
    
    # Fusionner (éviter doublons)
    existing_ids = {p['id'] for p in existing_patterns}
    new_patterns = [r for r in critical_rules if r['id'] not in existing_ids]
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
        'standards': ['PEP8', 'PEP257', 'Google Style Guide', 'Code Quality', 'Critical Errors']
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
    print(f"   • Nouvelles règles: {len(new_patterns)}")
    print(f"   • Règles critiques: {len(critical_rules)}")
    print()
    print("📋 Catégories d'erreurs critiques:")
    print("   🔴 Import Errors (5) - Imports manquants, modules inexistants")
    print("   🔴 Attribute Errors (2) - Attributs non définis")
    print("   🔴 Type Errors (4) - Opérations sur None, division par zéro")
    print("   🔴 Syntax Errors (4) - Parenthèses, deux-points manquants")
    print("   🔴 Variable Errors (3) - Variables non définies")
    print("   🔴 Function Errors (3) - Return manquant, récursion infinie")
    print("   🔴 Loop Errors (2) - Boucles infinies, modification pendant itération")
    print("   🔴 File Errors (2) - Fichiers non fermés")
    print("   🔴 Dict Errors (2) - KeyError, clés mutables")
    print("   🔴 Comparison Errors (3) - Assignation dans condition, 'is' vs '=='")
    print()
    print(f"📁 Fichier: {patterns_file}")
    print()
    print("🎉 Les règles d'erreurs critiques sont maintenant disponibles!")
    print()

if __name__ == '__main__':
    importer_erreurs_critiques()

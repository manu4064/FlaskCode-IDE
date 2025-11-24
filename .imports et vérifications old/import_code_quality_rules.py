#!/usr/bin/env python3
"""
Import des règles de qualité de code et d'optimisation
Détection des erreurs, code mort, imports inutilisés, etc.
Pour Python, PHP, JavaScript, HTML, CSS, Bash, Shell
"""

import json
import os

def load_existing_rules():
    """Charge les règles existantes"""
    rules_file = 'flaskcode/analysis_rules.json'
    if os.path.exists(rules_file):
        with open(rules_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"patterns": []}

def add_code_quality_rules(data):
    """Ajoute toutes les règles de qualité de code"""
    
    quality_rules = [
        # ============ PYTHON - Code Quality ============
        {
            "id": "PY-UNUSED-001",
            "name": "Unused Import",
            "description": "Import non utilisé détecté",
            "severity": "info",
            "pattern": r"^import\s+(\w+)(?!.*\1)",
            "language": "python",
            "category": "unused",
            "recommendation": "Supprimez les imports inutilisés pour améliorer la lisibilité"
        },
        {
            "id": "PY-UNUSED-002",
            "name": "Unused Variable",
            "description": "Variable déclarée mais jamais utilisée",
            "severity": "info",
            "pattern": r"(\w+)\s*=\s*[^=].*\n(?!.*\1)",
            "language": "python",
            "category": "unused",
            "recommendation": "Supprimez les variables inutilisées"
        },
        {
            "id": "PY-UNUSED-003",
            "name": "Unused Function",
            "description": "Fonction définie mais jamais appelée",
            "severity": "info",
            "pattern": r"def\s+(\w+)\(.*\):(?!.*\1\()",
            "language": "python",
            "category": "unused",
            "recommendation": "Supprimez les fonctions inutilisées"
        },
        {
            "id": "PY-PERF-001",
            "name": "Inefficient Loop",
            "description": "Boucle inefficace, utilisez une compréhension de liste",
            "severity": "info",
            "pattern": r"for\s+\w+\s+in\s+.*:\s*\w+\.append\(",
            "language": "python",
            "category": "performance",
            "recommendation": "Utilisez une list comprehension: [x for x in ...]"
        },
        {
            "id": "PY-PERF-002",
            "name": "String Concatenation in Loop",
            "description": "Concaténation de chaînes dans une boucle (lent)",
            "severity": "warning",
            "pattern": r"for\s+.*:\s*\w+\s*\+=\s*['\"]",
            "language": "python",
            "category": "performance",
            "recommendation": "Utilisez ''.join() ou une liste"
        },
        {
            "id": "PY-PERF-003",
            "name": "Global Variable in Loop",
            "description": "Accès à une variable globale dans une boucle",
            "severity": "info",
            "pattern": r"for\s+.*:\s*global\s+",
            "language": "python",
            "category": "performance",
            "recommendation": "Stockez la référence dans une variable locale"
        },
        {
            "id": "PY-STYLE-001",
            "name": "Missing Docstring",
            "description": "Docstring manquante pour fonction/classe",
            "severity": "info",
            "pattern": r"(def|class)\s+\w+.*:\s*\n(?!\s*['\"])",
            "language": "python",
            "category": "style",
            "recommendation": "Ajoutez une docstring pour documenter le code"
        },
        {
            "id": "PY-STYLE-002",
            "name": "Line Too Long",
            "description": "Ligne trop longue (>120 caractères)",
            "severity": "info",
            "pattern": r"^.{121,}$",
            "language": "python",
            "category": "style",
            "recommendation": "Divisez la ligne en plusieurs lignes"
        },
        {
            "id": "PY-ERROR-001",
            "name": "Bare Except",
            "description": "Clause except sans type d'exception",
            "severity": "warning",
            "pattern": r"except\s*:",
            "language": "python",
            "category": "error",
            "recommendation": "Spécifiez le type d'exception: except ValueError:"
        },
        {
            "id": "PY-ERROR-002",
            "name": "Mutable Default Argument",
            "description": "Argument par défaut mutable (liste, dict)",
            "severity": "warning",
            "pattern": r"def\s+\w+\([^)]*=\s*(\[\]|\{\})",
            "language": "python",
            "category": "error",
            "recommendation": "Utilisez None comme défaut et créez l'objet dans la fonction"
        },
        {
            "id": "PY-ERROR-003",
            "name": "Comparison to None",
            "description": "Comparaison à None avec == au lieu de is",
            "severity": "info",
            "pattern": r"(==|!=)\s*None",
            "language": "python",
            "category": "error",
            "recommendation": "Utilisez 'is None' ou 'is not None'"
        },
        {
            "id": "PY-ERROR-004",
            "name": "Comparison to True/False",
            "description": "Comparaison explicite à True/False",
            "severity": "info",
            "pattern": r"(==|!=)\s*(True|False)",
            "language": "python",
            "category": "error",
            "recommendation": "Utilisez directement la condition: if variable:"
        },
        {
            "id": "PY-COMPLEX-001",
            "name": "Too Many Arguments",
            "description": "Fonction avec trop d'arguments (>5)",
            "severity": "info",
            "pattern": r"def\s+\w+\([^)]*,.*,.*,.*,.*,.*\)",
            "language": "python",
            "category": "complexity",
            "recommendation": "Réduisez le nombre d'arguments ou utilisez un objet"
        },
        {
            "id": "PY-COMPLEX-002",
            "name": "Nested Loop Depth",
            "description": "Boucles imbriquées trop profondes",
            "severity": "warning",
            "pattern": r"for\s+.*:\s*for\s+.*:\s*for\s+",
            "language": "python",
            "category": "complexity",
            "recommendation": "Refactorisez en fonctions séparées"
        },
        
        # ============ JAVASCRIPT - Code Quality ============
        {
            "id": "JS-UNUSED-001",
            "name": "Unused Variable",
            "description": "Variable déclarée mais jamais utilisée",
            "severity": "info",
            "pattern": r"(var|let|const)\s+(\w+)\s*=(?!.*\2)",
            "language": "javascript",
            "category": "unused",
            "recommendation": "Supprimez les variables inutilisées"
        },
        {
            "id": "JS-UNUSED-002",
            "name": "Unused Function",
            "description": "Fonction définie mais jamais appelée",
            "severity": "info",
            "pattern": r"function\s+(\w+)\(.*\)\s*\{(?!.*\1\()",
            "language": "javascript",
            "category": "unused",
            "recommendation": "Supprimez les fonctions inutilisées"
        },
        {
            "id": "JS-ERROR-001",
            "name": "Use of var",
            "description": "Utilisation de 'var' au lieu de 'let' ou 'const'",
            "severity": "warning",
            "pattern": r"\bvar\s+",
            "language": "javascript",
            "category": "error",
            "recommendation": "Utilisez 'let' ou 'const' pour une meilleure portée"
        },
        {
            "id": "JS-ERROR-002",
            "name": "Missing Semicolon",
            "description": "Point-virgule manquant",
            "severity": "info",
            "pattern": r"[^;{}\s]\s*\n",
            "language": "javascript",
            "category": "error",
            "recommendation": "Ajoutez un point-virgule à la fin de l'instruction"
        },
        {
            "id": "JS-ERROR-003",
            "name": "Equality Operator",
            "description": "Utilisation de == au lieu de ===",
            "severity": "warning",
            "pattern": r"[^=!]==[^=]",
            "language": "javascript",
            "category": "error",
            "recommendation": "Utilisez === pour une comparaison stricte"
        },
        {
            "id": "JS-ERROR-004",
            "name": "Console.log in Production",
            "description": "console.log présent dans le code",
            "severity": "info",
            "pattern": r"console\.(log|debug|info)",
            "language": "javascript",
            "category": "error",
            "recommendation": "Supprimez les console.log avant la production"
        },
        {
            "id": "JS-PERF-001",
            "name": "DOM Query in Loop",
            "description": "Requête DOM dans une boucle",
            "severity": "warning",
            "pattern": r"for\s*\(.*\)\s*\{[^}]*(querySelector|getElementById)",
            "language": "javascript",
            "category": "performance",
            "recommendation": "Stockez la référence DOM avant la boucle"
        },
        {
            "id": "JS-PERF-002",
            "name": "Array Push in Loop",
            "description": "Utilisation de push dans une boucle",
            "severity": "info",
            "pattern": r"for\s*\(.*\)\s*\{[^}]*\.push\(",
            "language": "javascript",
            "category": "performance",
            "recommendation": "Considérez map() ou filter() pour plus de clarté"
        },
        {
            "id": "JS-ASYNC-001",
            "name": "Missing Await",
            "description": "Fonction async sans await",
            "severity": "warning",
            "pattern": r"async\s+function[^{]*\{(?!.*await)",
            "language": "javascript",
            "category": "async",
            "recommendation": "Ajoutez await ou supprimez async"
        },
        {
            "id": "JS-ASYNC-002",
            "name": "Promise Not Handled",
            "description": "Promise sans .catch() ou try/catch",
            "severity": "warning",
            "pattern": r"\.then\([^)]*\)(?!.*\.catch)",
            "language": "javascript",
            "category": "async",
            "recommendation": "Ajoutez .catch() pour gérer les erreurs"
        },
        
        # ============ PHP - Code Quality ============
        {
            "id": "PHP-UNUSED-001",
            "name": "Unused Variable",
            "description": "Variable déclarée mais jamais utilisée",
            "severity": "info",
            "pattern": r"\$(\w+)\s*=(?!.*\$\1)",
            "language": "php",
            "category": "unused",
            "recommendation": "Supprimez les variables inutilisées"
        },
        {
            "id": "PHP-ERROR-001",
            "name": "Missing Semicolon",
            "description": "Point-virgule manquant",
            "severity": "error",
            "pattern": r"[^;{}\s]\s*\n\s*[^/]",
            "language": "php",
            "category": "error",
            "recommendation": "Ajoutez un point-virgule"
        },
        {
            "id": "PHP-ERROR-002",
            "name": "Undefined Variable",
            "description": "Utilisation possible de variable non définie",
            "severity": "warning",
            "pattern": r"echo\s+\$(\w+)(?!.*\$\1\s*=)",
            "language": "php",
            "category": "error",
            "recommendation": "Définissez la variable avant utilisation"
        },
        {
            "id": "PHP-ERROR-003",
            "name": "SQL Injection Risk",
            "description": "Requête SQL avec concaténation",
            "severity": "critical",
            "pattern": r"(mysql_query|mysqli_query)\([^)]*\$",
            "language": "php",
            "category": "security",
            "recommendation": "Utilisez des requêtes préparées"
        },
        {
            "id": "PHP-PERF-001",
            "name": "Inefficient Array Search",
            "description": "Utilisation de in_array dans une boucle",
            "severity": "info",
            "pattern": r"for.*\{[^}]*in_array\(",
            "language": "php",
            "category": "performance",
            "recommendation": "Utilisez array_flip() et isset() pour de meilleures performances"
        },
        {
            "id": "PHP-STYLE-001",
            "name": "Short PHP Tag",
            "description": "Utilisation de <? au lieu de <?php",
            "severity": "warning",
            "pattern": r"<\?[^p]",
            "language": "php",
            "category": "style",
            "recommendation": "Utilisez <?php pour la compatibilité"
        },
        
        # ============ HTML - Code Quality ============
        {
            "id": "HTML-ERROR-001",
            "name": "Unclosed Tag",
            "description": "Balise HTML non fermée",
            "severity": "error",
            "pattern": r"<(div|span|p|a|ul|ol|li|table|tr|td|form)(?![^>]*/>)(?!.*</\1>)",
            "language": "html",
            "category": "error",
            "recommendation": "Fermez la balise HTML"
        },
        {
            "id": "HTML-ERROR-002",
            "name": "Missing Alt Attribute",
            "description": "Attribut alt manquant sur image",
            "severity": "warning",
            "pattern": r"<img(?![^>]*alt=)",
            "language": "html",
            "category": "accessibility",
            "recommendation": "Ajoutez un attribut alt pour l'accessibilité"
        },
        {
            "id": "HTML-ERROR-003",
            "name": "Inline Style",
            "description": "Style inline détecté",
            "severity": "info",
            "pattern": r"<[^>]+style=['\"]",
            "language": "html",
            "category": "style",
            "recommendation": "Utilisez une feuille de style CSS externe"
        },
        {
            "id": "HTML-ERROR-004",
            "name": "Deprecated Tag",
            "description": "Balise HTML obsolète",
            "severity": "warning",
            "pattern": r"<(font|center|marquee|blink|big|strike|tt)",
            "language": "html",
            "category": "deprecated",
            "recommendation": "Utilisez CSS pour le style"
        },
        {
            "id": "HTML-ACCESS-001",
            "name": "Missing Label for Input",
            "description": "Input sans label associé",
            "severity": "warning",
            "pattern": r"<input(?![^>]*id=)(?![^>]*aria-label)",
            "language": "html",
            "category": "accessibility",
            "recommendation": "Ajoutez un label ou aria-label"
        },
        {
            "id": "HTML-SEO-001",
            "name": "Missing Meta Description",
            "description": "Meta description manquante",
            "severity": "info",
            "pattern": r"<head>(?!.*<meta[^>]*name=['\"]description)",
            "language": "html",
            "category": "seo",
            "recommendation": "Ajoutez une meta description pour le SEO"
        },
        
        # ============ CSS - Code Quality ============
        {
            "id": "CSS-UNUSED-001",
            "name": "Unused CSS Rule",
            "description": "Règle CSS potentiellement inutilisée",
            "severity": "info",
            "pattern": r"\.[a-z-]+\s*\{(?!.*used)",
            "language": "css",
            "category": "unused",
            "recommendation": "Vérifiez si cette classe est utilisée"
        },
        {
            "id": "CSS-ERROR-001",
            "name": "Missing Semicolon",
            "description": "Point-virgule manquant",
            "severity": "error",
            "pattern": r":\s*[^;{}]+\s*\n\s*[a-z-]+:",
            "language": "css",
            "category": "error",
            "recommendation": "Ajoutez un point-virgule"
        },
        {
            "id": "CSS-ERROR-002",
            "name": "Invalid Color Value",
            "description": "Valeur de couleur invalide",
            "severity": "error",
            "pattern": r"color:\s*#[0-9a-fA-F]{1,2}[^0-9a-fA-F;]",
            "language": "css",
            "category": "error",
            "recommendation": "Utilisez un format de couleur valide (#RGB ou #RRGGBB)"
        },
        {
            "id": "CSS-PERF-001",
            "name": "Universal Selector",
            "description": "Sélecteur universel (*) utilisé",
            "severity": "info",
            "pattern": r"\*\s*\{",
            "language": "css",
            "category": "performance",
            "recommendation": "Évitez le sélecteur universel pour de meilleures performances"
        },
        {
            "id": "CSS-PERF-002",
            "name": "Too Many Font Imports",
            "description": "Trop d'imports de polices",
            "severity": "info",
            "pattern": r"@import.*font.*\n.*@import.*font.*\n.*@import.*font",
            "language": "css",
            "category": "performance",
            "recommendation": "Limitez le nombre de polices importées"
        },
        {
            "id": "CSS-STYLE-001",
            "name": "Important Overuse",
            "description": "Utilisation excessive de !important",
            "severity": "warning",
            "pattern": r"!important",
            "language": "css",
            "category": "style",
            "recommendation": "Évitez !important, améliorez la spécificité"
        },
        
        # ============ BASH/SHELL - Code Quality ============
        {
            "id": "BASH-ERROR-001",
            "name": "Unquoted Variable",
            "description": "Variable non quotée",
            "severity": "warning",
            "pattern": r"\$\{?\w+\}?(?!['\"])",
            "language": "bash",
            "category": "error",
            "recommendation": "Quotez les variables: \"$var\""
        },
        {
            "id": "BASH-ERROR-002",
            "name": "Missing Shebang",
            "description": "Shebang manquant",
            "severity": "warning",
            "pattern": r"^(?!#!)",
            "language": "bash",
            "category": "error",
            "recommendation": "Ajoutez #!/bin/bash au début du fichier"
        },
        {
            "id": "BASH-ERROR-003",
            "name": "Command Not Checked",
            "description": "Code de retour de commande non vérifié",
            "severity": "warning",
            "pattern": r"(rm|mv|cp)\s+[^;]*\n(?!\s*if|\s*\|\|)",
            "language": "bash",
            "category": "error",
            "recommendation": "Vérifiez le code de retour: command || exit 1"
        },
        {
            "id": "BASH-PERF-001",
            "name": "Useless Cat",
            "description": "Utilisation inutile de cat",
            "severity": "info",
            "pattern": r"cat\s+\S+\s*\|\s*(grep|awk|sed)",
            "language": "bash",
            "category": "performance",
            "recommendation": "Utilisez directement: grep pattern file"
        },
        {
            "id": "BASH-STYLE-001",
            "name": "Deprecated Backticks",
            "description": "Backticks obsolètes",
            "severity": "info",
            "pattern": r"`[^`]+`",
            "language": "bash",
            "category": "style",
            "recommendation": "Utilisez $() au lieu de backticks"
        },
        
        # ============ GENERAL - Code Smells ============
        {
            "id": "GEN-SMELL-001",
            "name": "Magic Number",
            "description": "Nombre magique détecté",
            "severity": "info",
            "pattern": r"[^a-zA-Z_]\d{3,}[^a-zA-Z_]",
            "language": "all",
            "category": "smell",
            "recommendation": "Utilisez une constante nommée"
        },
        {
            "id": "GEN-SMELL-002",
            "name": "Commented Code",
            "description": "Code commenté détecté",
            "severity": "info",
            "pattern": r"#\s*(def|function|class|var|let|const)\s+",
            "language": "all",
            "category": "smell",
            "recommendation": "Supprimez le code commenté ou utilisez le contrôle de version"
        },
        {
            "id": "GEN-SMELL-003",
            "name": "TODO Comment",
            "description": "Commentaire TODO détecté",
            "severity": "info",
            "pattern": r"(#|//|/\*)\s*TODO",
            "language": "all",
            "category": "smell",
            "recommendation": "Créez une tâche ou corrigez le problème"
        },
        {
            "id": "GEN-SMELL-004",
            "name": "FIXME Comment",
            "description": "Commentaire FIXME détecté",
            "severity": "warning",
            "pattern": r"(#|//|/\*)\s*FIXME",
            "language": "all",
            "category": "smell",
            "recommendation": "Corrigez le problème identifié"
        },
        {
            "id": "GEN-SMELL-005",
            "name": "Duplicate Code",
            "description": "Code dupliqué possible",
            "severity": "info",
            "pattern": r"(.{50,})\n.*\1",
            "language": "all",
            "category": "smell",
            "recommendation": "Extrayez le code dupliqué dans une fonction"
        }
    ]
    
    # Ajouter les règles
    for rule in quality_rules:
        if not any(r['id'] == rule['id'] for r in data['patterns']):
            data['patterns'].append(rule)
            print(f"✓ Ajouté: {rule['id']} - {rule['name']} ({rule['language']})")
        else:
            print(f"○ Existe déjà: {rule['id']}")
    
    return data

def main():
    print("=== Import des Règles de Qualité de Code ===\n")
    
    # Charger les règles existantes
    data = load_existing_rules()
    initial_count = len(data['patterns'])
    print(f"Règles existantes: {initial_count}\n")
    
    # Ajouter les règles de qualité
    data = add_code_quality_rules(data)
    
    # Sauvegarder
    with open('flaskcode/analysis_rules.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    final_count = len(data['patterns'])
    added = final_count - initial_count
    
    print(f"\n=== Résumé ===")
    print(f"Règles ajoutées: {added}")
    print(f"Total de règles: {final_count}")
    print(f"\nFichier mis à jour: flaskcode/analysis_rules.json")
    
    # Statistiques par langage
    print(f"\n=== Répartition par Langage ===")
    languages = {}
    for rule in data['patterns']:
        lang = rule.get('language', 'unknown')
        languages[lang] = languages.get(lang, 0) + 1
    
    for lang in sorted(languages.keys()):
        print(f"  {lang:15s}: {languages[lang]:3d} règles")

if __name__ == "__main__":
    main()

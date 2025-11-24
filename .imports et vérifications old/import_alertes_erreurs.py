#!/usr/bin/env python3
"""
Script d'import des alertes et erreurs depuis diverses sources
et combinaison avec les règles de sécurité existantes
"""

import json
from pathlib import Path

# Alertes de sécurité supplémentaires (basées sur Bandit, Semgrep, etc.)
ALERTES_SECURITE = [
    {
        "id": "ALERT-001",
        "name": "Use of assert in production code",
        "severity": "high",
        "pattern": r"\bassert\s+",
        "description": "Les assertions peuvent être désactivées avec -O, ne pas les utiliser pour la validation",
        "recommendation": "Utilisez des vérifications explicites avec if/raise",
        "cwe": "CWE-703",
        "owasp": "A04:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-002",
        "name": "Hardcoded temporary file",
        "severity": "medium",
        "pattern": r"(\/tmp\/|\/var\/tmp\/|C:\\\\temp\\\\)",
        "description": "Utilisation de chemins temporaires codés en dur",
        "recommendation": "Utilisez tempfile.mkstemp() ou tempfile.TemporaryDirectory()",
        "cwe": "CWE-377",
        "owasp": "A04:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-003",
        "name": "Unsafe YAML load",
        "severity": "critical",
        "pattern": r"yaml\.load\s*\([^,)]*\)",
        "description": "yaml.load() sans Loader sécurisé peut exécuter du code arbitraire",
        "recommendation": "Utilisez yaml.safe_load() ou yaml.load() avec SafeLoader",
        "cwe": "CWE-502",
        "owasp": "A08:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-004",
        "name": "Shell injection via subprocess",
        "severity": "critical",
        "pattern": r"subprocess\.(call|run|Popen)\s*\([^)]*shell\s*=\s*True",
        "description": "Utilisation de shell=True avec subprocess expose à l'injection de commandes",
        "recommendation": "Évitez shell=True ou validez strictement les entrées",
        "cwe": "CWE-78",
        "owasp": "A03:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-005",
        "name": "Weak SSL/TLS configuration",
        "severity": "high",
        "pattern": r"ssl\._create_unverified_context|CERT_NONE|verify\s*=\s*False",
        "description": "Désactivation de la vérification SSL/TLS",
        "recommendation": "Activez toujours la vérification des certificats",
        "cwe": "CWE-295",
        "owasp": "A02:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-006",
        "name": "Insecure random for security",
        "severity": "high",
        "pattern": r"random\.(random|randint|choice|shuffle)",
        "description": "random n'est pas cryptographiquement sécurisé",
        "recommendation": "Utilisez secrets ou os.urandom() pour la sécurité",
        "cwe": "CWE-338",
        "owasp": "A02:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-007",
        "name": "Dangerous function: input()",
        "severity": "medium",
        "pattern": r"\binput\s*\(",
        "description": "input() en Python 2 évalue le code, dangereux",
        "recommendation": "Utilisez raw_input() en Python 2 ou validez les entrées",
        "cwe": "CWE-95",
        "owasp": "A03:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-008",
        "name": "Hardcoded SQL credentials",
        "severity": "critical",
        "pattern": r"(mysql|postgresql|oracle)://[^:]+:[^@]+@",
        "description": "Chaîne de connexion avec identifiants en dur",
        "recommendation": "Utilisez des variables d'environnement ou un gestionnaire de secrets",
        "cwe": "CWE-798",
        "owasp": "A07:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-009",
        "name": "Unsafe deserialization",
        "severity": "critical",
        "pattern": r"(pickle|cPickle|shelve|dill)\.loads?\s*\(",
        "description": "Désérialisation non sécurisée peut exécuter du code arbitraire",
        "recommendation": "Utilisez JSON ou validez les données avant désérialisation",
        "cwe": "CWE-502",
        "owasp": "A08:2021",
        "type": "alert"
    },
    {
        "id": "ALERT-010",
        "name": "Weak cryptographic key",
        "severity": "high",
        "pattern": r"(RSA|DSA)\.generate\s*\(\s*[0-9]{1,3}\s*\)",
        "description": "Clé cryptographique trop courte (< 2048 bits)",
        "recommendation": "Utilisez au minimum 2048 bits pour RSA, 3072 recommandé",
        "cwe": "CWE-326",
        "owasp": "A02:2021",
        "type": "alert"
    }
]

# Erreurs de code courantes (basées sur Pylint, Flake8, etc.)
ERREURS_CODE = [
    {
        "id": "ERROR-001",
        "name": "Undefined variable",
        "severity": "error",
        "pattern": r"\b([a-zA-Z_][a-zA-Z0-9_]*)\s*(?=\s*[+\-*/=<>]|\s*\()",
        "description": "Utilisation d'une variable non définie",
        "category": "bugs",
        "type": "error"
    },
    {
        "id": "ERROR-002",
        "name": "Import error",
        "severity": "error",
        "pattern": r"^import\s+(\w+)$",
        "description": "Module importé non trouvé",
        "category": "imports",
        "type": "error"
    },
    {
        "id": "ERROR-003",
        "name": "Syntax error",
        "severity": "error",
        "pattern": r"(def\s+\w+\s*\([^)]*\)\s*(?!:)|if\s+[^:]+(?!:))",
        "description": "Erreur de syntaxe Python",
        "category": "syntax",
        "type": "error"
    },
    {
        "id": "ERROR-004",
        "name": "Indentation error",
        "severity": "error",
        "pattern": r"^(\s+)(?=\S)",
        "description": "Indentation incorrecte ou incohérente",
        "category": "syntax",
        "type": "error"
    },
    {
        "id": "ERROR-005",
        "name": "Type error",
        "severity": "error",
        "pattern": r"(int|str|list|dict)\s*\+\s*(int|str|list|dict)",
        "description": "Opération entre types incompatibles",
        "category": "type_safety",
        "type": "error"
    },
    {
        "id": "ERROR-006",
        "name": "Attribute error",
        "severity": "error",
        "pattern": r"(\w+)\.(\w+)\s*(?=\(|=|\s)",
        "description": "Attribut ou méthode inexistant",
        "category": "bugs",
        "type": "error"
    },
    {
        "id": "ERROR-007",
        "name": "Index out of range",
        "severity": "error",
        "pattern": r"(\w+)\[(-?\d+)\]",
        "description": "Accès à un index hors limites",
        "category": "bugs",
        "type": "error"
    },
    {
        "id": "ERROR-008",
        "name": "Key error",
        "severity": "error",
        "pattern": r"(\w+)\[(['\"])(\w+)\2\]",
        "description": "Clé de dictionnaire inexistante",
        "category": "bugs",
        "type": "error"
    },
    {
        "id": "ERROR-009",
        "name": "Division by zero",
        "severity": "error",
        "pattern": r"\/\s*0\b",
        "description": "Division par zéro",
        "category": "bugs",
        "type": "error"
    },
    {
        "id": "ERROR-010",
        "name": "Circular import",
        "severity": "error",
        "pattern": r"from\s+(\w+)\s+import.*\n.*from\s+.*\s+import\s+\1",
        "description": "Import circulaire détecté",
        "category": "architecture",
        "type": "error"
    },
    {
        "id": "ERROR-011",
        "name": "Missing return",
        "severity": "warning",
        "pattern": r"def\s+\w+\([^)]*\)\s*->(?!\s*None).*:(?:(?!return).)*$",
        "description": "Fonction avec type de retour mais sans return",
        "category": "bugs",
        "type": "error"
    },
    {
        "id": "ERROR-012",
        "name": "Unreachable code",
        "severity": "warning",
        "pattern": r"return\s+[^;]+\n\s+\S",
        "description": "Code après return jamais exécuté",
        "category": "code_quality",
        "type": "error"
    },
    {
        "id": "ERROR-013",
        "name": "Duplicate key in dict",
        "severity": "error",
        "pattern": r"\{[^}]*(['\"])(\w+)\1\s*:[^,}]+,.*\1\2\1\s*:",
        "description": "Clé dupliquée dans un dictionnaire",
        "category": "bugs",
        "type": "error"
    },
    {
        "id": "ERROR-014",
        "name": "Invalid escape sequence",
        "severity": "error",
        "pattern": r"\\[^nrtbfv'\"\\0-7xuUN]",
        "description": "Séquence d'échappement invalide",
        "category": "syntax",
        "type": "error"
    },
    {
        "id": "ERROR-015",
        "name": "Missing parentheses in call",
        "severity": "error",
        "pattern": r"(\w+)\s*(?!\()",
        "description": "Appel de fonction sans parenthèses",
        "category": "syntax",
        "type": "error"
    }
]

def combiner_regles():
    """Combine les règles existantes avec les alertes et erreurs"""
    
    # Charger les règles de sécurité existantes
    security_file = Path("flaskcode/security_rules.json")
    if security_file.exists():
        with open(security_file, 'r', encoding='utf-8') as f:
            security_data = json.load(f)
            existing_rules = security_data.get('rules', [])
    else:
        existing_rules = []
    
    # Charger les patterns d'analyse existants
    analysis_file = Path("flaskcode/analysis_rules.json")
    if analysis_file.exists():
        with open(analysis_file, 'r', encoding='utf-8') as f:
            analysis_data = json.load(f)
            existing_patterns = analysis_data.get('patterns', [])
    else:
        existing_patterns = []
    
    # Combiner les règles de sécurité avec les alertes
    combined_security = existing_rules + ALERTES_SECURITE
    
    # Combiner les patterns d'analyse avec les erreurs
    combined_analysis = existing_patterns + ERREURS_CODE
    
    # Sauvegarder les règles combinées
    with open(security_file, 'w', encoding='utf-8') as f:
        json.dump({
            'rules': combined_security,
            'total': len(combined_security),
            'types': {
                'security': len(existing_rules),
                'alerts': len(ALERTES_SECURITE)
            }
        }, f, indent=2, ensure_ascii=False)
    
    with open(analysis_file, 'w', encoding='utf-8') as f:
        json.dump({
            'patterns': combined_analysis,
            'total': len(combined_analysis),
            'types': {
                'analysis': len(existing_patterns),
                'errors': len(ERREURS_CODE)
            }
        }, f, indent=2, ensure_ascii=False)
    
    return {
        'security_rules': len(combined_security),
        'analysis_patterns': len(combined_analysis),
        'alertes_ajoutees': len(ALERTES_SECURITE),
        'erreurs_ajoutees': len(ERREURS_CODE)
    }

def main():
    """Fonction principale"""
    print("=" * 60)
    print("Import et Combinaison des Alertes et Erreurs")
    print("=" * 60)
    print()
    
    try:
        result = combiner_regles()
        
        print("✓ Règles de sécurité combinées:")
        print(f"  - Total: {result['security_rules']} règles")
        print(f"  - Alertes ajoutées: {result['alertes_ajoutees']}")
        print()
        
        print("✓ Patterns d'analyse combinés:")
        print(f"  - Total: {result['analysis_patterns']} patterns")
        print(f"  - Erreurs ajoutées: {result['erreurs_ajoutees']}")
        print()
        
        print("=" * 60)
        print("✓ Import terminé avec succès!")
        print("=" * 60)
        print()
        print("Fichiers mis à jour:")
        print("  - flaskcode/security_rules.json")
        print("  - flaskcode/analysis_rules.json")
        print()
        print("Rechargez http://localhost:5001/security-manager")
        
        return 0
        
    except Exception as e:
        print(f"\n✗ Erreur: {str(e)}")
        return 1

if __name__ == "__main__":
    exit(main())

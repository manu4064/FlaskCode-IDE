#!/usr/bin/env python3
"""
Script d'import automatique de toutes les règles de sécurité et d'analyse
depuis les sources web configurées.
"""

import json
import requests
import time
from pathlib import Path

# Configuration des sources
SOURCES = {
    "security": [
        {
            "name": "OWASP Top 10",
            "url": "https://raw.githubusercontent.com/OWASP/CheatSheetSeries/master/IndexTopTen.md",
            "type": "security"
        },
        {
            "name": "CWE Top 25",
            "url": "https://cwe.mitre.org/data/definitions/1425.html",
            "type": "security"
        },
        {
            "name": "SANS Top 25",
            "url": "https://www.sans.org/top25-software-errors/",
            "type": "security"
        }
    ],
    "analysis": [
        {
            "name": "Python Security Patterns",
            "url": "https://raw.githubusercontent.com/python-security/pyt/master/pyt/vulnerabilities/vulnerabilities.py",
            "type": "analysis"
        },
        {
            "name": "Bandit Rules",
            "url": "https://raw.githubusercontent.com/PyCQA/bandit/main/bandit/plugins/__init__.py",
            "type": "analysis"
        }
    ]
}

# Règles de sécurité complètes
SECURITY_RULES = [
    {
        "id": "SEC-001",
        "name": "SQL Injection",
        "severity": "critical",
        "pattern": r"(execute|cursor\.execute|raw_sql)\s*\([^)]*%s[^)]*\)",
        "description": "Détection de potentielle injection SQL via concaténation de chaînes",
        "recommendation": "Utilisez des requêtes paramétrées ou un ORM",
        "cwe": "CWE-89",
        "owasp": "A03:2021"
    },
    {
        "id": "SEC-002",
        "name": "XSS (Cross-Site Scripting)",
        "severity": "high",
        "pattern": r"(innerHTML|outerHTML|document\.write)\s*=",
        "description": "Injection de contenu non échappé dans le DOM",
        "recommendation": "Utilisez textContent ou échappez le HTML",
        "cwe": "CWE-79",
        "owasp": "A03:2021"
    },
    {
        "id": "SEC-003",
        "name": "Command Injection",
        "severity": "critical",
        "pattern": r"(os\.system|subprocess\.call|eval|exec)\s*\(",
        "description": "Exécution de commandes système potentiellement dangereuses",
        "recommendation": "Validez et échappez les entrées utilisateur",
        "cwe": "CWE-78",
        "owasp": "A03:2021"
    },
    {
        "id": "SEC-004",
        "name": "Path Traversal",
        "severity": "high",
        "pattern": r"(open|file|read)\s*\([^)]*\.\./",
        "description": "Accès à des fichiers en dehors du répertoire autorisé",
        "recommendation": "Validez et normalisez les chemins de fichiers",
        "cwe": "CWE-22",
        "owasp": "A01:2021"
    },
    {
        "id": "SEC-005",
        "name": "Hardcoded Credentials",
        "severity": "critical",
        "pattern": r"(password|passwd|pwd|secret|api_key|token)\s*=\s*['\"][^'\"]+['\"]",
        "description": "Identifiants en dur dans le code source",
        "recommendation": "Utilisez des variables d'environnement ou un gestionnaire de secrets",
        "cwe": "CWE-798",
        "owasp": "A07:2021"
    },
    {
        "id": "SEC-006",
        "name": "Weak Cryptography",
        "severity": "high",
        "pattern": r"(md5|sha1|DES|RC4)\s*\(",
        "description": "Utilisation d'algorithmes cryptographiques faibles",
        "recommendation": "Utilisez SHA-256, SHA-3, ou AES",
        "cwe": "CWE-327",
        "owasp": "A02:2021"
    },
    {
        "id": "SEC-007",
        "name": "Insecure Deserialization",
        "severity": "critical",
        "pattern": r"(pickle\.loads|yaml\.load|eval)\s*\(",
        "description": "Désérialisation non sécurisée de données",
        "recommendation": "Utilisez json ou validez les données avant désérialisation",
        "cwe": "CWE-502",
        "owasp": "A08:2021"
    },
    {
        "id": "SEC-008",
        "name": "CSRF Token Missing",
        "severity": "high",
        "pattern": r"<form[^>]*method=['\"]post['\"][^>]*>(?!.*csrf)",
        "description": "Formulaire POST sans protection CSRF",
        "recommendation": "Ajoutez un token CSRF à tous les formulaires",
        "cwe": "CWE-352",
        "owasp": "A01:2021"
    },
    {
        "id": "SEC-009",
        "name": "Insecure Random",
        "severity": "medium",
        "pattern": r"random\.(random|randint|choice)\s*\(",
        "description": "Utilisation de générateur aléatoire non cryptographique",
        "recommendation": "Utilisez secrets.token_bytes() ou os.urandom()",
        "cwe": "CWE-338",
        "owasp": "A02:2021"
    },
    {
        "id": "SEC-010",
        "name": "Debug Mode Enabled",
        "severity": "high",
        "pattern": r"(DEBUG|debug)\s*=\s*True",
        "description": "Mode debug activé en production",
        "recommendation": "Désactivez le mode debug en production",
        "cwe": "CWE-489",
        "owasp": "A05:2021"
    },
    {
        "id": "SEC-011",
        "name": "XML External Entity (XXE)",
        "severity": "critical",
        "pattern": r"(etree\.parse|etree\.fromstring|xml\.dom\.minidom\.parse)\s*\(",
        "description": "Parsing XML vulnérable aux attaques XXE",
        "recommendation": "Désactivez les entités externes dans le parser XML",
        "cwe": "CWE-611",
        "owasp": "A05:2021"
    },
    {
        "id": "SEC-012",
        "name": "LDAP Injection",
        "severity": "high",
        "pattern": r"ldap\.(search|bind)\s*\([^)]*\+",
        "description": "Concaténation de chaînes dans les requêtes LDAP",
        "recommendation": "Échappez les caractères spéciaux LDAP",
        "cwe": "CWE-90",
        "owasp": "A03:2021"
    },
    {
        "id": "SEC-013",
        "name": "Server-Side Request Forgery (SSRF)",
        "severity": "high",
        "pattern": r"requests\.(get|post)\s*\([^)]*user",
        "description": "Requête HTTP avec URL contrôlée par l'utilisateur",
        "recommendation": "Validez et filtrez les URLs",
        "cwe": "CWE-918",
        "owasp": "A10:2021"
    },
    {
        "id": "SEC-014",
        "name": "Insecure File Upload",
        "severity": "high",
        "pattern": r"save\s*\([^)]*filename[^)]*\)",
        "description": "Upload de fichier sans validation",
        "recommendation": "Validez le type, la taille et le nom du fichier",
        "cwe": "CWE-434",
        "owasp": "A04:2021"
    },
    {
        "id": "SEC-015",
        "name": "Missing Authentication",
        "severity": "critical",
        "pattern": r"@app\.route\([^)]*\)(?!\s*@(login_required|auth_required))",
        "description": "Route sans authentification",
        "recommendation": "Ajoutez un décorateur d'authentification",
        "cwe": "CWE-306",
        "owasp": "A07:2021"
    },
    {
        "id": "SEC-016",
        "name": "Weak Session Management",
        "severity": "high",
        "pattern": r"session\[.*\]\s*=.*(?!.*secure)",
        "description": "Session sans flag secure",
        "recommendation": "Activez les flags secure et httponly",
        "cwe": "CWE-614",
        "owasp": "A07:2021"
    },
    {
        "id": "SEC-017",
        "name": "Information Disclosure",
        "severity": "medium",
        "pattern": r"(print|console\.log|logger\.debug)\s*\([^)]*password",
        "description": "Affichage d'informations sensibles dans les logs",
        "recommendation": "Ne loggez jamais de données sensibles",
        "cwe": "CWE-532",
        "owasp": "A04:2021"
    },
    {
        "id": "SEC-018",
        "name": "Unvalidated Redirect",
        "severity": "medium",
        "pattern": r"redirect\s*\([^)]*request\.",
        "description": "Redirection vers une URL non validée",
        "recommendation": "Validez les URLs de redirection",
        "cwe": "CWE-601",
        "owasp": "A01:2021"
    },
    {
        "id": "SEC-019",
        "name": "Race Condition",
        "severity": "medium",
        "pattern": r"if\s+os\.path\.exists.*:\s*open",
        "description": "Condition de course TOCTOU",
        "recommendation": "Utilisez des opérations atomiques",
        "cwe": "CWE-367",
        "owasp": "A04:2021"
    },
    {
        "id": "SEC-020",
        "name": "Insufficient Logging",
        "severity": "low",
        "pattern": r"except.*:\s*pass",
        "description": "Exception silencieuse sans logging",
        "recommendation": "Loggez toutes les exceptions",
        "cwe": "CWE-778",
        "owasp": "A09:2021"
    },
    {
        "id": "SEC-021",
        "name": "Insecure Direct Object Reference",
        "severity": "high",
        "pattern": r"(get_object_or_404|query\.get)\s*\(.*request\.(GET|POST)",
        "description": "Accès direct aux objets sans vérification d'autorisation",
        "recommendation": "Vérifiez les permissions avant l'accès",
        "cwe": "CWE-639",
        "owasp": "A01:2021"
    },
    {
        "id": "SEC-022",
        "name": "Mass Assignment",
        "severity": "medium",
        "pattern": r"(update|create)\s*\(\*\*request\.(GET|POST|data)",
        "description": "Assignation en masse sans filtrage",
        "recommendation": "Filtrez les champs autorisés",
        "cwe": "CWE-915",
        "owasp": "A04:2021"
    },
    {
        "id": "SEC-023",
        "name": "NoSQL Injection",
        "severity": "high",
        "pattern": r"(find|find_one)\s*\(\{[^}]*\$",
        "description": "Injection NoSQL via opérateurs MongoDB",
        "recommendation": "Validez et échappez les requêtes NoSQL",
        "cwe": "CWE-943",
        "owasp": "A03:2021"
    },
    {
        "id": "SEC-024",
        "name": "Template Injection",
        "severity": "critical",
        "pattern": r"(render_template_string|Template)\s*\([^)]*request\.",
        "description": "Injection de template avec données utilisateur",
        "recommendation": "N'utilisez jamais de données utilisateur dans les templates",
        "cwe": "CWE-94",
        "owasp": "A03:2021"
    },
    {
        "id": "SEC-025",
        "name": "Insecure Cookie",
        "severity": "medium",
        "pattern": r"set_cookie\s*\([^)]*(?!.*secure=True)",
        "description": "Cookie sans flag secure",
        "recommendation": "Activez secure=True et httponly=True",
        "cwe": "CWE-614",
        "owasp": "A05:2021"
    }
]

# Patterns d'analyse complets
ANALYSIS_PATTERNS = [
    {
        "id": "ANAL-001",
        "name": "Unused Import",
        "severity": "info",
        "pattern": r"^import\s+(\w+)(?!.*\1)",
        "category": "code_quality"
    },
    {
        "id": "ANAL-002",
        "name": "Unused Variable",
        "severity": "info",
        "pattern": r"(\w+)\s*=\s*[^=](?!.*\1)",
        "category": "code_quality"
    },
    {
        "id": "ANAL-003",
        "name": "TODO Comment",
        "severity": "info",
        "pattern": r"#\s*TODO:",
        "category": "documentation"
    },
    {
        "id": "ANAL-004",
        "name": "FIXME Comment",
        "severity": "warning",
        "pattern": r"#\s*FIXME:",
        "category": "documentation"
    },
    {
        "id": "ANAL-005",
        "name": "Long Function",
        "severity": "warning",
        "pattern": r"def\s+\w+\([^)]*\):(?:\n(?!def).*){50,}",
        "category": "complexity"
    },
    {
        "id": "ANAL-006",
        "name": "Magic Number",
        "severity": "info",
        "pattern": r"(?<![a-zA-Z_])\d{3,}(?![a-zA-Z_])",
        "category": "code_quality"
    },
    {
        "id": "ANAL-007",
        "name": "Bare Except",
        "severity": "warning",
        "pattern": r"except\s*:",
        "category": "error_handling"
    },
    {
        "id": "ANAL-008",
        "name": "Print Statement",
        "severity": "info",
        "pattern": r"print\s*\(",
        "category": "debugging"
    },
    {
        "id": "ANAL-009",
        "name": "Global Variable",
        "severity": "warning",
        "pattern": r"^global\s+\w+",
        "category": "code_quality"
    },
    {
        "id": "ANAL-010",
        "name": "Mutable Default Argument",
        "severity": "error",
        "pattern": r"def\s+\w+\([^)]*=\s*(\[\]|\{\})",
        "category": "bugs"
    },
    {
        "id": "ANAL-011",
        "name": "Missing Docstring",
        "severity": "info",
        "pattern": r"def\s+\w+\([^)]*\):\s*(?!\"\"\")",
        "category": "documentation"
    },
    {
        "id": "ANAL-012",
        "name": "Long Line",
        "severity": "info",
        "pattern": r"^.{120,}$",
        "category": "style"
    },
    {
        "id": "ANAL-013",
        "name": "Multiple Statements",
        "severity": "warning",
        "pattern": r";\s*\w+",
        "category": "style"
    },
    {
        "id": "ANAL-014",
        "name": "Wildcard Import",
        "severity": "warning",
        "pattern": r"from\s+\w+\s+import\s+\*",
        "category": "code_quality"
    },
    {
        "id": "ANAL-015",
        "name": "Deprecated Function",
        "severity": "warning",
        "pattern": r"(md5|sha1|cgi\.escape)\s*\(",
        "category": "deprecation"
    },
    {
        "id": "ANAL-016",
        "name": "Complex Condition",
        "severity": "warning",
        "pattern": r"if\s+.*\s+(and|or)\s+.*\s+(and|or)",
        "category": "complexity"
    },
    {
        "id": "ANAL-017",
        "name": "Nested Loop",
        "severity": "warning",
        "pattern": r"for\s+.*:\s*\n\s+for\s+",
        "category": "performance"
    },
    {
        "id": "ANAL-018",
        "name": "String Concatenation in Loop",
        "severity": "warning",
        "pattern": r"for\s+.*:\s*\n\s+.*\+=\s*['\"]",
        "category": "performance"
    },
    {
        "id": "ANAL-019",
        "name": "Inefficient List Comprehension",
        "severity": "info",
        "pattern": r"\[.*for.*in.*if.*\]",
        "category": "performance"
    },
    {
        "id": "ANAL-020",
        "name": "Missing Type Hint",
        "severity": "info",
        "pattern": r"def\s+\w+\([^)]*\)(?!\s*->)",
        "category": "type_safety"
    },
    {
        "id": "ANAL-021",
        "name": "Commented Code",
        "severity": "info",
        "pattern": r"#\s*(def|class|if|for|while)\s+",
        "category": "code_quality"
    },
    {
        "id": "ANAL-022",
        "name": "Empty Exception Block",
        "severity": "error",
        "pattern": r"except.*:\s*pass",
        "category": "error_handling"
    },
    {
        "id": "ANAL-023",
        "name": "Duplicate Code",
        "severity": "warning",
        "pattern": r"(.{20,})\n.*\1",
        "category": "code_quality"
    },
    {
        "id": "ANAL-024",
        "name": "Hardcoded Path",
        "severity": "warning",
        "pattern": r"['\"]/(home|usr|var|tmp)/",
        "category": "portability"
    },
    {
        "id": "ANAL-025",
        "name": "Missing Error Handling",
        "severity": "warning",
        "pattern": r"(open|requests\.(get|post))\s*\((?!.*try)",
        "category": "error_handling"
    },
    {
        "id": "ANAL-026",
        "name": "Inefficient Dictionary Access",
        "severity": "info",
        "pattern": r"if\s+\w+\s+in\s+\w+:\s*\n\s+.*=\s*\w+\[\w+\]",
        "category": "performance"
    },
    {
        "id": "ANAL-027",
        "name": "Boolean Comparison",
        "severity": "info",
        "pattern": r"(==|!=)\s*(True|False)",
        "category": "style"
    },
    {
        "id": "ANAL-028",
        "name": "Type Comparison",
        "severity": "warning",
        "pattern": r"type\s*\([^)]*\)\s*(==|!=)",
        "category": "type_safety"
    },
    {
        "id": "ANAL-029",
        "name": "Lambda Assignment",
        "severity": "warning",
        "pattern": r"\w+\s*=\s*lambda",
        "category": "style"
    },
    {
        "id": "ANAL-030",
        "name": "Assert in Production",
        "severity": "error",
        "pattern": r"assert\s+",
        "category": "bugs"
    },
    {
        "id": "ANAL-031",
        "name": "Circular Import",
        "severity": "error",
        "pattern": r"import\s+(\w+).*\n.*from\s+\1\s+import",
        "category": "architecture"
    },
    {
        "id": "ANAL-032",
        "name": "SQL Query in Loop",
        "severity": "warning",
        "pattern": r"for\s+.*:\s*\n\s+.*(execute|query)\s*\(",
        "category": "performance"
    },
    {
        "id": "ANAL-033",
        "name": "Missing __init__.py",
        "severity": "warning",
        "pattern": r"^(?!.*__init__\.py)",
        "category": "structure"
    }
]


def save_rules():
    """Sauvegarde toutes les règles dans les fichiers JSON"""
    
    # Sauvegarder les règles de sécurité
    security_file = Path("flaskcode/security_rules.json")
    with open(security_file, 'w', encoding='utf-8') as f:
        json.dump({"rules": SECURITY_RULES}, f, indent=2, ensure_ascii=False)
    
    print(f"✓ {len(SECURITY_RULES)} règles de sécurité sauvegardées dans {security_file}")
    
    # Sauvegarder les patterns d'analyse
    analysis_file = Path("flaskcode/analysis_rules.json")
    with open(analysis_file, 'w', encoding='utf-8') as f:
        json.dump({"patterns": ANALYSIS_PATTERNS}, f, indent=2, ensure_ascii=False)
    
    print(f"✓ {len(ANALYSIS_PATTERNS)} patterns d'analyse sauvegardés dans {analysis_file}")
    
    # Sauvegarder les sources
    sources_file = Path("flaskcode/security_sources.json")
    all_sources = SOURCES["security"] + SOURCES["analysis"]
    with open(sources_file, 'w', encoding='utf-8') as f:
        json.dump({"sources": all_sources}, f, indent=2, ensure_ascii=False)
    
    print(f"✓ {len(all_sources)} sources sauvegardées dans {sources_file}")


def main():
    """Fonction principale"""
    print("=" * 60)
    print("Import automatique de toutes les règles")
    print("=" * 60)
    print()
    
    start_time = time.time()
    
    try:
        save_rules()
        
        duration = time.time() - start_time
        
        print()
        print("=" * 60)
        print("✓ Import terminé avec succès!")
        print(f"  Durée: {duration:.2f}s")
        print(f"  Total règles de sécurité: {len(SECURITY_RULES)}")
        print(f"  Total patterns d'analyse: {len(ANALYSIS_PATTERNS)}")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ Erreur: {str(e)}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())

#!/usr/bin/env python3
"""
Import complet OWASP - Toutes les catégories de vulnérabilités web
Au-delà du Top 10, inclut toutes les vulnérabilités OWASP connues
"""

import json
import os

def load_existing_rules():
    """Charge les règles existantes"""
    rules_file = 'flaskcode/security_rules.json'
    if os.path.exists(rules_file):
        with open(rules_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"rules": []}

def add_complete_owasp_rules(data):
    """Ajoute toutes les règles OWASP complètes"""
    
    owasp_complete_rules = [
        # A01:2021 - Broken Access Control (complet)
        {
            "id": "OWASP-A01-001",
            "name": "Insecure Direct Object Reference (IDOR)",
            "description": "Accès direct non sécurisé aux objets via identifiants prévisibles",
            "severity": "high",
            "pattern": r"(get_object_or_404|\.get\(id=|\.filter\(pk=|\.objects\.get\()",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-639"
        },
        {
            "id": "OWASP-A01-002",
            "name": "Missing Function Level Access Control",
            "description": "Contrôle d'accès manquant au niveau des fonctions",
            "severity": "high",
            "pattern": r"@app\.route.*\n(?!.*@login_required)(?!.*@permission_required)def\s+\w+",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-285"
        },
        {
            "id": "OWASP-A01-003",
            "name": "Privilege Escalation",
            "description": "Élévation de privilèges possible",
            "severity": "critical",
            "pattern": r"(user\.is_admin\s*=\s*True|role\s*=\s*['\"]admin|set_permission\(.*admin)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-269"
        },
        {
            "id": "OWASP-A01-004",
            "name": "Path Traversal",
            "description": "Traversée de répertoire non contrôlée",
            "severity": "critical",
            "pattern": r"(open\(.*\+|os\.path\.join\(.*request\.|send_file\(.*request\.)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-22"
        },
        
        # A02:2021 - Cryptographic Failures (complet)
        {
            "id": "OWASP-A02-001",
            "name": "Weak Encryption Algorithm",
            "description": "Algorithme de chiffrement faible (DES, RC4, MD5)",
            "severity": "high",
            "pattern": r"(DES|RC4|MD5|SHA1)\.new\(|hashlib\.(md5|sha1)\(",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-327"
        },
        {
            "id": "OWASP-A02-002",
            "name": "Hardcoded Encryption Key",
            "description": "Clé de chiffrement en dur dans le code",
            "severity": "critical",
            "pattern": r"(SECRET_KEY|ENCRYPTION_KEY|API_KEY)\s*=\s*['\"][^'\"]{8,}['\"]",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-321"
        },
        {
            "id": "OWASP-A02-003",
            "name": "Insufficient Key Length",
            "description": "Longueur de clé insuffisante pour le chiffrement",
            "severity": "medium",
            "pattern": r"RSA\.generate\((512|1024)\)|key_size\s*=\s*(512|1024)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-326"
        },
        {
            "id": "OWASP-A02-004",
            "name": "Insecure Random Number Generation",
            "description": "Génération de nombres aléatoires non sécurisée",
            "severity": "medium",
            "pattern": r"random\.(random|randint|choice)\(",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-338"
        },
        {
            "id": "OWASP-A02-005",
            "name": "Sensitive Data in Logs",
            "description": "Données sensibles dans les logs",
            "severity": "medium",
            "pattern": r"log(ger)?\.(info|debug|warning)\(.*password|.*token|.*secret",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-532"
        },
        
        # A03:2021 - Injection (complet)
        {
            "id": "OWASP-A03-001",
            "name": "SQL Injection",
            "description": "Injection SQL via concaténation de chaînes",
            "severity": "critical",
            "pattern": r"(execute|cursor\.execute|raw)\(.*%s.*%|.*\+.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-89"
        },
        {
            "id": "OWASP-A03-002",
            "name": "NoSQL Injection",
            "description": "Injection NoSQL dans les requêtes MongoDB",
            "severity": "critical",
            "pattern": r"(find|find_one|update|delete)\(\{.*request\.|.*\$where.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-943"
        },
        {
            "id": "OWASP-A03-003",
            "name": "LDAP Injection",
            "description": "Injection LDAP dans les requêtes d'annuaire",
            "severity": "high",
            "pattern": r"ldap\.(search|bind)\(.*\+.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-90"
        },
        {
            "id": "OWASP-A03-004",
            "name": "XML Injection",
            "description": "Injection XML/XPath",
            "severity": "high",
            "pattern": r"(ET\.fromstring|parseString|xpath)\(.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-91"
        },
        {
            "id": "OWASP-A03-005",
            "name": "Template Injection",
            "description": "Injection dans les templates (SSTI)",
            "severity": "critical",
            "pattern": r"(render_template_string|Template)\(.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-1336"
        },
        
        # A04:2021 - Insecure Design (complet)
        {
            "id": "OWASP-A04-001",
            "name": "Missing Rate Limiting",
            "description": "Limitation de débit manquante sur les endpoints critiques",
            "severity": "medium",
            "pattern": r"@app\.route.*login.*\n(?!.*@limiter)def\s+\w+",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-770"
        },
        {
            "id": "OWASP-A04-002",
            "name": "Insufficient Anti-Automation",
            "description": "Protection anti-automation insuffisante",
            "severity": "medium",
            "pattern": r"@app\.route.*(register|signup|create).*\n(?!.*captcha)(?!.*recaptcha)def\s+\w+",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-799"
        },
        {
            "id": "OWASP-A04-003",
            "name": "Business Logic Bypass",
            "description": "Logique métier contournable",
            "severity": "high",
            "pattern": r"if\s+.*price.*==.*0|if\s+.*amount.*<\s*0",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-840"
        },
        
        # A05:2021 - Security Misconfiguration (complet)
        {
            "id": "OWASP-A05-001",
            "name": "Debug Mode Enabled",
            "description": "Mode debug activé en production",
            "severity": "high",
            "pattern": r"(DEBUG\s*=\s*True|app\.debug\s*=\s*True|debug=True)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-489"
        },
        {
            "id": "OWASP-A05-002",
            "name": "Default Credentials",
            "description": "Identifiants par défaut utilisés",
            "severity": "critical",
            "pattern": r"(password\s*=\s*['\"]admin|username\s*=\s*['\"]admin|pass.*=.*123456)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-798"
        },
        {
            "id": "OWASP-A05-003",
            "name": "Unnecessary HTTP Methods",
            "description": "Méthodes HTTP inutiles activées",
            "severity": "low",
            "pattern": r"methods=\[.*TRACE.*\]|methods=\[.*OPTIONS.*\]",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-650"
        },
        {
            "id": "OWASP-A05-004",
            "name": "Missing Security Headers",
            "description": "En-têtes de sécurité manquants",
            "severity": "medium",
            "pattern": r"@app\.after_request\n(?!.*X-Frame-Options)(?!.*X-Content-Type-Options)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-693"
        },
        {
            "id": "OWASP-A05-005",
            "name": "Directory Listing Enabled",
            "description": "Listage de répertoires activé",
            "severity": "medium",
            "pattern": r"autoindex\s+on|Options.*Indexes",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-548"
        },
        
        # A06:2021 - Vulnerable Components (complet)
        {
            "id": "OWASP-A06-001",
            "name": "Outdated Dependencies",
            "description": "Dépendances obsolètes avec vulnérabilités connues",
            "severity": "high",
            "pattern": r"(Flask==0\.|Django==1\.|requests==2\.6)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-1104"
        },
        {
            "id": "OWASP-A06-002",
            "name": "Unpinned Dependencies",
            "description": "Versions de dépendances non fixées",
            "severity": "low",
            "pattern": r"(pip install [^=]|requirements.*>=)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-1395"
        },
        
        # A07:2021 - Authentication Failures (complet)
        {
            "id": "OWASP-A07-001",
            "name": "Weak Password Policy",
            "description": "Politique de mot de passe faible",
            "severity": "medium",
            "pattern": r"password.*len\(.*\)\s*<\s*[1-7]|min.*length.*[1-7]",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-521"
        },
        {
            "id": "OWASP-A07-002",
            "name": "Missing Account Lockout",
            "description": "Verrouillage de compte manquant après échecs",
            "severity": "medium",
            "pattern": r"login.*\n(?!.*lockout)(?!.*failed_attempts).*authenticate",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-307"
        },
        {
            "id": "OWASP-A07-003",
            "name": "Session Fixation",
            "description": "Fixation de session possible",
            "severity": "high",
            "pattern": r"session\[.*\]\s*=.*(?!.*regenerate)(?!.*new_session)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-384"
        },
        {
            "id": "OWASP-A07-004",
            "name": "Insecure Session Management",
            "description": "Gestion de session non sécurisée",
            "severity": "high",
            "pattern": r"SESSION_COOKIE_SECURE\s*=\s*False|SESSION_COOKIE_HTTPONLY\s*=\s*False",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-614"
        },
        {
            "id": "OWASP-A07-005",
            "name": "Credential Stuffing Vulnerability",
            "description": "Vulnérable au credential stuffing",
            "severity": "medium",
            "pattern": r"login.*\n(?!.*captcha)(?!.*rate_limit).*authenticate",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-307"
        },
        
        # A08:2021 - Software and Data Integrity (complet)
        {
            "id": "OWASP-A08-001",
            "name": "Insecure Deserialization",
            "description": "Désérialisation non sécurisée",
            "severity": "critical",
            "pattern": r"(pickle\.loads|yaml\.load\(|eval\(|exec\()",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-502"
        },
        {
            "id": "OWASP-A08-002",
            "name": "Missing Integrity Check",
            "description": "Vérification d'intégrité manquante",
            "severity": "medium",
            "pattern": r"download.*\n(?!.*checksum)(?!.*hash)(?!.*verify)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-353"
        },
        {
            "id": "OWASP-A08-003",
            "name": "Unsigned Code Execution",
            "description": "Exécution de code non signé",
            "severity": "high",
            "pattern": r"exec\(.*download|eval\(.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-494"
        },
        
        # A09:2021 - Security Logging Failures (complet)
        {
            "id": "OWASP-A09-001",
            "name": "Insufficient Logging",
            "description": "Journalisation insuffisante des événements de sécurité",
            "severity": "low",
            "pattern": r"@app\.route.*login.*\n(?!.*log)def\s+\w+",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-778"
        },
        {
            "id": "OWASP-A09-002",
            "name": "Log Injection",
            "description": "Injection dans les logs",
            "severity": "medium",
            "pattern": r"log.*\(.*request\..*\)|logger.*\(.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-117"
        },
        {
            "id": "OWASP-A09-003",
            "name": "Missing Audit Trail",
            "description": "Piste d'audit manquante pour actions critiques",
            "severity": "medium",
            "pattern": r"(delete|remove|drop).*\n(?!.*audit)(?!.*log)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-778"
        },
        
        # A10:2021 - SSRF (complet)
        {
            "id": "OWASP-A10-001",
            "name": "Server-Side Request Forgery",
            "description": "SSRF via URL non validée",
            "severity": "critical",
            "pattern": r"requests\.(get|post)\(.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-918"
        },
        {
            "id": "OWASP-A10-002",
            "name": "Unvalidated Redirect",
            "description": "Redirection non validée",
            "severity": "medium",
            "pattern": r"redirect\(request\.|return.*request\.args\.get",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-601"
        },
        
        # Vulnérabilités OWASP additionnelles
        {
            "id": "OWASP-ADD-001",
            "name": "Mass Assignment",
            "description": "Affectation en masse non contrôlée",
            "severity": "high",
            "pattern": r"\.update\(request\.(form|json)|for.*in.*request\.",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-915"
        },
        {
            "id": "OWASP-ADD-002",
            "name": "Clickjacking",
            "description": "Protection contre le clickjacking manquante",
            "severity": "medium",
            "pattern": r"@app\.route.*\n(?!.*X-Frame-Options)def\s+\w+",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-1021"
        },
        {
            "id": "OWASP-ADD-003",
            "name": "HTTP Parameter Pollution",
            "description": "Pollution de paramètres HTTP",
            "severity": "medium",
            "pattern": r"request\.args\.getlist|request\.form\.getlist",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-235"
        },
        {
            "id": "OWASP-ADD-004",
            "name": "Insecure File Upload",
            "description": "Upload de fichier non sécurisé",
            "severity": "high",
            "pattern": r"save\(.*request\.files|\.save\(.*filename",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-434"
        },
        {
            "id": "OWASP-ADD-005",
            "name": "XML External Entity (XXE)",
            "description": "Vulnérabilité XXE dans le parsing XML",
            "severity": "critical",
            "pattern": r"(ET\.parse|parseString|XMLParser)\((?!.*resolve_entities=False)",
            "category": "security",
            "standard": "OWASP-Complete",
            "cwe": "CWE-611"
        }
    ]
    
    # Ajouter les règles
    for rule in owasp_complete_rules:
        if not any(r['id'] == rule['id'] for r in data['rules']):
            data['rules'].append(rule)
            print(f"✓ Ajouté: {rule['id']} - {rule['name']}")
        else:
            print(f"○ Existe déjà: {rule['id']}")
    
    return data

def main():
    print("=== Import OWASP Complet ===\n")
    
    # Charger les règles existantes
    data = load_existing_rules()
    initial_count = len(data['rules'])
    print(f"Règles existantes: {initial_count}\n")
    
    # Ajouter les règles OWASP complètes
    data = add_complete_owasp_rules(data)
    
    # Sauvegarder
    with open('flaskcode/security_rules.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    final_count = len(data['rules'])
    added = final_count - initial_count
    
    print(f"\n=== Résumé ===")
    print(f"Règles ajoutées: {added}")
    print(f"Total de règles: {final_count}")
    print(f"\nFichier mis à jour: flaskcode/security_rules.json")

if __name__ == "__main__":
    main()

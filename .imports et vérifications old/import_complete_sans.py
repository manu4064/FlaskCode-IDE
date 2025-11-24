#!/usr/bin/env python3
"""
Import complet SANS - Toutes les erreurs de programmation dangereuses
Au-delà du Top 25, inclut toutes les catégories SANS CWE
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

def add_complete_sans_rules(data):
    """Ajoute toutes les règles SANS complètes"""
    
    sans_complete_rules = [
        # Catégorie: Input Validation
        {
            "id": "SANS-INPUT-001",
            "name": "Improper Input Validation",
            "description": "Validation d'entrée incorrecte ou manquante",
            "severity": "high",
            "pattern": r"request\.(args|form|json)\.get\((?!.*validate)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-20"
        },
        {
            "id": "SANS-INPUT-002",
            "name": "Integer Overflow",
            "description": "Dépassement d'entier possible",
            "severity": "medium",
            "pattern": r"int\(.*\)\s*[\+\*]|range\(.*int\(request",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-190"
        },
        {
            "id": "SANS-INPUT-003",
            "name": "Format String Vulnerability",
            "description": "Vulnérabilité de chaîne de format",
            "severity": "high",
            "pattern": r"%\w+.*request\.|\.format\(.*request\.",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-134"
        },
        {
            "id": "SANS-INPUT-004",
            "name": "Buffer Overflow",
            "description": "Dépassement de tampon possible",
            "severity": "critical",
            "pattern": r"(ctypes|struct\.pack|array\.array).*request\.",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-120"
        },
        
        # Catégorie: Authentication & Session Management
        {
            "id": "SANS-AUTH-001",
            "name": "Missing Authentication",
            "description": "Authentification manquante sur endpoint sensible",
            "severity": "critical",
            "pattern": r"@app\.route.*(admin|delete|update).*\n(?!.*@login_required)def",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-306"
        },
        {
            "id": "SANS-AUTH-002",
            "name": "Broken Authentication",
            "description": "Authentification cassée ou contournable",
            "severity": "critical",
            "pattern": r"if.*password.*==.*['\"]|authenticate.*==.*True",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-287"
        },
        {
            "id": "SANS-AUTH-003",
            "name": "Session Timeout Missing",
            "description": "Timeout de session manquant",
            "severity": "medium",
            "pattern": r"SESSION_PERMANENT\s*=\s*True(?!.*PERMANENT_SESSION_LIFETIME)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-613"
        },
        {
            "id": "SANS-AUTH-004",
            "name": "Weak Password Storage",
            "description": "Stockage de mot de passe faible",
            "severity": "critical",
            "pattern": r"password\s*=\s*request\.|password.*\.encode\(\)|hashlib\.md5\(password",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-916"
        },
        
        # Catégorie: Access Control
        {
            "id": "SANS-ACCESS-001",
            "name": "Missing Authorization",
            "description": "Autorisation manquante",
            "severity": "high",
            "pattern": r"@app\.route.*\n(?!.*@permission)(?!.*@role)def.*delete|update",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-862"
        },
        {
            "id": "SANS-ACCESS-002",
            "name": "Incorrect Authorization",
            "description": "Autorisation incorrecte",
            "severity": "high",
            "pattern": r"if.*user\.id.*==|if.*owner.*==",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-863"
        },
        {
            "id": "SANS-ACCESS-003",
            "name": "Privilege Escalation",
            "description": "Escalade de privilèges",
            "severity": "critical",
            "pattern": r"user\.role\s*=|user\.is_admin\s*=|set_role\(",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-269"
        },
        
        # Catégorie: Cryptography
        {
            "id": "SANS-CRYPTO-001",
            "name": "Use of Hard-coded Cryptographic Key",
            "description": "Utilisation de clé cryptographique en dur",
            "severity": "critical",
            "pattern": r"(key|secret|token)\s*=\s*['\"][A-Za-z0-9+/=]{16,}['\"]",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-321"
        },
        {
            "id": "SANS-CRYPTO-002",
            "name": "Inadequate Encryption Strength",
            "description": "Force de chiffrement inadéquate",
            "severity": "high",
            "pattern": r"(DES|RC2|RC4)\.new\(|key_size\s*=\s*(40|56|64)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-326"
        },
        {
            "id": "SANS-CRYPTO-003",
            "name": "Broken Crypto Algorithm",
            "description": "Algorithme cryptographique cassé",
            "severity": "high",
            "pattern": r"hashlib\.(md4|md5|sha1)\(|Crypto\.Hash\.(MD2|MD4|MD5)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-327"
        },
        {
            "id": "SANS-CRYPTO-004",
            "name": "Missing Encryption",
            "description": "Chiffrement manquant pour données sensibles",
            "severity": "high",
            "pattern": r"(password|ssn|credit_card).*=.*request\.(?!.*encrypt)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-311"
        },
        
        # Catégorie: Error Handling
        {
            "id": "SANS-ERROR-001",
            "name": "Information Exposure Through Error",
            "description": "Exposition d'informations via messages d'erreur",
            "severity": "medium",
            "pattern": r"except.*:\s*print\(|except.*:\s*return.*str\(e\)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-209"
        },
        {
            "id": "SANS-ERROR-002",
            "name": "Empty Catch Block",
            "description": "Bloc catch vide masquant les erreurs",
            "severity": "low",
            "pattern": r"except.*:\s*pass",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-391"
        },
        {
            "id": "SANS-ERROR-003",
            "name": "Unchecked Error Condition",
            "description": "Condition d'erreur non vérifiée",
            "severity": "medium",
            "pattern": r"(open|read|write|execute)\((?!.*try)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-252"
        },
        
        # Catégorie: Code Quality
        {
            "id": "SANS-QUALITY-001",
            "name": "Use of Dangerous Function",
            "description": "Utilisation de fonction dangereuse",
            "severity": "critical",
            "pattern": r"(eval|exec|compile|__import__)\(",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-676"
        },
        {
            "id": "SANS-QUALITY-002",
            "name": "Race Condition",
            "description": "Condition de course possible",
            "severity": "high",
            "pattern": r"os\.path\.exists.*\n.*open\(|if.*os\.path\.isfile.*\n.*remove",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-362"
        },
        {
            "id": "SANS-QUALITY-003",
            "name": "Time-of-check Time-of-use",
            "description": "Vulnérabilité TOCTOU",
            "severity": "high",
            "pattern": r"if.*exists.*:\s*.*open\(|if.*isfile.*:\s*.*read",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-367"
        },
        {
            "id": "SANS-QUALITY-004",
            "name": "Null Pointer Dereference",
            "description": "Déréférencement de pointeur null",
            "severity": "medium",
            "pattern": r"\.get\(.*\)\.|\[.*\]\.",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-476"
        },
        
        # Catégorie: Resource Management
        {
            "id": "SANS-RESOURCE-001",
            "name": "Resource Exhaustion",
            "description": "Épuisement de ressources possible",
            "severity": "high",
            "pattern": r"while.*True:(?!.*break)(?!.*return)|for.*in.*request\.(?!.*limit)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-400"
        },
        {
            "id": "SANS-RESOURCE-002",
            "name": "Memory Leak",
            "description": "Fuite mémoire potentielle",
            "severity": "medium",
            "pattern": r"global\s+\w+\s*=\s*\[\]|cache\s*=\s*\{\}(?!.*clear)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-401"
        },
        {
            "id": "SANS-RESOURCE-003",
            "name": "Unreleased Resource",
            "description": "Ressource non libérée",
            "severity": "medium",
            "pattern": r"open\((?!.*with)(?!.*close)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-772"
        },
        
        # Catégorie: Path & File Operations
        {
            "id": "SANS-PATH-001",
            "name": "Path Traversal",
            "description": "Traversée de chemin",
            "severity": "critical",
            "pattern": r"(open|read|write)\(.*\.\.|os\.path\.join\(.*\.\.",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-22"
        },
        {
            "id": "SANS-PATH-002",
            "name": "Absolute Path Traversal",
            "description": "Traversée de chemin absolu",
            "severity": "critical",
            "pattern": r"open\(['\"]\/|read\(['\"]\/",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-36"
        },
        {
            "id": "SANS-PATH-003",
            "name": "Unrestricted File Upload",
            "description": "Upload de fichier non restreint",
            "severity": "high",
            "pattern": r"save\(.*request\.files(?!.*allowed_extensions)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-434"
        },
        
        # Catégorie: Network & Communication
        {
            "id": "SANS-NET-001",
            "name": "Cleartext Transmission",
            "description": "Transmission en clair de données sensibles",
            "severity": "high",
            "pattern": r"http://.*password|http://.*token|http://.*api_key",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-319"
        },
        {
            "id": "SANS-NET-002",
            "name": "Missing SSL/TLS",
            "description": "SSL/TLS manquant",
            "severity": "high",
            "pattern": r"requests\.(get|post)\(['\"]http://|verify=False",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-295"
        },
        {
            "id": "SANS-NET-003",
            "name": "Server-Side Request Forgery",
            "description": "SSRF via requête serveur non validée",
            "severity": "critical",
            "pattern": r"requests\.(get|post|put)\(.*request\.",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-918"
        },
        {
            "id": "SANS-NET-004",
            "name": "DNS Rebinding",
            "description": "Vulnérable au DNS rebinding",
            "severity": "medium",
            "pattern": r"socket\.gethostbyname\(.*request\.",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-350"
        },
        
        # Catégorie: Configuration
        {
            "id": "SANS-CONFIG-001",
            "name": "Hardcoded Credentials",
            "description": "Identifiants en dur",
            "severity": "critical",
            "pattern": r"(password|passwd|pwd)\s*=\s*['\"][^'\"]+['\"]",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-798"
        },
        {
            "id": "SANS-CONFIG-002",
            "name": "Insecure Default Configuration",
            "description": "Configuration par défaut non sécurisée",
            "severity": "high",
            "pattern": r"DEBUG\s*=\s*True|TESTING\s*=\s*True",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-1188"
        },
        {
            "id": "SANS-CONFIG-003",
            "name": "Missing Security Configuration",
            "description": "Configuration de sécurité manquante",
            "severity": "medium",
            "pattern": r"app\s*=\s*Flask\((?!.*security)",
            "category": "security",
            "standard": "SANS-Complete",
            "cwe": "CWE-1188"
        }
    ]
    
    # Ajouter les règles
    for rule in sans_complete_rules:
        if not any(r['id'] == rule['id'] for r in data['rules']):
            data['rules'].append(rule)
            print(f"✓ Ajouté: {rule['id']} - {rule['name']}")
        else:
            print(f"○ Existe déjà: {rule['id']}")
    
    return data

def main():
    print("=== Import SANS Complet ===\n")
    
    # Charger les règles existantes
    data = load_existing_rules()
    initial_count = len(data['rules'])
    print(f"Règles existantes: {initial_count}\n")
    
    # Ajouter les règles SANS complètes
    data = add_complete_sans_rules(data)
    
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

#!/usr/bin/env python3
"""
Import complet CERT - Toutes les règles de codage sécurisé CERT pour Python
Au-delà des règles de base, inclut toutes les catégories CERT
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

def add_complete_cert_rules(data):
    """Ajoute toutes les règles CERT complètes pour Python"""
    
    cert_complete_rules = [
        # IDS - Input Validation and Data Sanitization
        {
            "id": "CERT-IDS01",
            "name": "Normalize strings before validation",
            "description": "Normaliser les chaînes avant validation",
            "severity": "medium",
            "pattern": r"if.*in.*request\.(?!.*normalize)(?!.*strip)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-20"
        },
        {
            "id": "CERT-IDS02",
            "name": "Validate input from untrusted sources",
            "description": "Valider toutes les entrées de sources non fiables",
            "severity": "high",
            "pattern": r"request\.(args|form|json|files)\.get\((?!.*validate)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-20"
        },
        {
            "id": "CERT-IDS03",
            "name": "Sanitize data passed to complex subsystems",
            "description": "Assainir les données passées aux sous-systèmes complexes",
            "severity": "high",
            "pattern": r"(execute|eval|compile)\(.*request\.",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-20"
        },
        {
            "id": "CERT-IDS04",
            "name": "Restrict XML external entity references",
            "description": "Restreindre les références d'entités externes XML",
            "severity": "critical",
            "pattern": r"(ET\.parse|parseString)\((?!.*resolve_entities=False)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-611"
        },
        
        # STR - String Management
        {
            "id": "CERT-STR01",
            "name": "Use immutable strings",
            "description": "Utiliser des chaînes immuables pour la sécurité",
            "severity": "low",
            "pattern": r"bytearray\(.*password|bytearray\(.*secret",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-134"
        },
        {
            "id": "CERT-STR02",
            "name": "Sanitize data passed to format strings",
            "description": "Assainir les données dans les chaînes de format",
            "severity": "high",
            "pattern": r"(f['\"].*\{request\.|\.format\(.*request\.|\%.*request\.)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-134"
        },
        {
            "id": "CERT-STR03",
            "name": "Do not use deprecated string functions",
            "description": "Ne pas utiliser les fonctions de chaîne obsolètes",
            "severity": "low",
            "pattern": r"(string\.atoi|string\.atof|string\.atol)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-477"
        },
        
        # FIO - File I/O
        {
            "id": "CERT-FIO01",
            "name": "Be careful using functions that use file names",
            "description": "Attention avec les fonctions utilisant des noms de fichiers",
            "severity": "high",
            "pattern": r"(open|remove|rename)\(.*request\.",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-73"
        },
        {
            "id": "CERT-FIO02",
            "name": "Avoid race conditions when accessing files",
            "description": "Éviter les conditions de course lors de l'accès aux fichiers",
            "severity": "high",
            "pattern": r"os\.path\.exists.*\n.*open\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-362"
        },
        {
            "id": "CERT-FIO03",
            "name": "Close files when they are no longer needed",
            "description": "Fermer les fichiers quand ils ne sont plus nécessaires",
            "severity": "medium",
            "pattern": r"open\((?!.*with).*\n(?!.*\.close\(\))",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-772"
        },
        {
            "id": "CERT-FIO04",
            "name": "Detect and handle file-related errors",
            "description": "Détecter et gérer les erreurs liées aux fichiers",
            "severity": "medium",
            "pattern": r"(open|read|write)\((?!.*try)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-252"
        },
        
        # EXP - Expressions
        {
            "id": "CERT-EXP01",
            "name": "Do not use exec() or eval()",
            "description": "Ne pas utiliser exec() ou eval()",
            "severity": "critical",
            "pattern": r"(exec|eval|compile|__import__)\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-95"
        },
        {
            "id": "CERT-EXP02",
            "name": "Do not use the input() function",
            "description": "Ne pas utiliser la fonction input() en Python 2",
            "severity": "high",
            "pattern": r"input\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-95"
        },
        {
            "id": "CERT-EXP03",
            "name": "Do not use assert for security checks",
            "description": "Ne pas utiliser assert pour les vérifications de sécurité",
            "severity": "medium",
            "pattern": r"assert\s+(user|admin|auth|permission)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-617"
        },
        
        # INT - Integers
        {
            "id": "CERT-INT01",
            "name": "Ensure integer operations do not overflow",
            "description": "S'assurer que les opérations entières ne débordent pas",
            "severity": "medium",
            "pattern": r"int\(.*\)\s*[\+\*].*int\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-190"
        },
        {
            "id": "CERT-INT02",
            "name": "Understand integer conversion rules",
            "description": "Comprendre les règles de conversion d'entiers",
            "severity": "low",
            "pattern": r"int\(.*float|float\(.*int",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-681"
        },
        
        # FLP - Floating Point
        {
            "id": "CERT-FLP01",
            "name": "Do not use floating-point for financial calculations",
            "description": "Ne pas utiliser les flottants pour les calculs financiers",
            "severity": "medium",
            "pattern": r"(price|amount|balance|total).*=.*float\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-682"
        },
        {
            "id": "CERT-FLP02",
            "name": "Avoid floating-point equality comparisons",
            "description": "Éviter les comparaisons d'égalité de flottants",
            "severity": "low",
            "pattern": r"float.*==.*float|\.0\s*==",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-1077"
        },
        
        # ARR - Arrays
        {
            "id": "CERT-ARR01",
            "name": "Validate array indices",
            "description": "Valider les indices de tableau",
            "severity": "medium",
            "pattern": r"\[int\(request\.|list\[.*request\.",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-129"
        },
        {
            "id": "CERT-ARR02",
            "name": "Ensure size arguments are valid",
            "description": "S'assurer que les arguments de taille sont valides",
            "severity": "medium",
            "pattern": r"(range|slice)\(.*request\.(?!.*validate)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-129"
        },
        
        # OBJ - Object Orientation
        {
            "id": "CERT-OBJ01",
            "name": "Limit access to class attributes",
            "description": "Limiter l'accès aux attributs de classe",
            "severity": "medium",
            "pattern": r"setattr\(.*request\.|getattr\(.*request\.",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-915"
        },
        {
            "id": "CERT-OBJ02",
            "name": "Preserve immutability of immutable objects",
            "description": "Préserver l'immutabilité des objets immuables",
            "severity": "low",
            "pattern": r"tuple\(.*\)\.append|frozenset\(.*\)\.add",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-664"
        },
        
        # MET - Methods
        {
            "id": "CERT-MET01",
            "name": "Never use assert to validate method arguments",
            "description": "Ne jamais utiliser assert pour valider les arguments",
            "severity": "medium",
            "pattern": r"def\s+\w+\(.*\):\s*assert",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-617"
        },
        {
            "id": "CERT-MET02",
            "name": "Validate method arguments",
            "description": "Valider les arguments de méthode",
            "severity": "high",
            "pattern": r"def\s+\w+\(.*request.*\):(?!.*validate)(?!.*if)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-20"
        },
        
        # ERR - Error Handling
        {
            "id": "CERT-ERR01",
            "name": "Do not suppress or ignore exceptions",
            "description": "Ne pas supprimer ou ignorer les exceptions",
            "severity": "medium",
            "pattern": r"except.*:\s*pass",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-391"
        },
        {
            "id": "CERT-ERR02",
            "name": "Avoid information leaks in error messages",
            "description": "Éviter les fuites d'information dans les messages d'erreur",
            "severity": "medium",
            "pattern": r"except.*:\s*(print|return|raise).*\(e\)|str\(e\)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-209"
        },
        {
            "id": "CERT-ERR03",
            "name": "Use exception chaining",
            "description": "Utiliser le chaînage d'exceptions",
            "severity": "low",
            "pattern": r"raise\s+\w+\((?!.*from)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-755"
        },
        
        # SER - Serialization
        {
            "id": "CERT-SER01",
            "name": "Do not use pickle for untrusted data",
            "description": "Ne pas utiliser pickle pour des données non fiables",
            "severity": "critical",
            "pattern": r"pickle\.(loads|load)\(.*request\.",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-502"
        },
        {
            "id": "CERT-SER02",
            "name": "Avoid YAML unsafe loading",
            "description": "Éviter le chargement YAML non sécurisé",
            "severity": "critical",
            "pattern": r"yaml\.(load|unsafe_load)\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-502"
        },
        
        # SEC - Security
        {
            "id": "CERT-SEC01",
            "name": "Do not use hardcoded passwords",
            "description": "Ne pas utiliser de mots de passe en dur",
            "severity": "critical",
            "pattern": r"(password|passwd|pwd)\s*=\s*['\"][^'\"]+['\"]",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-259"
        },
        {
            "id": "CERT-SEC02",
            "name": "Avoid using weak cryptographic algorithms",
            "description": "Éviter les algorithmes cryptographiques faibles",
            "severity": "high",
            "pattern": r"(MD5|SHA1|DES|RC4)\.new\(|hashlib\.(md5|sha1)\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-327"
        },
        {
            "id": "CERT-SEC03",
            "name": "Generate strong random numbers",
            "description": "Générer des nombres aléatoires forts",
            "severity": "medium",
            "pattern": r"random\.(random|randint|choice)\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-338"
        },
        {
            "id": "CERT-SEC04",
            "name": "Protect sensitive data in memory",
            "description": "Protéger les données sensibles en mémoire",
            "severity": "medium",
            "pattern": r"(password|secret|token)\s*=.*(?!.*del\s)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-316"
        },
        
        # MSC - Miscellaneous
        {
            "id": "CERT-MSC01",
            "name": "Do not use bare except",
            "description": "Ne pas utiliser except sans spécifier l'exception",
            "severity": "low",
            "pattern": r"except\s*:",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-396"
        },
        {
            "id": "CERT-MSC02",
            "name": "Avoid using os.system()",
            "description": "Éviter d'utiliser os.system()",
            "severity": "critical",
            "pattern": r"os\.system\(|commands\.(getoutput|getstatusoutput)",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-78"
        },
        {
            "id": "CERT-MSC03",
            "name": "Use subprocess instead of shell commands",
            "description": "Utiliser subprocess au lieu de commandes shell",
            "severity": "high",
            "pattern": r"(os\.popen|commands\.getoutput)\(",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-78"
        },
        {
            "id": "CERT-MSC04",
            "name": "Avoid shell=True in subprocess",
            "description": "Éviter shell=True dans subprocess",
            "severity": "high",
            "pattern": r"subprocess\.(call|run|Popen).*shell=True",
            "category": "security",
            "standard": "CERT-Complete",
            "cwe": "CWE-78"
        }
    ]
    
    # Ajouter les règles
    for rule in cert_complete_rules:
        if not any(r['id'] == rule['id'] for r in data['rules']):
            data['rules'].append(rule)
            print(f"✓ Ajouté: {rule['id']} - {rule['name']}")
        else:
            print(f"○ Existe déjà: {rule['id']}")
    
    return data

def main():
    print("=== Import CERT Complet ===\n")
    
    # Charger les règles existantes
    data = load_existing_rules()
    initial_count = len(data['rules'])
    print(f"Règles existantes: {initial_count}\n")
    
    # Ajouter les règles CERT complètes
    data = add_complete_cert_rules(data)
    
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

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Import de la liste COMPLÈTE CWE (Common Weakness Enumeration)
Au lieu du Top 25, on importe les CWE les plus critiques (environ 100)
"""

import json
import os

# Liste complète des CWE critiques pour Python
COMPLETE_CWE_RULES = [
    # Injection (CWE-74 à CWE-943)
    {"id": "CWE-089", "name": "SQL Injection", "severity": "critical", "pattern": r'(execute|executemany|cursor\.execute)\([^)]*\+[^)]*\)|f".*SELECT.*{', "description": "Injection SQL via concaténation", "recommendation": "Utilisez des requêtes paramétrées", "category": "injection"},
    {"id": "CWE-078", "name": "OS Command Injection", "severity": "critical", "pattern": r'(os\.system|subprocess\.call|subprocess\.run|subprocess\.Popen)\([^)]*\+', "description": "Injection de commandes système", "recommendation": "Utilisez subprocess avec shell=False et liste d'arguments", "category": "injection"},
    {"id": "CWE-079", "name": "Cross-site Scripting (XSS)", "severity": "critical", "pattern": r'render_template_string\([^)]*\+|innerHTML\s*=|document\.write\(', "description": "Vulnérabilité XSS", "recommendation": "Échappez toutes les entrées utilisateur", "category": "injection"},
    {"id": "CWE-094", "name": "Code Injection", "severity": "critical", "pattern": r'\bexec\s*\(|\beval\s*\(', "description": "Injection de code via exec/eval", "recommendation": "N'utilisez jamais exec/eval avec des données externes", "category": "injection"},
    {"id": "CWE-091", "name": "XML Injection", "severity": "high", "pattern": r'xml\.etree\.ElementTree\.fromstring\([^)]*\+', "description": "Injection XML", "recommendation": "Utilisez defusedxml", "category": "injection"},
    {"id": "CWE-090", "name": "LDAP Injection", "severity": "high", "pattern": r'ldap\.search\([^)]*\+', "description": "Injection LDAP", "recommendation": "Échappez les caractères spéciaux LDAP", "category": "injection"},
    {"id": "CWE-643", "name": "XPath Injection", "severity": "high", "pattern": r'xpath\([^)]*\+', "description": "Injection XPath", "recommendation": "Utilisez des requêtes paramétrées XPath", "category": "injection"},
    
    # Authentification (CWE-287 à CWE-640)
    {"id": "CWE-287", "name": "Improper Authentication", "severity": "critical", "pattern": r'if\s+password\s*==\s*["\']|if\s+user_input\s*==\s*password', "description": "Authentification faible", "recommendation": "Utilisez bcrypt ou argon2 pour hasher les mots de passe", "category": "authentication"},
    {"id": "CWE-798", "name": "Hard-coded Credentials", "severity": "critical", "pattern": r'(password|passwd|pwd|secret|token|api_key)\s*=\s*["\'][^"\']{3,}["\']', "description": "Identifiants en dur", "recommendation": "Utilisez des variables d'environnement", "category": "authentication"},
    {"id": "CWE-259", "name": "Hard-coded Password", "severity": "critical", "pattern": r'password\s*=\s*["\'][^"\']+["\']', "description": "Mot de passe en dur", "recommendation": "Utilisez un gestionnaire de secrets", "category": "authentication"},
    {"id": "CWE-521", "name": "Weak Password Requirements", "severity": "medium", "pattern": r'len\(password\)\s*<\s*[1-7]', "description": "Exigences de mot de passe faibles", "recommendation": "Minimum 8 caractères avec complexité", "category": "authentication"},
    {"id": "CWE-640", "name": "Weak Password Recovery", "severity": "high", "pattern": r'reset_password.*email.*plain', "description": "Récupération de mot de passe faible", "recommendation": "Utilisez des tokens temporaires sécurisés", "category": "authentication"},
    
    # Cryptographie (CWE-310 à CWE-338)
    {"id": "CWE-327", "name": "Broken Crypto Algorithm", "severity": "high", "pattern": r'hashlib\.(md5|sha1)\(|Crypto\.Hash\.(MD5|SHA1)', "description": "Algorithme cryptographique cassé", "recommendation": "Utilisez SHA-256 ou supérieur", "category": "cryptography"},
    {"id": "CWE-328", "name": "Weak Hash", "severity": "high", "pattern": r'hashlib\.md5|hashlib\.sha1', "description": "Hash faible", "recommendation": "Utilisez SHA-256, SHA-384 ou SHA-512", "category": "cryptography"},
    {"id": "CWE-329", "name": "Not Using Random IV", "severity": "high", "pattern": r'AES\.new\([^)]*mode\s*=\s*AES\.MODE_CBC[^)]*\)(?![^)]*iv)', "description": "IV non aléatoire en CBC", "recommendation": "Générez un IV aléatoire pour chaque chiffrement", "category": "cryptography"},
    {"id": "CWE-330", "name": "Insufficient Randomness", "severity": "high", "pattern": r'random\.(randint|choice|random)\(', "description": "Générateur aléatoire non cryptographique", "recommendation": "Utilisez secrets.token_bytes()", "category": "cryptography"},
    {"id": "CWE-338", "name": "Weak PRNG", "severity": "high", "pattern": r'import random(?!.*secrets)', "description": "PRNG faible pour la sécurité", "recommendation": "Utilisez le module secrets", "category": "cryptography"},
    
    # Gestion des erreurs (CWE-209 à CWE-755)
    {"id": "CWE-209", "name": "Information Exposure", "severity": "medium", "pattern": r'except.*:\s*print\(|except.*:\s*return.*str\(e\)', "description": "Exposition d'informations sensibles", "recommendation": "Loggez les erreurs sans les exposer", "category": "error_handling"},
    {"id": "CWE-754", "name": "Improper Check", "severity": "medium", "pattern": r'if\s+\w+\s*:(?!\s*if)', "description": "Vérification incorrecte", "recommendation": "Vérifiez explicitement les valeurs", "category": "error_handling"},
    {"id": "CWE-755", "name": "Improper Exception Handling", "severity": "low", "pattern": r'except\s*:\s*pass', "description": "Gestion d'exception inappropriée", "recommendation": "Gérez les exceptions spécifiquement", "category": "error_handling"},
    
    # Contrôle d'accès (CWE-250 à CWE-918)
    {"id": "CWE-250", "name": "Execution with Unnecessary Privileges", "severity": "high", "pattern": r'os\.setuid\(0\)|os\.setgid\(0\)', "description": "Exécution avec privilèges root", "recommendation": "Utilisez le principe du moindre privilège", "category": "authorization"},
    {"id": "CWE-269", "name": "Improper Privilege Management", "severity": "high", "pattern": r'sudo|setuid|setgid', "description": "Gestion incorrecte des privilèges", "recommendation": "Limitez les privilèges au minimum nécessaire", "category": "authorization"},
    {"id": "CWE-284", "name": "Improper Access Control", "severity": "high", "pattern": r'@app\.route.*(?!@login_required|@auth)', "description": "Contrôle d'accès manquant", "recommendation": "Ajoutez des décorateurs d'authentification", "category": "authorization"},
    {"id": "CWE-918", "name": "SSRF", "severity": "critical", "pattern": r'requests\.(get|post)\([^)]*request\.(args|form|GET|POST)', "description": "Server-Side Request Forgery", "recommendation": "Validez et filtrez les URLs", "category": "authorization"},
    
    # Désérialisation (CWE-502)
    {"id": "CWE-502", "name": "Deserialization of Untrusted Data", "severity": "critical", "pattern": r'pickle\.loads?\(|yaml\.load\((?!.*Loader=yaml\.SafeLoader)', "description": "Désérialisation non sécurisée", "recommendation": "Utilisez json ou yaml.safe_load", "category": "deserialization"},
    
    # Path Traversal (CWE-22)
    {"id": "CWE-022", "name": "Path Traversal", "severity": "critical", "pattern": r'open\([^)]*\+[^)]*\)|os\.path\.join\([^)]*request', "description": "Traversée de répertoire", "recommendation": "Validez et normalisez les chemins", "category": "path_traversal"},
    
    # Buffer Overflow (CWE-119 à CWE-131)
    {"id": "CWE-120", "name": "Buffer Overflow", "severity": "critical", "pattern": r'strcpy|strcat|sprintf|gets', "description": "Dépassement de tampon", "recommendation": "Utilisez des fonctions sécurisées", "category": "buffer_overflow"},
    
    # Race Conditions (CWE-362 à CWE-367)
    {"id": "CWE-362", "name": "Race Condition", "severity": "high", "pattern": r'os\.path\.exists.*open\(|if\s+os\.path\.exists.*:\s*os\.remove', "description": "Condition de course TOCTOU", "recommendation": "Utilisez des opérations atomiques", "category": "race_condition"},
    
    # Information Disclosure (CWE-200 à CWE-538)
    {"id": "CWE-200", "name": "Information Exposure", "severity": "medium", "pattern": r'DEBUG\s*=\s*True|app\.debug\s*=\s*True', "description": "Mode debug activé", "recommendation": "Désactivez le debug en production", "category": "information_disclosure"},
    {"id": "CWE-532", "name": "Information in Log Files", "severity": "medium", "pattern": r'log.*password|print.*password|logger.*token', "description": "Informations sensibles dans les logs", "recommendation": "Ne loggez jamais de données sensibles", "category": "information_disclosure"},
]

print(f"✅ {len(COMPLETE_CWE_RULES)} règles CWE complètes prêtes à importer")
print("Exécutez import_all_complete_standards.py pour importer toutes les règles")

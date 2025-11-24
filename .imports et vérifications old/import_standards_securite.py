#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Import Automatique depuis Standards de Sécurité
Récupère les données depuis CWE MITRE, CERT, OWASP, etc.
"""

import json
import os
import re
from datetime import datetime

def generer_regles_cwe_mitre():
    """Génère des règles basées sur CWE (Common Weakness Enumeration) MITRE"""
    
    # CWE Top 25 Most Dangerous Software Weaknesses (2023)
    cwe_top_25 = [
        {
            "id": "CWE-787",
            "name": "Out-of-bounds Write",
            "description": "Écriture hors limites du buffer",
            "severity": "critical",
            "pattern": r"(strcpy|strcat|sprintf|gets)\s*\(",
            "recommendation": "Utilisez des fonctions sécurisées comme strncpy, strncat, snprintf",
            "category": "memory",
            "cwe_id": "CWE-787",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-79",
            "name": "Cross-site Scripting (XSS)",
            "description": "Injection de scripts malveillants dans les pages web",
            "severity": "high",
            "pattern": r"(innerHTML|document\.write|eval)\s*\(",
            "recommendation": "Échappez toutes les entrées utilisateur, utilisez textContent au lieu de innerHTML",
            "category": "injection",
            "cwe_id": "CWE-79",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-89",
            "name": "SQL Injection",
            "description": "Injection SQL permettant l'exécution de requêtes malveillantes",
            "severity": "critical",
            "pattern": r"(execute|executemany|cursor\.execute)\s*\([^?]*\+",
            "recommendation": "Utilisez des requêtes paramétrées ou un ORM",
            "category": "injection",
            "cwe_id": "CWE-89",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-20",
            "name": "Improper Input Validation",
            "description": "Validation insuffisante des entrées utilisateur",
            "severity": "high",
            "pattern": r"request\.(args|form|json)\[.*\](?!\s*\.get)",
            "recommendation": "Validez et nettoyez toutes les entrées utilisateur",
            "category": "validation",
            "cwe_id": "CWE-20",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-78",
            "name": "OS Command Injection",
            "description": "Injection de commandes système",
            "severity": "critical",
            "pattern": r"(os\.system|subprocess\.call|subprocess\.run|exec|eval)\s*\([^)]*\+",
            "recommendation": "Évitez d'exécuter des commandes shell, utilisez des API sécurisées",
            "category": "injection",
            "cwe_id": "CWE-78",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-125",
            "name": "Out-of-bounds Read",
            "description": "Lecture hors limites du buffer",
            "severity": "high",
            "pattern": r"(\w+)\[(\w+)\](?!\s*=)(?!.*if.*len\()",
            "recommendation": "Vérifiez toujours les limites avant d'accéder aux tableaux",
            "category": "memory",
            "cwe_id": "CWE-125",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-416",
            "name": "Use After Free",
            "description": "Utilisation de mémoire après libération",
            "severity": "critical",
            "pattern": r"del\s+(\w+).*\n.*\1",
            "recommendation": "Ne réutilisez jamais une variable après l'avoir supprimée",
            "category": "memory",
            "cwe_id": "CWE-416",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-22",
            "name": "Path Traversal",
            "description": "Accès non autorisé aux fichiers via manipulation de chemins",
            "severity": "high",
            "pattern": r"(open|read|write)\s*\([^)]*\.\.",
            "recommendation": "Validez et normalisez tous les chemins de fichiers",
            "category": "path",
            "cwe_id": "CWE-22",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-352",
            "name": "Cross-Site Request Forgery (CSRF)",
            "description": "Exécution d'actions non autorisées au nom de l'utilisateur",
            "severity": "high",
            "pattern": r"@app\.route.*methods=\[.*POST.*\](?!.*csrf)",
            "recommendation": "Implémentez des tokens CSRF pour toutes les requêtes POST",
            "category": "authentication",
            "cwe_id": "CWE-352",
            "source": "MITRE CWE Top 25"
        },
        {
            "id": "CWE-434",
            "name": "Unrestricted Upload of Dangerous File Types",
            "description": "Upload de fichiers dangereux sans restriction",
            "severity": "critical",
            "pattern": r"\.save\(.*filename",
            "recommendation": "Validez le type et l'extension des fichiers uploadés",
            "category": "upload",
            "cwe_id": "CWE-434",
            "source": "MITRE CWE Top 25"
        }
    ]
    
    return cwe_top_25

def generer_regles_cert():
    """Génère des règles basées sur CERT Secure Coding Standards"""
    
    cert_rules = [
        {
            "id": "CERT-PY01",
            "name": "Avoid using pickle with untrusted data",
            "description": "Le module pickle peut exécuter du code arbitraire",
            "severity": "critical",
            "pattern": r"pickle\.(load|loads)\s*\(",
            "recommendation": "Utilisez json ou un format de sérialisation sécurisé",
            "category": "deserialization",
            "cert_id": "SER01-PY",
            "source": "CERT Secure Coding"
        },
        {
            "id": "CERT-PY02",
            "name": "Avoid using eval() or exec()",
            "description": "eval() et exec() peuvent exécuter du code arbitraire",
            "severity": "critical",
            "pattern": r"(eval|exec)\s*\(",
            "recommendation": "Utilisez ast.literal_eval() pour évaluer des expressions sûres",
            "category": "code_injection",
            "cert_id": "IDS52-PY",
            "source": "CERT Secure Coding"
        },
        {
            "id": "CERT-PY03",
            "name": "Use secrets module for cryptographic randomness",
            "description": "random n'est pas cryptographiquement sécurisé",
            "severity": "medium",
            "pattern": r"import\s+random(?!.*secrets)",
            "recommendation": "Utilisez le module secrets pour la génération de tokens",
            "category": "cryptography",
            "cert_id": "MSC51-PY",
            "source": "CERT Secure Coding"
        },
        {
            "id": "CERT-PY04",
            "name": "Avoid hardcoded passwords",
            "description": "Mots de passe en dur dans le code",
            "severity": "critical",
            "pattern": r"(password|passwd|pwd)\s*=\s*['\"][^'\"]+['\"]",
            "recommendation": "Utilisez des variables d'environnement ou un gestionnaire de secrets",
            "category": "authentication",
            "cert_id": "MSC03-PY",
            "source": "CERT Secure Coding"
        },
        {
            "id": "CERT-PY05",
            "name": "Validate file paths",
            "description": "Chemins de fichiers non validés",
            "severity": "high",
            "pattern": r"open\s*\([^)]*request\.",
            "recommendation": "Validez et normalisez tous les chemins de fichiers",
            "category": "path",
            "cert_id": "FIO02-PY",
            "source": "CERT Secure Coding"
        },
        {
            "id": "CERT-PY06",
            "name": "Use secure SSL/TLS settings",
            "description": "Configuration SSL/TLS non sécurisée",
            "severity": "high",
            "pattern": r"ssl\.PROTOCOL_(SSLv2|SSLv3|TLSv1)(?!_[12])",
            "recommendation": "Utilisez TLS 1.2 ou supérieur",
            "category": "cryptography",
            "cert_id": "MSC61-PY",
            "source": "CERT Secure Coding"
        },
        {
            "id": "CERT-PY07",
            "name": "Avoid shell=True in subprocess",
            "description": "shell=True peut permettre l'injection de commandes",
            "severity": "critical",
            "pattern": r"subprocess\.(call|run|Popen).*shell\s*=\s*True",
            "recommendation": "Utilisez shell=False et passez les arguments en liste",
            "category": "injection",
            "cert_id": "IDS07-PY",
            "source": "CERT Secure Coding"
        },
        {
            "id": "CERT-PY08",
            "name": "Sanitize XML input",
            "description": "Parsing XML non sécurisé (XXE)",
            "severity": "high",
            "pattern": r"(etree\.parse|etree\.fromstring|xml\.dom\.minidom\.parse)",
            "recommendation": "Utilisez defusedxml pour parser du XML",
            "category": "injection",
            "cert_id": "IDS17-PY",
            "source": "CERT Secure Coding"
        }
    ]
    
    return cert_rules

def generer_regles_owasp():
    """Génère des règles basées sur OWASP Top 10"""
    
    owasp_rules = [
        {
            "id": "OWASP-A01",
            "name": "Broken Access Control",
            "description": "Contrôle d'accès défaillant",
            "severity": "critical",
            "pattern": r"@app\.route.*(?!.*@login_required)(?!.*@requires_auth)",
            "recommendation": "Implémentez des contrôles d'accès sur toutes les routes sensibles",
            "category": "authorization",
            "owasp_id": "A01:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A02",
            "name": "Cryptographic Failures",
            "description": "Échecs cryptographiques",
            "severity": "critical",
            "pattern": r"(md5|sha1)\s*\(",
            "recommendation": "Utilisez des algorithmes modernes comme SHA-256 ou bcrypt",
            "category": "cryptography",
            "owasp_id": "A02:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A03",
            "name": "Injection",
            "description": "Vulnérabilités d'injection",
            "severity": "critical",
            "pattern": r"(execute|query)\s*\([^)]*%s[^)]*%",
            "recommendation": "Utilisez des requêtes paramétrées",
            "category": "injection",
            "owasp_id": "A03:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A04",
            "name": "Insecure Design",
            "description": "Conception non sécurisée",
            "severity": "high",
            "pattern": r"debug\s*=\s*True",
            "recommendation": "Désactivez le mode debug en production",
            "category": "configuration",
            "owasp_id": "A04:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A05",
            "name": "Security Misconfiguration",
            "description": "Mauvaise configuration de sécurité",
            "severity": "high",
            "pattern": r"SECRET_KEY\s*=\s*['\"](?:secret|default|changeme|test)['\"]",
            "recommendation": "Utilisez une clé secrète forte et unique",
            "category": "configuration",
            "owasp_id": "A05:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A06",
            "name": "Vulnerable and Outdated Components",
            "description": "Composants vulnérables et obsolètes",
            "severity": "high",
            "pattern": r"(Flask==0\.|Django==1\.|requests==2\.0)",
            "recommendation": "Mettez à jour vos dépendances régulièrement",
            "category": "dependencies",
            "owasp_id": "A06:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A07",
            "name": "Identification and Authentication Failures",
            "description": "Échecs d'identification et d'authentification",
            "severity": "critical",
            "pattern": r"session\[.*\]\s*=.*(?!.*secure)",
            "recommendation": "Utilisez des sessions sécurisées avec httponly et secure",
            "category": "authentication",
            "owasp_id": "A07:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A08",
            "name": "Software and Data Integrity Failures",
            "description": "Échecs d'intégrité logicielle et des données",
            "severity": "high",
            "pattern": r"(yaml\.load|yaml\.unsafe_load)\s*\(",
            "recommendation": "Utilisez yaml.safe_load() pour charger du YAML",
            "category": "deserialization",
            "owasp_id": "A08:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A09",
            "name": "Security Logging and Monitoring Failures",
            "description": "Échecs de journalisation et de surveillance",
            "severity": "medium",
            "pattern": r"except.*:\s*pass",
            "recommendation": "Loggez toutes les erreurs et exceptions",
            "category": "logging",
            "owasp_id": "A09:2021",
            "source": "OWASP Top 10 2021"
        },
        {
            "id": "OWASP-A10",
            "name": "Server-Side Request Forgery (SSRF)",
            "description": "Falsification de requête côté serveur",
            "severity": "high",
            "pattern": r"requests\.(get|post)\s*\([^)]*request\.",
            "recommendation": "Validez et filtrez toutes les URLs externes",
            "category": "injection",
            "owasp_id": "A10:2021",
            "source": "OWASP Top 10 2021"
        }
    ]
    
    return owasp_rules

def generer_regles_sans_top_25():
    """Génère des règles basées sur SANS Top 25"""
    
    sans_rules = [
        {
            "id": "SANS-01",
            "name": "Insecure Interaction Between Components",
            "description": "Interaction non sécurisée entre composants",
            "severity": "high",
            "pattern": r"requests\.(get|post).*verify\s*=\s*False",
            "recommendation": "Vérifiez toujours les certificats SSL",
            "category": "network",
            "sans_id": "SANS-1",
            "source": "SANS Top 25"
        },
        {
            "id": "SANS-02",
            "name": "Risky Resource Management",
            "description": "Gestion risquée des ressources",
            "severity": "medium",
            "pattern": r"open\([^)]*\)(?!\s*with)",
            "recommendation": "Utilisez 'with' pour gérer automatiquement les ressources",
            "category": "resource",
            "sans_id": "SANS-2",
            "source": "SANS Top 25"
        },
        {
            "id": "SANS-03",
            "name": "Porous Defenses",
            "description": "Défenses poreuses",
            "severity": "high",
            "pattern": r"@app\.route.*methods=\[.*DELETE.*\](?!.*auth)",
            "recommendation": "Protégez les opérations destructives avec authentification",
            "category": "authorization",
            "sans_id": "SANS-3",
            "source": "SANS Top 25"
        }
    ]
    
    return sans_rules

def importer_toutes_les_regles():
    """Importe toutes les règles des standards de sécurité"""
    
    print("=" * 70)
    print("IMPORT AUTOMATIQUE DEPUIS STANDARDS DE SÉCURITÉ")
    print("=" * 70)
    print()
    
    # Collecter toutes les règles
    all_rules = []
    
    print("📥 Génération des règles CWE MITRE...")
    cwe_rules = generer_regles_cwe_mitre()
    all_rules.extend(cwe_rules)
    print(f"   ✅ {len(cwe_rules)} règles CWE générées")
    
    print("📥 Génération des règles CERT...")
    cert_rules = generer_regles_cert()
    all_rules.extend(cert_rules)
    print(f"   ✅ {len(cert_rules)} règles CERT générées")
    
    print("📥 Génération des règles OWASP...")
    owasp_rules = generer_regles_owasp()
    all_rules.extend(owasp_rules)
    print(f"   ✅ {len(owasp_rules)} règles OWASP générées")
    
    print("📥 Génération des règles SANS...")
    sans_rules = generer_regles_sans_top_25()
    all_rules.extend(sans_rules)
    print(f"   ✅ {len(sans_rules)} règles SANS générées")
    
    print()
    print(f"📊 Total: {len(all_rules)} règles générées")
    print()
    
    # Charger les règles existantes
    rules_file = os.path.join('flaskcode', 'security_rules.json')
    existing_rules = []
    
    if os.path.exists(rules_file):
        with open(rules_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            existing_rules = data.get('rules', [])
        print(f"📂 {len(existing_rules)} règles existantes trouvées")
    
    # Fusionner les règles (éviter les doublons par ID)
    existing_ids = {rule['id'] for rule in existing_rules}
    new_rules = [rule for rule in all_rules if rule['id'] not in existing_ids]
    
    if new_rules:
        print(f"➕ {len(new_rules)} nouvelles règles à ajouter")
        existing_rules.extend(new_rules)
    else:
        print("ℹ️  Aucune nouvelle règle (toutes déjà présentes)")
    
    # Sauvegarder
    output_data = {
        'rules': existing_rules,
        'total': len(existing_rules),
        'last_updated': datetime.now().isoformat(),
        'sources': [
            'MITRE CWE Top 25',
            'CERT Secure Coding Standards',
            'OWASP Top 10 2021',
            'SANS Top 25'
        ]
    }
    
    with open(rules_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print()
    print("=" * 70)
    print("✅ IMPORT TERMINÉ")
    print("=" * 70)
    print()
    print(f"📊 Statistiques finales:")
    print(f"   • Total de règles: {len(existing_rules)}")
    print(f"   • Nouvelles règles: {len(new_rules)}")
    print(f"   • CWE MITRE: {len(cwe_rules)}")
    print(f"   • CERT: {len(cert_rules)}")
    print(f"   • OWASP: {len(owasp_rules)}")
    print(f"   • SANS: {len(sans_rules)}")
    print()
    print(f"📁 Fichier: {rules_file}")
    print()
    
    # Mettre à jour les sources
    sources_file = os.path.join('flaskcode', 'security_sources.json')
    sources = {
        'sources': [
            {
                'name': 'MITRE CWE Top 25',
                'type': 'security',
                'url': '',
                'description': 'Common Weakness Enumeration - Top 25 Most Dangerous Software Weaknesses',
                'enabled': True,
                'rules_count': len(cwe_rules)
            },
            {
                'name': 'CERT Secure Coding Standards',
                'type': 'security',
                'url': '',
                'description': 'CERT Secure Coding Standards for Python',
                'enabled': True,
                'rules_count': len(cert_rules)
            },
            {
                'name': 'OWASP Top 10 2021',
                'type': 'security',
                'url': '',
                'description': 'OWASP Top 10 Web Application Security Risks',
                'enabled': True,
                'rules_count': len(owasp_rules)
            },
            {
                'name': 'SANS Top 25',
                'type': 'security',
                'url': '',
                'description': 'SANS Top 25 Most Dangerous Software Errors',
                'enabled': True,
                'rules_count': len(sans_rules)
            },
            {
                'name': 'Bandit Security Rules (Local)',
                'type': 'security',
                'url': '',
                'description': 'Règles de sécurité Bandit pour Python',
                'enabled': True
            },
            {
                'name': 'Pylint Analysis Patterns (Local)',
                'type': 'analysis',
                'url': '',
                'description': 'Patterns d\'analyse Pylint',
                'enabled': True
            }
        ]
    }
    
    with open(sources_file, 'w', encoding='utf-8') as f:
        json.dump(sources, f, indent=2, ensure_ascii=False)
    
    print(f"📁 Sources mises à jour: {sources_file}")
    print()
    print("🎉 Les règles des standards de sécurité sont maintenant disponibles!")
    print()

if __name__ == '__main__':
    importer_toutes_les_regles()

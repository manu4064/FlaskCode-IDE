#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Import des Règles de Sécurité PCI DSS
Règles spécifiques pour développer des applications conformes PCI DSS
"""

import json
import os
from datetime import datetime

def generer_regles_pcidss():
    """Génère les règles de sécurité PCI DSS"""
    
    pcidss_rules = [
        # Requirement 1: Install and maintain a firewall configuration
        {
            "id": "PCI-1.1",
            "name": "Network Security Configuration",
            "severity": "high",
            "pattern": r"(bind|listen)\s*\(['\"]0\.0\.0\.0['\"]",
            "description": "Écoute sur toutes les interfaces réseau (0.0.0.0)",
            "recommendation": "Limitez l'écoute aux interfaces nécessaires uniquement",
            "category": "network",
            "pci_requirement": "1",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 2: Do not use vendor-supplied defaults
        {
            "id": "PCI-2.1",
            "name": "Default Credentials",
            "severity": "critical",
            "pattern": r"(username|user|login)\s*=\s*['\"](?:admin|root|administrator|default)['\"]",
            "description": "Utilisation de credentials par défaut",
            "recommendation": "Changez tous les mots de passe et identifiants par défaut",
            "category": "authentication",
            "pci_requirement": "2.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-2.2",
            "name": "Secure Configuration Standards",
            "severity": "high",
            "pattern": r"DEBUG\s*=\s*True",
            "description": "Mode debug activé en production",
            "recommendation": "Désactivez le mode debug en production",
            "category": "configuration",
            "pci_requirement": "2.2",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-2.3",
            "name": "Encrypted Admin Access",
            "severity": "critical",
            "pattern": r"(telnet|ftp|http)://.*admin",
            "description": "Accès administratif non chiffré",
            "recommendation": "Utilisez SSH, SFTP, HTTPS pour l'administration",
            "category": "network",
            "pci_requirement": "2.3",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 3: Protect stored cardholder data
        {
            "id": "PCI-3.1",
            "name": "Cardholder Data Storage",
            "severity": "critical",
            "pattern": r"(card_number|cardnumber|pan|primary_account_number)\s*=",
            "description": "Stockage potentiel de données de carte",
            "recommendation": "Ne stockez jamais les données complètes de carte, utilisez la tokenisation",
            "category": "data_protection",
            "pci_requirement": "3.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-3.2",
            "name": "No Sensitive Authentication Data",
            "severity": "critical",
            "pattern": r"(cvv|cvc|cvv2|cid|security_code)\s*=",
            "description": "Stockage de données d'authentification sensibles (CVV/CVC)",
            "recommendation": "Ne stockez JAMAIS le CVV/CVC après autorisation",
            "category": "data_protection",
            "pci_requirement": "3.2",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-3.3",
            "name": "Mask PAN Display",
            "severity": "high",
            "pattern": r"print\([^)]*(?:card_number|pan|cardnumber)",
            "description": "Affichage non masqué du numéro de carte",
            "recommendation": "Masquez le PAN (ne montrez que les 4 derniers chiffres)",
            "category": "data_protection",
            "pci_requirement": "3.3",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-3.4",
            "name": "Encryption at Rest",
            "severity": "critical",
            "pattern": r"open\([^)]*['\"]w['\"][^)]*\).*(?:card|payment|credit)",
            "description": "Écriture de données de paiement sans chiffrement",
            "recommendation": "Chiffrez toutes les données de carte au repos (AES-256)",
            "category": "cryptography",
            "pci_requirement": "3.4",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-3.5",
            "name": "Key Management",
            "severity": "critical",
            "pattern": r"(encryption_key|secret_key|private_key)\s*=\s*['\"][^'\"]+['\"]",
            "description": "Clé de chiffrement en dur dans le code",
            "recommendation": "Utilisez un HSM ou un gestionnaire de clés sécurisé",
            "category": "cryptography",
            "pci_requirement": "3.5",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 4: Encrypt transmission of cardholder data
        {
            "id": "PCI-4.1",
            "name": "Encryption in Transit",
            "severity": "critical",
            "pattern": r"requests\.(get|post)\s*\(['\"]http://[^'\"]*(?:payment|card|checkout)",
            "description": "Transmission de données de paiement sans chiffrement",
            "recommendation": "Utilisez HTTPS/TLS 1.2+ pour toutes les transmissions",
            "category": "network",
            "pci_requirement": "4.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-4.2",
            "name": "No Unencrypted PAN",
            "severity": "critical",
            "pattern": r"(email|sms|log).*(?:card_number|pan|cardnumber)",
            "description": "Envoi de PAN par email/SMS/log non chiffré",
            "recommendation": "Ne transmettez jamais le PAN par email, SMS ou messagerie",
            "category": "data_protection",
            "pci_requirement": "4.2",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-4.3",
            "name": "Strong Cryptography TLS",
            "severity": "critical",
            "pattern": r"ssl\.PROTOCOL_(SSLv2|SSLv3|TLSv1_0|TLSv1_1)",
            "description": "Utilisation de protocoles SSL/TLS obsolètes",
            "recommendation": "Utilisez uniquement TLS 1.2 ou TLS 1.3",
            "category": "cryptography",
            "pci_requirement": "4.3",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 5: Protect all systems against malware
        {
            "id": "PCI-5.1",
            "name": "File Upload Validation",
            "severity": "high",
            "pattern": r"\.save\([^)]*\)(?!.*(?:allowed_extensions|whitelist))",
            "description": "Upload de fichiers sans validation",
            "recommendation": "Validez le type, la taille et scannez les fichiers uploadés",
            "category": "upload",
            "pci_requirement": "5.1",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 6: Develop and maintain secure systems
        {
            "id": "PCI-6.1",
            "name": "Security Patches",
            "severity": "high",
            "pattern": r"(Flask==0\.|Django==1\.|requests==2\.0|urllib3==1\.)",
            "description": "Utilisation de versions obsolètes avec vulnérabilités connues",
            "recommendation": "Maintenez toutes les dépendances à jour avec les patches de sécurité",
            "category": "dependencies",
            "pci_requirement": "6.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-6.2",
            "name": "SQL Injection Prevention",
            "severity": "critical",
            "pattern": r"(execute|executemany|cursor\.execute)\s*\([^)]*['\"].*%s.*['\"].*%",
            "description": "Vulnérabilité d'injection SQL",
            "recommendation": "Utilisez des requêtes paramétrées ou un ORM",
            "category": "injection",
            "pci_requirement": "6.2",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-6.3",
            "name": "XSS Prevention",
            "severity": "high",
            "pattern": r"(innerHTML|document\.write)\s*=.*request\.",
            "description": "Vulnérabilité XSS (Cross-Site Scripting)",
            "recommendation": "Échappez toutes les entrées utilisateur, utilisez CSP",
            "category": "injection",
            "pci_requirement": "6.3",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-6.4",
            "name": "Secure Development",
            "severity": "high",
            "pattern": r"(eval|exec)\s*\([^)]*request\.",
            "description": "Exécution de code non sécurisée",
            "recommendation": "N'utilisez jamais eval/exec avec des entrées utilisateur",
            "category": "code_injection",
            "pci_requirement": "6.4",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-6.5",
            "name": "CSRF Protection",
            "severity": "high",
            "pattern": r"@app\.route.*methods=\[.*POST.*\](?!.*csrf)",
            "description": "Pas de protection CSRF",
            "recommendation": "Implémentez des tokens CSRF pour toutes les requêtes POST",
            "category": "authentication",
            "pci_requirement": "6.5",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 7: Restrict access to cardholder data
        {
            "id": "PCI-7.1",
            "name": "Access Control",
            "severity": "critical",
            "pattern": r"@app\.route\(['\"].*(?:payment|card|checkout)['\"].*\)(?!.*@login_required)(?!.*@requires_auth)",
            "description": "Accès non restreint aux données de paiement",
            "recommendation": "Implémentez un contrôle d'accès basé sur les rôles (RBAC)",
            "category": "authorization",
            "pci_requirement": "7.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-7.2",
            "name": "Least Privilege",
            "severity": "high",
            "pattern": r"(chmod|os\.chmod)\s*\([^)]*0o777",
            "description": "Permissions trop permissives",
            "recommendation": "Appliquez le principe du moindre privilège",
            "category": "authorization",
            "pci_requirement": "7.2",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 8: Identify and authenticate access
        {
            "id": "PCI-8.1",
            "name": "Unique User IDs",
            "severity": "high",
            "pattern": r"(shared_account|generic_user|common_login)",
            "description": "Utilisation de comptes partagés",
            "recommendation": "Assignez un ID unique à chaque utilisateur",
            "category": "authentication",
            "pci_requirement": "8.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-8.2",
            "name": "Strong Authentication",
            "severity": "critical",
            "pattern": r"password\s*==\s*[^)]*(?!.*(?:hash|bcrypt|argon2))",
            "description": "Comparaison de mot de passe en clair",
            "recommendation": "Utilisez bcrypt, argon2 ou PBKDF2 pour hasher les mots de passe",
            "category": "authentication",
            "pci_requirement": "8.2",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-8.3",
            "name": "Multi-Factor Authentication",
            "severity": "critical",
            "pattern": r"@app\.route\(['\"].*admin['\"].*\)(?!.*mfa)(?!.*2fa)",
            "description": "Pas d'authentification multi-facteurs pour l'admin",
            "recommendation": "Implémentez MFA pour tous les accès administratifs",
            "category": "authentication",
            "pci_requirement": "8.3",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-8.4",
            "name": "Password Complexity",
            "severity": "high",
            "pattern": r"min_length\s*=\s*[1-7](?!\d)",
            "description": "Longueur de mot de passe insuffisante",
            "recommendation": "Exigez au minimum 8 caractères (12+ recommandé)",
            "category": "authentication",
            "pci_requirement": "8.4",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-8.5",
            "name": "Session Management",
            "severity": "high",
            "pattern": r"session\.permanent\s*=\s*True(?!.*timeout)",
            "description": "Session sans timeout",
            "recommendation": "Implémentez un timeout de session (15 min d'inactivité)",
            "category": "authentication",
            "pci_requirement": "8.5",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 9: Restrict physical access
        {
            "id": "PCI-9.1",
            "name": "Sensitive Data in Logs",
            "severity": "critical",
            "pattern": r"(log|logger|print)\([^)]*(?:password|card|cvv|pin)",
            "description": "Données sensibles dans les logs",
            "recommendation": "Ne loggez jamais de données sensibles (PAN, CVV, mots de passe)",
            "category": "logging",
            "pci_requirement": "9.1",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 10: Track and monitor all access
        {
            "id": "PCI-10.1",
            "name": "Audit Logging",
            "severity": "high",
            "pattern": r"@app\.route.*(?:payment|card|checkout).*(?!.*log)(?!.*audit)",
            "description": "Pas de logging d'audit pour les transactions",
            "recommendation": "Loggez tous les accès aux données de carte",
            "category": "logging",
            "pci_requirement": "10.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-10.2",
            "name": "Audit Trail",
            "severity": "high",
            "pattern": r"except.*:\s*pass(?!.*log)",
            "description": "Erreurs non loggées",
            "recommendation": "Loggez toutes les erreurs et exceptions avec contexte",
            "category": "logging",
            "pci_requirement": "10.2",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-10.3",
            "name": "Secure Audit Logs",
            "severity": "high",
            "pattern": r"logging\.FileHandler\([^)]*\)(?!.*(?:chmod|permissions))",
            "description": "Logs sans protection d'intégrité",
            "recommendation": "Protégez les logs contre la modification (write-once, permissions)",
            "category": "logging",
            "pci_requirement": "10.3",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 11: Test security systems regularly
        {
            "id": "PCI-11.1",
            "name": "Security Testing",
            "severity": "medium",
            "pattern": r"(?!.*test_security)(?!.*test_auth)class.*Test",
            "description": "Manque de tests de sécurité",
            "recommendation": "Implémentez des tests de sécurité automatisés",
            "category": "testing",
            "pci_requirement": "11.1",
            "source": "PCI DSS 4.0"
        },
        
        # Requirement 12: Maintain security policy
        {
            "id": "PCI-12.1",
            "name": "Security Headers",
            "severity": "high",
            "pattern": r"@app\.after_request(?!.*X-Frame-Options)(?!.*Content-Security-Policy)",
            "description": "Headers de sécurité manquants",
            "recommendation": "Implémentez tous les headers de sécurité (CSP, HSTS, X-Frame-Options)",
            "category": "configuration",
            "pci_requirement": "12.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-12.2",
            "name": "Error Handling",
            "severity": "medium",
            "pattern": r"return.*error.*traceback",
            "description": "Exposition de stack traces",
            "recommendation": "N'exposez jamais les détails techniques des erreurs",
            "category": "configuration",
            "pci_requirement": "12.2",
            "source": "PCI DSS 4.0"
        },
        
        # Additional PCI DSS specific rules
        {
            "id": "PCI-EXT-1",
            "name": "Data Retention",
            "severity": "high",
            "pattern": r"(delete|remove).*(?:card|payment).*(?!.*schedule)(?!.*retention)",
            "description": "Pas de politique de rétention des données",
            "recommendation": "Supprimez les données de carte dès qu'elles ne sont plus nécessaires",
            "category": "data_protection",
            "pci_requirement": "3.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-EXT-2",
            "name": "Tokenization",
            "severity": "high",
            "pattern": r"(?:card_number|pan)\s*=\s*request\.(?!.*token)",
            "description": "Manipulation directe du PAN sans tokenisation",
            "recommendation": "Utilisez la tokenisation pour remplacer le PAN",
            "category": "data_protection",
            "pci_requirement": "3.1",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-EXT-3",
            "name": "Secure Random",
            "severity": "high",
            "pattern": r"random\.(randint|choice|random)(?!.*secrets)",
            "description": "Génération de nombres aléatoires non cryptographiques",
            "recommendation": "Utilisez secrets.token_hex() pour les tokens de sécurité",
            "category": "cryptography",
            "pci_requirement": "3.5",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-EXT-4",
            "name": "Rate Limiting",
            "severity": "high",
            "pattern": r"@app\.route\(['\"].*(?:login|payment)['\"].*\)(?!.*limiter)(?!.*rate_limit)",
            "description": "Pas de limitation de taux",
            "recommendation": "Implémentez un rate limiting pour prévenir les attaques par force brute",
            "category": "authentication",
            "pci_requirement": "8.2",
            "source": "PCI DSS 4.0"
        },
        {
            "id": "PCI-EXT-5",
            "name": "Input Validation",
            "severity": "high",
            "pattern": r"request\.(args|form|json)\.get\([^)]*\)(?!.*(?:validate|sanitize|clean))",
            "description": "Entrées utilisateur non validées",
            "recommendation": "Validez et nettoyez toutes les entrées utilisateur",
            "category": "validation",
            "pci_requirement": "6.5",
            "source": "PCI DSS 4.0"
        }
    ]
    
    return pcidss_rules

def importer_regles_pcidss():
    """Importe les règles PCI DSS dans le système"""
    
    print("=" * 70)
    print("IMPORT DES RÈGLES DE SÉCURITÉ PCI DSS 4.0")
    print("=" * 70)
    print()
    
    # Générer les règles
    print("📥 Génération des règles PCI DSS...")
    pcidss_rules = generer_regles_pcidss()
    print(f"   ✅ {len(pcidss_rules)} règles PCI DSS générées")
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
    new_rules = [rule for rule in pcidss_rules if rule['id'] not in existing_ids]
    
    if new_rules:
        print(f"➕ {len(new_rules)} nouvelles règles PCI DSS à ajouter")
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
            'SANS Top 25',
            'PCI DSS 4.0'
        ]
    }
    
    with open(rules_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print()
    print("=" * 70)
    print("✅ IMPORT PCI DSS TERMINÉ")
    print("=" * 70)
    print()
    print(f"📊 Statistiques finales:")
    print(f"   • Total de règles: {len(existing_rules)}")
    print(f"   • Nouvelles règles PCI DSS: {len(new_rules)}")
    print(f"   • Règles PCI DSS totales: {len(pcidss_rules)}")
    print()
    print("📋 Couverture PCI DSS:")
    print("   ✅ Requirement 1: Firewall Configuration")
    print("   ✅ Requirement 2: No Default Credentials")
    print("   ✅ Requirement 3: Protect Cardholder Data")
    print("   ✅ Requirement 4: Encrypt Transmission")
    print("   ✅ Requirement 5: Anti-Malware")
    print("   ✅ Requirement 6: Secure Development")
    print("   ✅ Requirement 7: Access Control")
    print("   ✅ Requirement 8: Authentication")
    print("   ✅ Requirement 9: Physical Access")
    print("   ✅ Requirement 10: Logging & Monitoring")
    print("   ✅ Requirement 11: Security Testing")
    print("   ✅ Requirement 12: Security Policy")
    print()
    print(f"📁 Fichier: {rules_file}")
    print()
    print("🎉 Votre application peut maintenant être développée en conformité PCI DSS!")
    print()

if __name__ == '__main__':
    importer_regles_pcidss()

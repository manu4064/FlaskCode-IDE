#!/usr/bin/env python3
"""
Import complet PCI-DSS - Toutes les exigences de sécurité des données de cartes de paiement
Standards complets PCI-DSS v4.0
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

def add_complete_pcidss_rules(data):
    """Ajoute toutes les règles PCI-DSS complètes"""
    
    pcidss_complete_rules = [
        # Requirement 1: Install and maintain network security controls
        {
            "id": "PCI-DSS-1.1",
            "name": "Firewall Configuration Standards",
            "description": "Standards de configuration de pare-feu manquants",
            "severity": "high",
            "pattern": r"(iptables|firewall|ufw).*allow.*any",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "1.1"
        },
        {
            "id": "PCI-DSS-1.2",
            "name": "Restrict Connections to Untrusted Networks",
            "description": "Connexions non restreintes aux réseaux non fiables",
            "severity": "high",
            "pattern": r"bind\(['\"]0\.0\.0\.0['\"]|ALLOWED_HOSTS\s*=\s*\[\s*['\"]?\*",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "1.2"
        },
        
        # Requirement 2: Apply secure configurations
        {
            "id": "PCI-DSS-2.1",
            "name": "Change Default Passwords",
            "description": "Mots de passe par défaut non changés",
            "severity": "critical",
            "pattern": r"(password|passwd)\s*=\s*['\"]?(admin|password|123456|default)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "2.1"
        },
        {
            "id": "PCI-DSS-2.2",
            "name": "Remove Unnecessary Services",
            "description": "Services inutiles non supprimés",
            "severity": "medium",
            "pattern": r"DEBUG\s*=\s*True|TESTING\s*=\s*True",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "2.2"
        },
        {
            "id": "PCI-DSS-2.3",
            "name": "Secure Administrative Access",
            "description": "Accès administratif non sécurisé",
            "severity": "high",
            "pattern": r"@app\.route.*admin.*\n(?!.*@login_required)(?!.*@auth)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "2.3"
        },
        
        # Requirement 3: Protect stored account data
        {
            "id": "PCI-DSS-3.1",
            "name": "Limit Cardholder Data Storage",
            "description": "Stockage de données de carte non limité",
            "severity": "critical",
            "pattern": r"(card_number|cvv|cvc|pan|track_data)\s*=.*request\.",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "3.1"
        },
        {
            "id": "PCI-DSS-3.2",
            "name": "Do Not Store Sensitive Authentication Data",
            "description": "Stockage de données d'authentification sensibles",
            "severity": "critical",
            "pattern": r"(cvv|cvc|pin|track_data|magnetic_stripe)\s*=",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "3.2"
        },
        {
            "id": "PCI-DSS-3.3",
            "name": "Mask PAN When Displayed",
            "description": "PAN non masqué lors de l'affichage",
            "severity": "high",
            "pattern": r"(print|log|return).*card_number(?!.*mask)(?!.*\*)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "3.3"
        },
        {
            "id": "PCI-DSS-3.4",
            "name": "Render PAN Unreadable",
            "description": "PAN non chiffré lors du stockage",
            "severity": "critical",
            "pattern": r"(card_number|pan)\s*=.*request\.(?!.*encrypt)(?!.*hash)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "3.4"
        },
        
        # Requirement 4: Protect cardholder data with strong cryptography
        {
            "id": "PCI-DSS-4.1",
            "name": "Use Strong Cryptography for Transmission",
            "description": "Cryptographie faible pour la transmission",
            "severity": "critical",
            "pattern": r"http://.*card|http://.*payment|verify=False",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "4.1"
        },
        {
            "id": "PCI-DSS-4.2",
            "name": "Never Send Unprotected PANs",
            "description": "Envoi de PAN non protégés",
            "severity": "critical",
            "pattern": r"(send|post|get).*card_number(?!.*encrypt)(?!.*ssl)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "4.2"
        },
        
        # Requirement 5: Protect all systems from malware
        {
            "id": "PCI-DSS-5.1",
            "name": "Deploy Anti-Malware Solutions",
            "description": "Solutions anti-malware manquantes",
            "severity": "medium",
            "pattern": r"\.save\(.*filename(?!.*scan)(?!.*virus_check)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "5.1"
        },
        
        # Requirement 6: Develop and maintain secure systems
        {
            "id": "PCI-DSS-6.1",
            "name": "Identify Security Vulnerabilities",
            "description": "Vulnérabilités de sécurité non identifiées",
            "severity": "high",
            "pattern": r"(Flask==0\.|Django==1\.|requests==2\.0)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "6.1"
        },
        {
            "id": "PCI-DSS-6.2",
            "name": "Protect Applications from Attacks",
            "description": "Applications non protégées contre les attaques",
            "severity": "high",
            "pattern": r"(execute|eval|exec)\(.*request\.",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "6.2"
        },
        {
            "id": "PCI-DSS-6.3",
            "name": "Secure Coding Practices",
            "description": "Pratiques de codage sécurisé non suivies",
            "severity": "high",
            "pattern": r"password\s*=.*request\.(?!.*validate)(?!.*sanitize)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "6.3"
        },
        
        # Requirement 7: Restrict access to system components
        {
            "id": "PCI-DSS-7.1",
            "name": "Limit Access to Cardholder Data",
            "description": "Accès aux données de carte non limité",
            "severity": "critical",
            "pattern": r"(card_data|payment_info).*(?!.*@permission)(?!.*@role)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "7.1"
        },
        {
            "id": "PCI-DSS-7.2",
            "name": "Assign Access Based on Job Function",
            "description": "Accès non basé sur la fonction",
            "severity": "high",
            "pattern": r"if.*user\.is_authenticated(?!.*role)(?!.*permission)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "7.2"
        },
        
        # Requirement 8: Identify users and authenticate access
        {
            "id": "PCI-DSS-8.1",
            "name": "Assign Unique ID to Each User",
            "description": "ID unique non assigné à chaque utilisateur",
            "severity": "high",
            "pattern": r"session\[['\"]user['\"]]\s*=\s*['\"]admin['\"]",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "8.1"
        },
        {
            "id": "PCI-DSS-8.2",
            "name": "Strong Authentication Methods",
            "description": "Méthodes d'authentification faibles",
            "severity": "high",
            "pattern": r"if.*password.*==.*['\"]|authenticate.*==.*True",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "8.2"
        },
        {
            "id": "PCI-DSS-8.3",
            "name": "Multi-Factor Authentication",
            "description": "Authentification multi-facteurs manquante",
            "severity": "high",
            "pattern": r"@app\.route.*admin.*\n(?!.*@mfa)(?!.*@two_factor)def",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "8.3"
        },
        {
            "id": "PCI-DSS-8.4",
            "name": "Strong Password Requirements",
            "description": "Exigences de mot de passe faibles",
            "severity": "medium",
            "pattern": r"password.*len\(.*\)\s*<\s*[1-7]",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "8.4"
        },
        
        # Requirement 9: Restrict physical access
        {
            "id": "PCI-DSS-9.1",
            "name": "Physical Access Controls",
            "description": "Contrôles d'accès physique (documentation requise)",
            "severity": "low",
            "pattern": r"# Physical access controls documented",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "9.1"
        },
        
        # Requirement 10: Log and monitor all access
        {
            "id": "PCI-DSS-10.1",
            "name": "Implement Audit Trails",
            "description": "Pistes d'audit non implémentées",
            "severity": "high",
            "pattern": r"(delete|update|create).*card.*\n(?!.*log)(?!.*audit)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "10.1"
        },
        {
            "id": "PCI-DSS-10.2",
            "name": "Log All Access to Cardholder Data",
            "description": "Accès aux données de carte non journalisé",
            "severity": "high",
            "pattern": r"(card_number|payment).*(?!.*log)(?!.*audit)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "10.2"
        },
        {
            "id": "PCI-DSS-10.3",
            "name": "Record Audit Trail Entries",
            "description": "Entrées de piste d'audit incomplètes",
            "severity": "medium",
            "pattern": r"log\((?!.*user)(?!.*timestamp)(?!.*action)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "10.3"
        },
        
        # Requirement 11: Test security systems regularly
        {
            "id": "PCI-DSS-11.1",
            "name": "Implement Wireless Security",
            "description": "Sécurité sans fil non implémentée",
            "severity": "medium",
            "pattern": r"wifi|wireless(?!.*wpa2)(?!.*wpa3)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "11.1"
        },
        {
            "id": "PCI-DSS-11.2",
            "name": "Run Vulnerability Scans",
            "description": "Analyses de vulnérabilité requises",
            "severity": "medium",
            "pattern": r"# Vulnerability scans required quarterly",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "11.2"
        },
        
        # Requirement 12: Support information security
        {
            "id": "PCI-DSS-12.1",
            "name": "Establish Security Policy",
            "description": "Politique de sécurité requise",
            "severity": "low",
            "pattern": r"# Security policy documentation required",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "12.1"
        },
        {
            "id": "PCI-DSS-12.2",
            "name": "Implement Risk Assessment",
            "description": "Évaluation des risques requise",
            "severity": "medium",
            "pattern": r"# Annual risk assessment required",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "12.2"
        },
        
        # Additional PCI-DSS specific rules
        {
            "id": "PCI-DSS-DATA-001",
            "name": "Cardholder Data in Logs",
            "description": "Données de carte dans les logs",
            "severity": "critical",
            "pattern": r"log.*card_number|log.*cvv|log.*pan",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "3.2"
        },
        {
            "id": "PCI-DSS-DATA-002",
            "name": "Unencrypted Cardholder Data",
            "description": "Données de carte non chiffrées",
            "severity": "critical",
            "pattern": r"(INSERT|UPDATE).*card_number.*VALUES(?!.*encrypt)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "3.4"
        },
        {
            "id": "PCI-DSS-CRYPTO-001",
            "name": "Weak Encryption for Card Data",
            "description": "Chiffrement faible pour données de carte",
            "severity": "critical",
            "pattern": r"card.*encrypt.*(DES|RC4|MD5)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "4.1"
        },
        {
            "id": "PCI-DSS-ACCESS-001",
            "name": "Unrestricted Card Data Access",
            "description": "Accès non restreint aux données de carte",
            "severity": "critical",
            "pattern": r"SELECT.*card_number.*FROM(?!.*WHERE.*user)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "7.1"
        },
        {
            "id": "PCI-DSS-SESSION-001",
            "name": "Insecure Session for Payment",
            "description": "Session non sécurisée pour paiement",
            "severity": "high",
            "pattern": r"payment.*session(?!.*secure)(?!.*httponly)",
            "category": "security",
            "standard": "PCI-DSS-Complete",
            "requirement": "8.2"
        }
    ]
    
    # Ajouter les règles
    for rule in pcidss_complete_rules:
        if not any(r['id'] == rule['id'] for r in data['rules']):
            data['rules'].append(rule)
            print(f"✓ Ajouté: {rule['id']} - {rule['name']}")
        else:
            print(f"○ Existe déjà: {rule['id']}")
    
    return data

def main():
    print("=== Import PCI-DSS Complet ===\n")
    
    # Charger les règles existantes
    data = load_existing_rules()
    initial_count = len(data['rules'])
    print(f"Règles existantes: {initial_count}\n")
    
    # Ajouter les règles PCI-DSS complètes
    data = add_complete_pcidss_rules(data)
    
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

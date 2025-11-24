#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Import des règles de sécurité réseau
Détection des appels réseau non sécurisés et librairies corrompues
"""

import json
import os

# Règles de sécurité réseau
NETWORK_SECURITY_RULES = [
    # ========================================
    # CRITICAL - Appels HTTP non sécurisés
    # ========================================
    {
        "id": "NET-001",
        "name": "HTTP URL in Code",
        "severity": "critical",
        "pattern": r'http://(?!localhost|127\.0\.0\.1|0\.0\.0\.0)',
        "description": "URL HTTP non sécurisée détectée (devrait être HTTPS)",
        "recommendation": "Utilisez HTTPS au lieu de HTTP pour toutes les connexions externes",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A02:2021"
    },
    {
        "id": "NET-002",
        "name": "Insecure CDN URL",
        "severity": "critical",
        "pattern": r'<script[^>]+src=["\']http://[^"\']*\.js["\']',
        "description": "Script chargé depuis un CDN non sécurisé (HTTP)",
        "recommendation": "Utilisez HTTPS pour tous les CDN et ajoutez l'attribut integrity (SRI)",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A08:2021"
    },
    {
        "id": "NET-003",
        "name": "Missing SRI Integrity",
        "severity": "high",
        "pattern": r'<script[^>]+src=["\']https://[^"\']*cdn[^"\']*\.js["\'][^>]*(?!integrity)',
        "description": "Script CDN sans attribut integrity (Subresource Integrity)",
        "recommendation": "Ajoutez l'attribut integrity avec un hash SHA-384 ou SHA-512",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A08:2021"
    },
    {
        "id": "NET-004",
        "name": "Insecure requests Library",
        "severity": "high",
        "pattern": r'requests\.(get|post|put|delete|patch)\([^)]*verify\s*=\s*False',
        "description": "Vérification SSL désactivée dans requests",
        "recommendation": "Ne désactivez jamais la vérification SSL en production",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A02:2021"
    },
    {
        "id": "NET-005",
        "name": "Insecure urllib Request",
        "severity": "high",
        "pattern": r'urllib\.request\.urlopen\(["\']http://',
        "description": "Requête HTTP non sécurisée avec urllib",
        "recommendation": "Utilisez HTTPS pour toutes les requêtes externes",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A02:2021"
    },
    
    # ========================================
    # HIGH - CDN et librairies externes
    # ========================================
    {
        "id": "NET-006",
        "name": "Untrusted CDN Source",
        "severity": "high",
        "pattern": r'<script[^>]+src=["\']https?://(?!cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net|unpkg\.com|code\.jquery\.com|stackpath\.bootstrapcdn\.com|maxcdn\.bootstrapcdn\.com|ajax\.googleapis\.com|cdn\.datatables\.net)',
        "description": "Script chargé depuis un CDN non vérifié ou non fiable",
        "recommendation": "Utilisez uniquement des CDN réputés (cdnjs, jsdelivr, unpkg) avec SRI",
        "category": "network_security",
        "source": "Best Practice",
        "quality": "security",
        "standard": "OWASP A08:2021"
    },
    {
        "id": "NET-007",
        "name": "Dynamic Script Loading",
        "severity": "high",
        "pattern": r'document\.write\([^)]*<script|innerHTML\s*=\s*[^;]*<script',
        "description": "Chargement dynamique de scripts (risque XSS)",
        "recommendation": "Évitez document.write et innerHTML pour charger des scripts",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A03:2021"
    },
    {
        "id": "NET-008",
        "name": "Eval with Network Data",
        "severity": "critical",
        "pattern": r'eval\([^)]*(?:fetch|ajax|request|response)',
        "description": "Utilisation de eval() avec des données réseau",
        "recommendation": "N'utilisez jamais eval() avec des données externes",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A03:2021"
    },
    
    # ========================================
    # MEDIUM - Configuration réseau
    # ========================================
    {
        "id": "NET-009",
        "name": "Hardcoded API Endpoint",
        "severity": "medium",
        "pattern": r'(api_url|endpoint|base_url)\s*=\s*["\']https?://[^"\']+["\']',
        "description": "URL d'API en dur dans le code",
        "recommendation": "Utilisez des variables d'environnement pour les URLs d'API",
        "category": "network_security",
        "source": "Best Practice",
        "quality": "security",
        "standard": "OWASP A05:2021"
    },
    {
        "id": "NET-010",
        "name": "Missing Timeout",
        "severity": "medium",
        "pattern": r'requests\.(get|post|put|delete|patch)\([^)]*\)(?![^)]*timeout)',
        "description": "Requête HTTP sans timeout défini",
        "recommendation": "Définissez toujours un timeout pour les requêtes réseau",
        "category": "network_security",
        "source": "Best Practice",
        "quality": "security",
        "standard": "CWE-400"
    },
    {
        "id": "NET-011",
        "name": "Insecure WebSocket",
        "severity": "high",
        "pattern": r'ws://(?!localhost|127\.0\.0\.1)',
        "description": "WebSocket non sécurisé (ws:// au lieu de wss://)",
        "recommendation": "Utilisez wss:// pour les connexions WebSocket sécurisées",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A02:2021"
    },
    
    # ========================================
    # LOW - Bonnes pratiques réseau
    # ========================================
    {
        "id": "NET-012",
        "name": "Missing CORS Configuration",
        "severity": "low",
        "pattern": r'Access-Control-Allow-Origin.*\*',
        "description": "Configuration CORS trop permissive (*)",
        "recommendation": "Limitez CORS aux domaines spécifiques nécessaires",
        "category": "network_security",
        "source": "Best Practice",
        "quality": "security",
        "standard": "OWASP A05:2021"
    },
    {
        "id": "NET-013",
        "name": "Missing User-Agent",
        "severity": "low",
        "pattern": r'requests\.(get|post)(?![^)]*headers)',
        "description": "Requête HTTP sans User-Agent personnalisé",
        "recommendation": "Définissez un User-Agent approprié pour vos requêtes",
        "category": "network_security",
        "source": "Best Practice",
        "quality": "security",
        "standard": "Best Practice"
    },
    
    # ========================================
    # CRITICAL - Injection et manipulation
    # ========================================
    {
        "id": "NET-014",
        "name": "URL Injection",
        "severity": "critical",
        "pattern": r'(requests\.(get|post)|urllib\.request\.urlopen|fetch)\([^)]*\+[^)]*\)',
        "description": "Construction d'URL par concaténation (risque d'injection)",
        "recommendation": "Utilisez des paramètres ou urllib.parse.urljoin pour construire les URLs",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A03:2021"
    },
    {
        "id": "NET-015",
        "name": "SSRF Vulnerability",
        "severity": "critical",
        "pattern": r'requests\.(get|post)\([^)]*request\.(GET|POST|args|form)',
        "description": "Possible vulnérabilité SSRF (Server-Side Request Forgery)",
        "recommendation": "Validez et filtrez toutes les URLs provenant de l'utilisateur",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A10:2021"
    },
    
    # ========================================
    # HIGH - Sécurité des données en transit
    # ========================================
    {
        "id": "NET-016",
        "name": "Sensitive Data in URL",
        "severity": "high",
        "pattern": r'(password|token|secret|api_key|apikey)\s*=\s*[^&\s]+',
        "description": "Données sensibles dans l'URL (GET parameters)",
        "recommendation": "Utilisez POST avec HTTPS pour transmettre des données sensibles",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A04:2021"
    },
    {
        "id": "NET-017",
        "name": "Insecure Cookie",
        "severity": "high",
        "pattern": r'set_cookie\([^)]*secure\s*=\s*False',
        "description": "Cookie sans flag Secure",
        "recommendation": "Activez le flag Secure pour tous les cookies sensibles",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A05:2021"
    },
    {
        "id": "NET-018",
        "name": "Missing HttpOnly Cookie",
        "severity": "medium",
        "pattern": r'set_cookie\([^)]*(?!httponly)',
        "description": "Cookie sans flag HttpOnly",
        "recommendation": "Activez HttpOnly pour protéger contre XSS",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A03:2021"
    },
    
    # ========================================
    # MEDIUM - DNS et résolution
    # ========================================
    {
        "id": "NET-019",
        "name": "DNS Rebinding Risk",
        "severity": "medium",
        "pattern": r'socket\.gethostbyname\([^)]*input|request',
        "description": "Risque de DNS rebinding avec input utilisateur",
        "recommendation": "Validez les noms d'hôtes et utilisez une whitelist",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "CWE-350"
    },
    {
        "id": "NET-020",
        "name": "Insecure FTP",
        "severity": "high",
        "pattern": r'ftplib\.FTP\(',
        "description": "Utilisation de FTP non sécurisé",
        "recommendation": "Utilisez SFTP ou FTPS au lieu de FTP",
        "category": "network_security",
        "source": "OWASP",
        "quality": "security",
        "standard": "OWASP A02:2021"
    }
]

def import_network_security_rules():
    """Importe les règles de sécurité réseau dans security_rules.json"""
    
    rules_file = 'flaskcode/security_rules.json'
    
    # Charger les règles existantes
    try:
        with open(rules_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {'rules': []}
    
    existing_rules = data.get('rules', [])
    existing_ids = {rule['id'] for rule in existing_rules}
    
    # Ajouter les nouvelles règles
    new_rules = []
    for rule in NETWORK_SECURITY_RULES:
        if rule['id'] not in existing_ids:
            new_rules.append(rule)
            existing_rules.append(rule)
    
    # Sauvegarder
    data['rules'] = existing_rules
    
    with open(rules_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ {len(new_rules)} règles de sécurité réseau importées")
    print(f"📊 Total de règles: {len(existing_rules)}")
    
    # Statistiques par sévérité
    by_severity = {}
    for rule in NETWORK_SECURITY_RULES:
        sev = rule['severity']
        by_severity[sev] = by_severity.get(sev, 0) + 1
    
    print(f"\n📋 Règles réseau par sévérité:")
    for sev in ['critical', 'high', 'medium', 'low']:
        if sev in by_severity:
            print(f"   {sev.upper()}: {by_severity[sev]} règles")
    
    return new_rules

if __name__ == '__main__':
    print("=" * 80)
    print("IMPORT DES RÈGLES DE SÉCURITÉ RÉSEAU")
    print("=" * 80)
    print()
    
    new_rules = import_network_security_rules()
    
    print("\n" + "=" * 80)
    print("✅ IMPORT TERMINÉ")
    print("=" * 80)
    
    if new_rules:
        print("\n📋 Nouvelles règles ajoutées:")
        for rule in new_rules[:5]:
            print(f"   • {rule['id']}: {rule['name']} ({rule['severity'].upper()})")
        if len(new_rules) > 5:
            print(f"   ... et {len(new_rules) - 5} autres")

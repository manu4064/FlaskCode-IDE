# 🛡️ Guide Complet - Security Checker

## ✅ Applications Créées

Deux outils complets pour vérifier les règles de sécurité:

1. **Script CLI** (`security_checker.py`) - Ligne de commande
2. **Application Web** (`security_checker_app.py`) - Interface web

## 📊 Fonctionnalités

### Script CLI
- ✅ Analyse de fichiers individuels
- ✅ Analyse de répertoires (récursive)
- ✅ Rapports en 3 formats (text, JSON, HTML)
- ✅ Codes de sortie pour CI/CD
- ✅ 113 règles de sécurité
- ✅ Détection PCI DSS, OWASP, CWE, CERT, SANS

### Application Web
- ✅ Interface moderne et intuitive
- ✅ Upload de fichiers (drag & drop)
- ✅ Analyse de répertoires
- ✅ Statistiques en temps réel
- ✅ Export JSON/HTML
- ✅ Visualisation des vulnérabilités
- ✅ Recommandations détaillées

## 🚀 Utilisation du Script CLI

### Installation
```bash
# Aucune installation nécessaire, utilise les règles existantes
python security_checker.py --help
```

### Exemples d'Utilisation

#### Analyser un Fichier
```bash
python security_checker.py mon_fichier.py
```

**Sortie:**
```
🔍 Analyse de sécurité en cours...
📁 Cible: mon_fichier.py
📊 Règles chargées: 113

================================================================================
RAPPORT D'ANALYSE DE SÉCURITÉ
================================================================================
Date: 2024-01-15 14:30:00
Fichiers analysés: 1

📊 STATISTIQUES GLOBALES
--------------------------------------------------------------------------------
  🔴 Critique: 2
  🟠 Élevé:    3
  🟡 Moyen:    1
  🟢 Bas:      0
  📊 Total:    6

================================================================================
📁 mon_fichier.py
--------------------------------------------------------------------------------
Issues: 6 (🔴 2 🟠 3 🟡 1 🟢 0)

🛡️  VULNÉRABILITÉS DE SÉCURITÉ:

  🔴 Ligne 15: SQL Injection [CWE-89]
     Sévérité: CRITICAL
     Code: cursor.execute("SELECT * FROM users WHERE id = " + user_id)
     Description: Injection SQL permettant l'exécution de requêtes malveillantes
     Recommandation: Utilisez des requêtes paramétrées ou un ORM
     Source: MITRE CWE

  🟠 Ligne 23: Hardcoded Password [CERT-PY04]
     Sévérité: HIGH
     Code: password = "admin123"
     Description: Mots de passe en dur dans le code
     Recommandation: Utilisez des variables d'environnement
     Source: CERT
```

#### Analyser un Répertoire
```bash
# Analyse récursive
python security_checker.py -r ./src

# Analyse non-récursive
python security_checker.py ./src
```

#### Générer un Rapport JSON
```bash
python security_checker.py -f json -o report.json ./src
```

**Sortie (report.json):**
```json
[
  {
    "file": "./src/app.py",
    "security_issues": [
      {
        "line": 15,
        "code": "cursor.execute(\"SELECT * FROM users WHERE id = \" + user_id)",
        "rule_id": "CWE-89",
        "rule_name": "SQL Injection",
        "severity": "critical",
        "description": "Injection SQL",
        "recommendation": "Utilisez des requêtes paramétrées",
        "source": "MITRE CWE"
      }
    ],
    "stats": {
      "critical": 1,
      "high": 0,
      "medium": 0,
      "low": 0,
      "total": 1
    }
  }
]
```

#### Générer un Rapport HTML
```bash
python security_checker.py -f html -o report.html ./src
```

Ouvre `report.html` dans un navigateur pour voir un rapport visuel complet.

### Options Complètes

```bash
usage: security_checker.py [-h] [-r] [-f {text,json,html}] [-o OUTPUT] [--rules RULES] path

Security Checker - Vérification des règles de sécurité

positional arguments:
  path                  Fichier ou répertoire à analyser

optional arguments:
  -h, --help            show this help message and exit
  -r, --recursive       Analyser récursivement les sous-répertoires
  -f {text,json,html}, --format {text,json,html}
                        Format du rapport (défaut: text)
  -o OUTPUT, --output OUTPUT
                        Fichier de sortie (défaut: stdout)
  --rules RULES         Fichier de règles de sécurité

Exemples:
  security_checker.py file.py                    # Analyser un fichier
  security_checker.py .                          # Analyser le répertoire courant
  security_checker.py -r src/                    # Analyser récursivement
  security_checker.py -f json file.py            # Rapport JSON
  security_checker.py -f html -o report.html .   # Rapport HTML
```

### Codes de Sortie

Le script retourne des codes de sortie pour l'intégration CI/CD:

- **0**: Aucune vulnérabilité ou seulement basses/moyennes
- **1**: Vulnérabilités élevées détectées
- **2**: Vulnérabilités critiques détectées

**Exemple CI/CD:**
```bash
#!/bin/bash
python security_checker.py -r ./src
EXIT_CODE=$?

if [ $EXIT_CODE -eq 2 ]; then
    echo "❌ Vulnérabilités CRITIQUES détectées!"
    exit 1
elif [ $EXIT_CODE -eq 1 ]; then
    echo "⚠️  Vulnérabilités ÉLEVÉES détectées!"
    exit 1
else
    echo "✅ Aucune vulnérabilité critique"
    exit 0
fi
```

## 🌐 Utilisation de l'Application Web

### Démarrage

```bash
python security_checker_app.py
```

**Sortie:**
```
======================================================================
🛡️  SECURITY CHECKER WEB APP
======================================================================

📊 Règles chargées: 113
📋 Patterns chargés: 68

🌐 Serveur démarré sur: http://localhost:5002

======================================================================
```

### Interface Web

Ouvrez votre navigateur sur: `http://localhost:5002`

#### 1. Analyser un Fichier

**Méthode 1: Upload**
1. Cliquez sur "📤 Choisir un fichier Python"
2. Sélectionnez un fichier `.py`
3. L'analyse démarre automatiquement

**Méthode 2: Drag & Drop**
1. Glissez un fichier `.py` dans la zone de dépôt
2. Déposez le fichier
3. L'analyse démarre automatiquement

#### 2. Analyser un Répertoire

1. Entrez le chemin du répertoire dans le champ
   - Exemple: `./src` ou `C:\projet\src`
2. Cochez "Analyser récursivement" si nécessaire
3. Cliquez sur "🔍 Analyser le Répertoire"

#### 3. Voir les Résultats

**Statistiques:**
- 🔴 **Critique**: Vulnérabilités critiques
- 🟠 **Élevé**: Vulnérabilités élevées
- 🟡 **Moyen**: Vulnérabilités moyennes
- 🟢 **Bas**: Vulnérabilités basses
- 🟣 **Total**: Total des vulnérabilités

**Détails par Fichier:**
- Nom du fichier
- Nombre d'issues
- Liste des vulnérabilités avec:
  - Numéro de ligne
  - Code concerné
  - Sévérité
  - Description
  - Recommandation
  - Source (CWE, CERT, OWASP, etc.)

#### 4. Exporter les Résultats

Cliquez sur:
- **📄 Exporter JSON**: Télécharge un fichier JSON
- **🌐 Exporter HTML**: Télécharge un rapport HTML

## 📋 Règles Vérifiées

### Standards de Sécurité

| Standard | Règles | Description |
|----------|--------|-------------|
| **CWE MITRE** | 10 | Top 25 Most Dangerous Weaknesses |
| **CERT** | 8 | Secure Coding Standards |
| **OWASP** | 10 | Top 10 2021 |
| **SANS** | 3 | Top 25 Software Errors |
| **PCI DSS** | 37 | Payment Card Industry Standards |
| **Bandit** | 20 | Python Security Linter |
| **Pylint** | 25 | Code Analysis |

### Catégories de Vulnérabilités

- **Injection**: SQL, XSS, Command Injection
- **Authentication**: Mots de passe, MFA, Sessions
- **Cryptography**: Chiffrement, Hashing, TLS
- **Data Protection**: PAN, CVV, Données sensibles
- **Access Control**: RBAC, Permissions
- **Logging**: Audit, Données sensibles
- **Configuration**: Debug, Headers, Secrets
- **Dependencies**: Versions obsolètes
- **Network**: Protocoles, Certificats
- **Code Injection**: eval, exec, pickle

## 🎯 Exemples de Détection

### SQL Injection (CWE-89, OWASP-A03, PCI-6.2)

```python
# ❌ DÉTECTÉ
cursor.execute("SELECT * FROM users WHERE id = " + user_id)

# ✅ RECOMMANDÉ
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
```

### Hardcoded Password (CERT-PY04, PCI-8.2)

```python
# ❌ DÉTECTÉ
password = "admin123"
SECRET_KEY = "secret"

# ✅ RECOMMANDÉ
password = os.environ.get('DB_PASSWORD')
SECRET_KEY = os.environ.get('SECRET_KEY')
```

### Cardholder Data Storage (PCI-3.1, PCI-3.2)

```python
# ❌ DÉTECTÉ
card_number = "4532123456789012"
cvv = "123"  # INTERDIT!
db.save(card_number, cvv)

# ✅ RECOMMANDÉ
token = payment_gateway.tokenize(card_number)
db.save(token)  # Stocke uniquement le token
```

### Weak Cryptography (OWASP-A02, PCI-4.3)

```python
# ❌ DÉTECTÉ
hash = md5(password).hexdigest()
ssl.PROTOCOL_TLSv1

# ✅ RECOMMANDÉ
hash = bcrypt.hashpw(password, bcrypt.gensalt())
ssl.PROTOCOL_TLSv1_2
```

## 📊 Intégration CI/CD

### GitHub Actions

```yaml
name: Security Check

on: [push, pull_request]

jobs:
  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      
      - name: Run Security Checker
        run: |
          python security_checker.py -r ./src -f json -o security-report.json
          
      - name: Upload Report
        uses: actions/upload-artifact@v2
        with:
          name: security-report
          path: security-report.json
      
      - name: Check Exit Code
        run: |
          python security_checker.py -r ./src
          if [ $? -eq 2 ]; then
            echo "❌ Critical vulnerabilities found!"
            exit 1
          fi
```

### GitLab CI

```yaml
security_check:
  stage: test
  script:
    - python security_checker.py -r ./src -f html -o security-report.html
    - python security_checker.py -r ./src
  artifacts:
    paths:
      - security-report.html
    when: always
  allow_failure: false
```

## 🎉 Résultat

Vous disposez maintenant de:

✅ **Script CLI complet**
- Analyse de fichiers et répertoires
- 3 formats de rapport (text, JSON, HTML)
- Codes de sortie pour CI/CD
- 113 règles de sécurité

✅ **Application Web moderne**
- Interface intuitive
- Upload et drag & drop
- Statistiques en temps réel
- Export JSON/HTML
- Visualisation des vulnérabilités

✅ **Couverture complète**
- CWE, CERT, OWASP, SANS, PCI DSS
- 113 règles de sécurité
- 68 patterns d'analyse
- Toutes les catégories de vulnérabilités

**Votre code est maintenant analysé en profondeur pour garantir la sécurité!** 🛡️

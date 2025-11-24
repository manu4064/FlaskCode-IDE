# 🔄 Mise à Jour de la Base de Sécurité

## 📋 Vue d'Ensemble

La base de sécurité de FlaskCode Manager est **externalisée** dans un fichier JSON facilement modifiable.

**Fichier** : `flaskcode/security_rules.json`

---

## 🎯 Méthodes de Mise à Jour

### Méthode 1 : Édition Manuelle (Recommandée)

**Étape 1 : Ouvrir le fichier**
```bash
# Avec FlaskCode Manager
1. Ouvrir FlaskCode
2. Naviguer vers flaskcode/security_rules.json
3. Éditer le fichier

# Ou avec un éditeur externe
notepad flaskcode/security_rules.json
# ou
code flaskcode/security_rules.json
```

**Étape 2 : Modifier les règles**
```json
{
  "version": "1.1.0",
  "last_updated": "2025-11-20",
  "rules": {
    "dangerous_functions": [
      {
        "function": "eval",
        "severity": "critical",
        "message": "Votre message personnalisé",
        ...
      }
    ]
  }
}
```

**Étape 3 : Sauvegarder**
```
1. Sauvegarder le fichier
2. Redémarrer FlaskCode (ou attendre le rechargement automatique)
3. Les nouvelles règles sont actives
```

### Méthode 2 : Via l'API

**Endpoint** : `POST /security/rules`

```python
import requests
import json

# Charger les nouvelles règles
with open('new_rules.json', 'r') as f:
    new_rules = f.read()

# Envoyer à l'API
response = requests.post(
    'http://localhost:5001/security/rules',
    data={'rules': new_rules}
)

print(response.json())
```

### Méthode 3 : Téléchargement Automatique

**À implémenter** (optionnel)
```python
import requests

# Télécharger depuis GitHub
url = 'https://raw.githubusercontent.com/flaskcode/security-rules/main/rules.json'
response = requests.get(url)

if response.status_code == 200:
    update_security_rules(response.text)
```

---

## 📊 Structure du Fichier

### Format JSON

```json
{
  "version": "1.0.0",
  "last_updated": "2025-11-19",
  "rules": {
    "dangerous_functions": [...],
    "dangerous_imports": [...],
    "regex_patterns": [...],
    "secret_keywords": [...],
    "subprocess_checks": {...},
    "best_practices": [...]
  },
  "metadata": {...}
}
```

### Sections

#### 1. dangerous_functions
```json
{
  "function": "eval",
  "severity": "critical",
  "category": "code_injection",
  "code": "EVAL_USAGE",
  "message": "Description du problème",
  "recommendation": "Comment corriger",
  "cwe": "CWE-95",
  "owasp": "A03:2021 - Injection"
}
```

#### 2. dangerous_imports
```json
{
  "module": "pickle",
  "severity": "high",
  "category": "deserialization",
  "code": "PICKLE_IMPORT",
  "message": "Description",
  "recommendation": "Solution",
  "cwe": "CWE-502",
  "owasp": "A08:2021"
}
```

#### 3. regex_patterns
```json
{
  "pattern": "regex_pattern_here",
  "severity": "critical",
  "category": "sql_injection",
  "code": "SQL_INJECTION",
  "message": "Description",
  "recommendation": "Solution",
  "cwe": "CWE-89",
  "owasp": "A03:2021"
}
```

#### 4. secret_keywords
```json
[
  "password",
  "secret",
  "token",
  "api_key",
  ...
]
```

---

## ➕ Ajouter une Nouvelle Règle

### Exemple : Détecter os.system()

**Ajouter dans regex_patterns**
```json
{
  "pattern": "os\\.system\\s*\\(",
  "severity": "critical",
  "category": "command_injection",
  "code": "OS_SYSTEM",
  "message": "Utilisation de os.system() - Risque d'injection",
  "recommendation": "Utilisez subprocess.run() avec shell=False",
  "cwe": "CWE-78",
  "owasp": "A03:2021 - Injection"
}
```

### Exemple : Détecter yaml.load()

**Ajouter dans regex_patterns**
```json
{
  "pattern": "yaml\\.load\\s*\\([^,)]*\\)",
  "severity": "critical",
  "category": "deserialization",
  "code": "YAML_UNSAFE_LOAD",
  "message": "yaml.load() sans Loader - Risque",
  "recommendation": "Utilisez yaml.safe_load()",
  "cwe": "CWE-502",
  "owasp": "A08:2021"
}
```

---

## ✏️ Modifier une Règle Existante

### Exemple : Changer la sévérité de input()

**Avant**
```json
{
  "function": "input",
  "severity": "medium",
  ...
}
```

**Après**
```json
{
  "function": "input",
  "severity": "high",
  ...
}
```

### Exemple : Ajouter un mot-clé secret

**Dans secret_keywords**
```json
[
  "password",
  "secret",
  "token",
  "api_key",
  "bearer_token",  // ← Nouveau
  "oauth_secret"   // ← Nouveau
]
```

---

## 🗑️ Supprimer une Règle

### Méthode 1 : Supprimer l'entrée

```json
{
  "dangerous_functions": [
    {"function": "eval", ...},
    // Supprimer cette ligne pour désactiver la règle
    // {"function": "compile", ...},
    {"function": "exec", ...}
  ]
}
```

### Méthode 2 : Désactiver temporairement

**Ajouter un champ "enabled"**
```json
{
  "function": "compile",
  "enabled": false,  // ← Désactivé
  "severity": "high",
  ...
}
```

Puis modifier le code pour vérifier ce champ.

---

## 🔄 Versionning

### Incrémenter la Version

```json
{
  "version": "1.1.0",  // ← Incrémenter
  "last_updated": "2025-11-20",  // ← Mettre à jour
  ...
}
```

### Historique des Versions

**Créer un fichier CHANGELOG**
```
v1.1.0 (2025-11-20)
- Ajout détection os.system()
- Ajout détection yaml.load()
- Amélioration messages d'erreur

v1.0.0 (2025-11-19)
- Version initiale
- 10+ règles de base
```

---

## 🧪 Tester les Modifications

### Test 1 : Vérifier la Version

```bash
# Via l'API
curl http://localhost:5001/security/rules/version

# Résultat
{
  "success": true,
  "version": "1.0.0",
  "last_updated": "2025-11-19",
  "total_rules": 13
}
```

### Test 2 : Tester une Nouvelle Règle

```
1. Ajouter une règle dans security_rules.json
2. Sauvegarder
3. Créer un fichier de test avec le code concerné
4. Analyser avec l'analyseur de sécurité
5. Vérifier que le problème est détecté
```

### Test 3 : Vérifier le Backup

```bash
# Après une mise à jour via l'API
ls flaskcode/security_rules.json.backup

# Le fichier backup doit exister
```

---

## 📚 Références de Sécurité

### CWE (Common Weakness Enumeration)

- **CWE-78** : OS Command Injection
- **CWE-79** : Cross-site Scripting (XSS)
- **CWE-89** : SQL Injection
- **CWE-94** : Code Injection
- **CWE-95** : Eval Injection
- **CWE-502** : Deserialization of Untrusted Data
- **CWE-798** : Use of Hard-coded Credentials

**URL** : https://cwe.mitre.org/

### OWASP Top 10 (2021)

- **A01** : Broken Access Control
- **A03** : Injection
- **A05** : Security Misconfiguration
- **A07** : Identification and Authentication Failures
- **A08** : Software and Data Integrity Failures

**URL** : https://owasp.org/Top10/

---

## 🔧 API Routes

### GET /security/rules/version
```json
{
  "success": true,
  "version": "1.0.0",
  "last_updated": "2025-11-19",
  "total_rules": 13
}
```

### GET /security/rules
```json
{
  "success": true,
  "rules": {
    "version": "1.0.0",
    "rules": {...}
  }
}
```

### POST /security/rules
```
Body: rules=<JSON content>

Response:
{
  "success": true,
  "message": "Règles mises à jour",
  "backup": "security_rules.json.backup"
}
```

---

## 💡 Exemples de Règles Personnalisées

### Règle Personnalisée 1 : Détecter requests sans timeout

```json
{
  "pattern": "requests\\.(get|post|put|delete)\\([^)]*\\)",
  "severity": "medium",
  "category": "network_security",
  "code": "REQUESTS_NO_TIMEOUT",
  "message": "Requête HTTP sans timeout - Risque de blocage",
  "recommendation": "Ajoutez timeout=30 à vos requêtes",
  "cwe": "CWE-400",
  "owasp": "A05:2021"
}
```

### Règle Personnalisée 2 : Détecter Flask sans CSRF

```json
{
  "pattern": "@app\\.route.*methods.*POST",
  "severity": "high",
  "category": "csrf",
  "code": "NO_CSRF_PROTECTION",
  "message": "Route POST sans protection CSRF",
  "recommendation": "Utilisez Flask-WTF pour la protection CSRF",
  "cwe": "CWE-352",
  "owasp": "A01:2021"
}
```

### Règle Personnalisée 3 : Détecter print() de données sensibles

```json
{
  "pattern": "print\\s*\\([^)]*(?:password|token|secret)",
  "severity": "medium",
  "category": "information_disclosure",
  "code": "PRINT_SENSITIVE",
  "message": "print() de données sensibles - Risque de fuite",
  "recommendation": "Utilisez un logger avec niveau approprié",
  "cwe": "CWE-532",
  "owasp": "A04:2021"
}
```

---

## 🎓 Bonnes Pratiques

### Maintenance des Règles

1. **Versionnez** : Incrémentez la version à chaque modification
2. **Documentez** : Maintenez un CHANGELOG
3. **Testez** : Vérifiez chaque nouvelle règle
4. **Sauvegardez** : Gardez des backups
5. **Partagez** : Contribuez à la communauté

### Qualité des Règles

1. **Précision** : Évitez les faux positifs
2. **Clarté** : Messages compréhensibles
3. **Utilité** : Recommandations actionnables
4. **Références** : Ajoutez CWE et OWASP
5. **Exemples** : Fournissez du code corrigé

---

## 📁 Fichiers Créés/Modifiés

### Nouveaux Fichiers
1. **flaskcode/security_rules.json** : Base de règles
2. **SECURITY_RULES_UPDATE.md** : Ce guide

### Fichiers Modifiés
3. **flaskcode/security_analyzer.py** : Chargement des règles
4. **flaskcode/views.py** : Routes API pour les règles

---

## ✅ Avantages

### Flexibilité
- ✅ Règles externalisées (pas dans le code)
- ✅ Modification sans redéploiement
- ✅ Format JSON standard
- ✅ Facile à éditer

### Évolutivité
- ✅ Ajout de nouvelles règles simple
- ✅ Modification des règles existantes
- ✅ Suppression de règles obsolètes
- ✅ Versionning intégré

### Collaboration
- ✅ Partage facile des règles
- ✅ Contribution communautaire
- ✅ Mise à jour centralisée
- ✅ Backup automatique

---

## 🎉 Conclusion

**La base de sécurité est maintenant facilement mise à jour !**

Vous pouvez :
- ✅ Éditer le fichier JSON directement
- ✅ Ajouter de nouvelles règles
- ✅ Modifier les règles existantes
- ✅ Mettre à jour via l'API
- ✅ Versionner les changements
- ✅ Sauvegarder automatiquement

**FlaskCode Manager - Sécurité Évolutive !** 🛡️

---

*Guide créé le 19 novembre 2025*
*Fichier de règles : flaskcode/security_rules.json*

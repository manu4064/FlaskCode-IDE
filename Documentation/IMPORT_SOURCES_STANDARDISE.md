# ✅ Import Standardisé depuis Sources JSON

## 🎯 Objectif

Créer un système d'import standardisé et fonctionnel pour les règles de sécurité et patterns d'analyse depuis des sources JSON locales ou distantes.

## ✅ Résultat

### Règles Importées

**Règles de Sécurité:**
- Avant: 35 règles
- Après: **45 règles** (+10 de Bandit)

**Patterns d'Analyse:**
- Avant: 48 patterns
- Après: **68 patterns** (+20 de Pylint)

**Total: 113 règles (+95% d'augmentation depuis le début!)**

## 📁 Structure des Fichiers

```
sources_json/
├── security_rules_bandit.json      (10 règles Bandit)
└── analysis_patterns_pylint.json   (20 patterns Pylint)

flaskcode/
├── security_rules.json             (45 règles combinées)
├── analysis_rules.json             (68 patterns combinés)
└── security_sources.json           (5 sources configurées)

Scripts:
├── import_depuis_sources.py        (Import standardisé)
├── import_all_rules.py             (Import de base)
└── import_alertes_erreurs.py       (Import alertes/erreurs)
```

## 🔍 Sources Disponibles

### Sources Locales (Fonctionnelles)

1. **Bandit Security Rules**
   - URL: `http://localhost:8888/sources_json/security_rules_bandit.json`
   - Type: security
   - Contenu: 10 règles de sécurité Python
   - IDs: B101-B112

2. **Pylint Analysis Patterns**
   - URL: `http://localhost:8888/sources_json/analysis_patterns_pylint.json`
   - Type: analysis
   - Contenu: 20 patterns d'analyse
   - IDs: E0001-W0122

### Sources Externes (Exemples)

3. **OWASP Top 10** (désactivé par défaut)
4. **CWE Top 25** (désactivé par défaut)
5. **Python Security** (désactivé par défaut)

## 🚀 Utilisation

### 1. Import Local (Recommandé)

```bash
python import_depuis_sources.py
```

**Résultat:**
```
✓ 45 règles de sécurité (35 + 10 Bandit)
✓ 68 patterns d'analyse (48 + 20 Pylint)
```

### 2. Test de l'Import depuis URL

**Terminal 1 - Serveur HTTP:**
```bash
python import_depuis_sources.py --server
```

**Terminal 2 - Application Flask:**
```bash
python main.py
```

**Dans l'interface web:**
1. Accédez à `http://localhost:5001/security-manager`
2. Onglet "Sources Web"
3. Cliquez sur "Mettre à jour" pour Bandit ou Pylint
4. Ou utilisez "Mise à jour rapide" avec l'URL:
   - `http://localhost:8888/sources_json/security_rules_bandit.json`
   - Type: security

### 3. Vérification

```bash
python verifier_import.py
```

**Résultat:**
```
✓ Règles de sécurité: 45 éléments
✓ Patterns d'analyse: 68 éléments
✓ Sources web: 5 éléments
```

## 📊 Détail des Règles Importées

### Bandit Security Rules (10)

| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| B101 | Assert used | LOW | Détection d'assert statements |
| B102 | Exec used | CRITICAL | Utilisation dangereuse d'exec() |
| B103 | Bad file permissions | HIGH | Permissions de fichiers trop permissives |
| B104 | Hardcoded bind all | MEDIUM | Binding sur toutes les interfaces |
| B105 | Hardcoded password | CRITICAL | Mot de passe en dur |
| B106 | Hardcoded password funcarg | CRITICAL | Mot de passe dans argument |
| B107 | Hardcoded password default | CRITICAL | Mot de passe par défaut |
| B108 | Hardcoded tmp directory | MEDIUM | Répertoire temporaire en dur |
| B110 | Try except pass | LOW | Exception silencieuse |
| B112 | Try except continue | LOW | Exception ignorée |

### Pylint Analysis Patterns (20)

| ID | Nom | Sévérité | Catégorie |
|----|-----|----------|-----------|
| E0001 | Syntax error | ERROR | syntax |
| E0011 | Unrecognized file option | ERROR | configuration |
| E0012 | Bad option value | ERROR | configuration |
| E0101 | Return in __init__ | ERROR | bugs |
| E0102 | Function redefined | ERROR | bugs |
| E0103 | Not in loop | ERROR | syntax |
| E0104 | Return outside function | ERROR | syntax |
| E0105 | Yield outside function | ERROR | syntax |
| E0106 | Return arg in generator | ERROR | bugs |
| E0107 | Nonexistent operator | ERROR | syntax |
| W0101 | Unreachable code | WARNING | code_quality |
| W0102 | Dangerous default value | WARNING | bugs |
| W0104 | Pointless statement | WARNING | code_quality |
| W0105 | String statement | INFO | code_quality |
| W0106 | Expression not assigned | WARNING | code_quality |
| W0107 | Unnecessary pass | INFO | style |
| W0108 | Unnecessary lambda | INFO | style |
| W0109 | Duplicate key | WARNING | bugs |
| W0120 | Useless else on loop | WARNING | code_quality |
| W0122 | Exec used | WARNING | security |

## 🔧 Format JSON Standardisé

### Règles de Sécurité

```json
{
  "rules": [
    {
      "id": "B101",
      "name": "Assert used",
      "severity": "low|medium|high|critical",
      "pattern": "regex_pattern",
      "description": "Description de la vulnérabilité",
      "recommendation": "Comment corriger",
      "cwe": "CWE-XXX",
      "owasp": "AXX:2021",
      "source": "bandit"
    }
  ]
}
```

### Patterns d'Analyse

```json
{
  "patterns": [
    {
      "id": "E0001",
      "name": "Syntax error",
      "severity": "error|warning|info",
      "pattern": "regex_pattern",
      "category": "syntax|bugs|style|etc",
      "source": "pylint"
    }
  ]
}
```

## 🎨 Avantages

✅ **Import standardisé** - Format JSON cohérent  
✅ **Sources multiples** - Bandit, Pylint, et extensible  
✅ **Évite les doublons** - Vérification par ID  
✅ **Serveur HTTP intégré** - Test facile de l'import URL  
✅ **Traçabilité** - Chaque règle indique sa source  
✅ **Extensible** - Ajoutez facilement de nouvelles sources  

## 📝 Ajouter une Nouvelle Source

### 1. Créer le fichier JSON

```bash
# Créer sources_json/ma_source.json
{
  "rules": [
    {
      "id": "MS-001",
      "name": "Ma règle",
      "severity": "high",
      "pattern": "...",
      "description": "...",
      "recommendation": "...",
      "source": "ma_source"
    }
  ]
}
```

### 2. Ajouter dans import_depuis_sources.py

```python
SOURCES_LOCALES = {
    "security": [
        # ... sources existantes ...
        {
            "name": "Ma Source",
            "file": "sources_json/ma_source.json",
            "description": "Description de ma source"
        }
    ]
}
```

### 3. Réimporter

```bash
python import_depuis_sources.py
```

## 🧪 Tests

### Test Import Local

```bash
python import_depuis_sources.py
```

### Test Import URL

```bash
# Terminal 1
python import_depuis_sources.py --server

# Terminal 2
curl http://localhost:8888/sources_json/security_rules_bandit.json
```

### Test Routes

```bash
python test_security_routes.py
```

**Résultat attendu:**
```
✓ GET /security/rules → 45 règles récupérées
✓ GET /security/analysis-rules → 68 patterns récupérés
```

## 🎉 Résultat Final

**Progression:**
- Départ: 25 règles + 33 patterns = 58 total
- Étape 1: 35 règles + 48 patterns = 83 total (+43%)
- **Étape 2: 45 règles + 68 patterns = 113 total (+95%!)**

**Sources:**
- Règles de base (25)
- Alertes personnalisées (10)
- Bandit (10)
- Erreurs personnalisées (15)
- Pylint (20)
- **Total: 5 sources différentes!**

**Toutes les règles sont maintenant disponibles et fonctionnelles!** 🎉

# Guide d'Import depuis URL - Gestionnaire de Sécurité

## 🎯 Problème Résolu

Les routes backend pour l'import depuis URL étaient manquantes. Elles ont maintenant été ajoutées à `flaskcode/views.py`.

## ✅ Routes Ajoutées

### Routes du Gestionnaire de Sécurité

```python
GET  /security-manager              # Page du gestionnaire
GET  /security/rules                # Récupérer les règles de sécurité
POST /security/rules                # Sauvegarder les règles de sécurité
GET  /security/analysis-rules       # Récupérer les patterns d'analyse
POST /security/analysis-rules       # Sauvegarder les patterns d'analyse
GET  /security/config               # Récupérer la configuration
POST /security/config               # Sauvegarder la configuration
GET  /security/sources              # Récupérer les sources web
POST /security/update-from-url      # Importer depuis une URL
```

## 🚀 Comment Utiliser l'Import depuis URL

### 1. Via l'Interface Web

1. Accédez à `/security-manager`
2. Allez dans l'onglet "Sources Web"
3. Dans la section "Mise à jour rapide":
   - Entrez l'URL du fichier JSON
   - Sélectionnez le type (security ou analysis)
   - Cliquez sur "Télécharger"

### 2. Format des Fichiers JSON

#### Pour les Règles de Sécurité

```json
{
  "rules": [
    {
      "id": "SEC-001",
      "name": "Nom de la règle",
      "severity": "critical|high|medium|low",
      "pattern": "regex_pattern",
      "description": "Description de la vulnérabilité",
      "recommendation": "Comment corriger",
      "cwe": "CWE-XXX",
      "owasp": "AXX:2021"
    }
  ]
}
```

#### Pour les Patterns d'Analyse

```json
{
  "patterns": [
    {
      "id": "ANAL-001",
      "name": "Nom du pattern",
      "severity": "error|warning|info",
      "pattern": "regex_pattern",
      "category": "code_quality|performance|etc"
    }
  ]
}
```

### 3. Tester avec les Fichiers d'Exemple

Deux fichiers d'exemple ont été créés:

- `example_security_rules.json` - 3 règles de sécurité web
- `example_analysis_rules.json` - 3 patterns d'analyse

#### Test Local

Pour tester localement, vous devez servir ces fichiers via HTTP. Options:

**Option A: Serveur Python simple**
```bash
# Dans un nouveau terminal
python -m http.server 8888
```

Puis dans l'interface:
- URL: `http://localhost:8888/example_security_rules.json`
- Type: security

**Option B: Utiliser un service comme GitHub Gist**
1. Créez un Gist public avec votre fichier JSON
2. Utilisez l'URL "Raw" du Gist

**Option C: Utiliser les règles déjà importées**
Les règles complètes sont déjà dans:
- `flaskcode/security_rules.json` (25 règles)
- `flaskcode/analysis_rules.json` (33 patterns)

### 4. Via l'API (curl)

```bash
# Importer des règles de sécurité
curl -X POST http://localhost:5000/security/update-from-url \
  -H "Content-Type: application/json" \
  -d '{
    "url": "http://example.com/rules.json",
    "type": "security"
  }'

# Importer des patterns d'analyse
curl -X POST http://localhost:5000/security/update-from-url \
  -H "Content-Type: application/json" \
  -d '{
    "url": "http://example.com/patterns.json",
    "type": "analysis"
  }'
```

## 🔍 Vérification

### Vérifier que les routes fonctionnent

```bash
# Tester la récupération des règles
curl http://localhost:5000/security/rules

# Tester la récupération des patterns
curl http://localhost:5000/security/analysis-rules

# Tester la récupération des sources
curl http://localhost:5000/security/sources
```

### Vérifier les fichiers

```bash
# Voir les règles de sécurité
cat flaskcode/security_rules.json

# Voir les patterns d'analyse
cat flaskcode/analysis_rules.json

# Voir les sources configurées
cat flaskcode/security_sources.json
```

## 📝 Format de Réponse

### Succès

```json
{
  "success": true,
  "message": "X règles importées avec succès",
  "rules_count": X,
  "duration": 0.XX
}
```

### Erreur

```json
{
  "success": false,
  "message": "Description de l'erreur"
}
```

## ⚠️ Notes Importantes

1. **Format JSON requis**: Les URLs doivent pointer vers des fichiers JSON valides
2. **Structure obligatoire**: 
   - Règles de sécurité: clé `"rules"` à la racine
   - Patterns d'analyse: clé `"patterns"` à la racine
3. **Timeout**: Les requêtes ont un timeout de 30 secondes
4. **Écrasement**: L'import remplace complètement les règles existantes
5. **Sauvegarde**: Faites une copie avant d'importer de nouvelles règles

## 🎨 Sources Web Configurées

Les sources suivantes sont pré-configurées dans `security_sources.json`:

1. **OWASP Top 10** (security)
2. **CWE Top 25** (security)
3. **SANS Top 25** (security)
4. **Python Security Patterns** (analysis)
5. **Bandit Rules** (analysis)

Note: Ces sources pointent vers des pages web, pas des fichiers JSON. Pour les utiliser, vous devrez:
- Créer des fichiers JSON à partir de ces sources
- Les héberger quelque part
- Utiliser l'URL de votre fichier JSON

## 🔄 Réimport Automatique

Pour réimporter toutes les règles par défaut:

```bash
python import_all_rules.py
```

Cela restaurera:
- 25 règles de sécurité complètes
- 33 patterns d'analyse détaillés
- 5 sources web configurées

## 🐛 Dépannage

### "Erreur de téléchargement"
- Vérifiez que l'URL est accessible
- Vérifiez votre connexion internet
- Essayez avec curl pour tester l'URL

### "Format JSON invalide"
- Vérifiez la structure du JSON
- Assurez-vous que la clé "rules" ou "patterns" existe
- Validez votre JSON sur jsonlint.com

### "Aucune mise à jour ne fonctionne"
- Vérifiez que le serveur Flask est démarré
- Vérifiez la console du navigateur pour les erreurs
- Vérifiez les logs du serveur Flask

## ✨ Prochaines Étapes

1. Démarrez votre application Flask
2. Accédez à `/security-manager`
3. Les règles sont déjà chargées (25 + 33)
4. Testez l'import avec les fichiers d'exemple
5. Créez vos propres règles personnalisées

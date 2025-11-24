# Documentation des Routes API - FlaskCode IDE

## Table des Matières

1. [Gestion des Applications](#gestion-des-applications)
2. [Éditeur de Code](#éditeur-de-code)
3. [Gestion de Versions (Git)](#gestion-de-versions-git)
4. [Système de Logs](#système-de-logs)
5. [Base de Données](#base-de-données)
6. [Configuration](#configuration)
7. [Proxy Applications](#proxy-applications)

---

## Gestion des Applications

### Liste des applications
```
GET /apps
```
**Réponse**: `{"apps": ["app1", "app2", ...]}`

### Créer une application
```
POST /apps
Body: app_name=mon_app
```
**Réponse**: `{"success": true, "app": "mon_app"}`

### Démarrer une application
```
POST /apps/<app_name>/start
Body: port=6000 (optionnel)
```
**Réponse**: `{"success": true, "message": "Started", "port": 6000}`

### Arrêter une application
```
POST /apps/<app_name>/stop
```
**Réponse**: `{"success": true, "message": "Stopped"}`

### Supprimer une application
```
POST /apps/<app_name>/delete
```
**Réponse**: `{"success": true, "message": "Application deleted successfully"}`

### Exporter une application
```
GET /apps/<app_name>/export
```
**Réponse**: Fichier ZIP en téléchargement

### Importer une application
```
POST /apps/import
Body: file=<fichier.zip>
```
**Réponse**: `{"success": true, "message": "Application imported successfully", "app": "nom_app"}`

### Statut d'une application
```
GET /apps/<app_name>/status
```
**Réponse**: `{"running": true, "port": 6000}`

---

## Éditeur de Code

### Interface éditeur
```
GET /<app_name>/
```
**Réponse**: Page HTML avec Monaco Editor

### Récupérer un fichier
```
GET /<app_name>/resource-data/<path>.txt
HEAD /<app_name>/resource-data/<path>.txt
```
**Réponse**: Contenu du fichier en texte brut

### Sauvegarder un fichier
```
POST /<app_name>/update-resource-data/<path>
Body: resource_data=<contenu>&is_new_resource=0
```
**Réponse**: `{"success": true, "message": "File saved successfully"}`

### Supprimer un fichier
```
POST /<app_name>/delete-resource/<path>
```
**Réponse**: `{"success": true, "message": "File deleted successfully"}`

### Créer un dossier
```
POST /<app_name>/create-folder/<path>
```
**Réponse**: `{"success": true, "message": "Folder created successfully"}`

### Upload de fichiers
```
POST /<app_name>/upload-file
Body: files[]=<fichier1>&files[]=<fichier2>&target_path=<chemin>
```
**Réponse**: `{"success": true, "message": "2 file(s) uploaded successfully"}`

### Déplacer un fichier/dossier
```
POST /<app_name>/move-resource
Body: source_path=<source>&target_path=<destination>
```
**Réponse**: `{"success": true, "message": "Moved successfully"}`

---

## Gestion de Versions (Git)

### Initialiser Git
```
POST /<app_name>/git/init
```
**Réponse**: `{"success": true, "message": "Dépôt Git initialisé"}`

### Statut Git
```
GET /<app_name>/git/status
```
**Réponse**: 
```json
{
  "success": true,
  "files": [
    {"status": "M", "file": "app.py"},
    {"status": "A", "file": "new_file.py"}
  ]
}
```

### Créer un commit
```
POST /<app_name>/git/commit
Body: message=Mon commit&author=User <user@email.com>
```
**Réponse**: `{"success": true, "message": "Commit créé avec succès"}`

### Historique des commits
```
GET /<app_name>/git/log?limit=20
```
**Réponse**:
```json
{
  "success": true,
  "commits": [
    {
      "hash": "abc123...",
      "author": "User",
      "email": "user@email.com",
      "date": "2024-01-15 10:30:00",
      "message": "Initial commit"
    }
  ]
}
```

### Différences
```
GET /<app_name>/git/diff?commit=abc123
```
**Réponse**: `{"success": true, "diff": "diff --git a/app.py..."}`

### Liste des branches
```
GET /<app_name>/git/branches
```
**Réponse**:
```json
{
  "success": true,
  "branches": [
    {"name": "main", "current": true},
    {"name": "develop", "current": false}
  ],
  "current": "main"
}
```

### Changer de branche
```
POST /<app_name>/git/checkout
Body: branch=develop&create=false
```
**Réponse**: `{"success": true, "message": "Branche develop activée"}`

### Annuler un commit
```
POST /<app_name>/git/revert
Body: commit=abc123
```
**Réponse**: `{"success": true, "message": "Commit annulé"}`

---

## Système de Logs

### Récupérer les logs
```
GET /apps/<app_name>/logs?limit=100
```
**Réponse**:
```json
{
  "success": true,
  "logs": [
    {
      "id": 1,
      "app_name": "mon_app",
      "timestamp": "2024-01-15 10:30:45",
      "log_type": "start",
      "message": "Application démarrée sur le port 6000",
      "details": null
    }
  ]
}
```

### Récupérer les erreurs
```
GET /apps/<app_name>/errors?limit=10
```
**Réponse**: Même format que /logs mais uniquement les erreurs

### Effacer les logs
```
POST /apps/<app_name>/clear-logs
```
**Réponse**: `{"success": true, "message": "Logs cleared"}`

---

## Base de Données

### Liste des tables
```
GET /<app_name>/db/tables?db_path=database.db
```
**Réponse**: `{"success": true, "tables": ["users", "posts", ...]}`

### Schéma d'une table
```
GET /<app_name>/db/schema/<table_name>?db_path=database.db
```
**Réponse**:
```json
{
  "success": true,
  "columns": [
    {
      "cid": 0,
      "name": "id",
      "type": "INTEGER",
      "notnull": true,
      "default": null,
      "pk": true
    }
  ]
}
```

### Exécuter une requête SQL
```
POST /<app_name>/db/query
Body: query=SELECT * FROM users&db_path=database.db
```
**Réponse**:
```json
{
  "success": true,
  "results": [
    {"id": 1, "name": "John", "email": "john@example.com"}
  ],
  "rowcount": 1
}
```

### Données d'une table
```
GET /<app_name>/db/data/<table_name>?limit=100&offset=0&db_path=database.db
```
**Réponse**: Même format que /db/query

### Statistiques de la base
```
GET /<app_name>/db/stats?db_path=database.db
```
**Réponse**:
```json
{
  "success": true,
  "file_size": 12288,
  "file_size_mb": 0.01,
  "table_count": 3,
  "tables": [
    {"name": "users", "rows": 10},
    {"name": "posts", "rows": 25}
  ]
}
```

---

## Configuration

### Récupérer la configuration d'une app
```
GET /<app_name>/config
```
**Réponse**:
```json
{
  "success": true,
  "config": {
    "app_name": "mon_app",
    "port": 6000,
    "auto_start": false,
    "environment": "development",
    "python_version": "3.9",
    "requirements": "flask\nrequests",
    "env_vars": {"DEBUG": "1"}
  }
}
```

### Mettre à jour la configuration
```
POST /<app_name>/config
Body: port=6001&auto_start=true&environment=production
```
**Réponse**: `{"success": true, "message": "Configuration sauvegardée"}`

### Récupérer les paramètres globaux
```
GET /settings
```
**Réponse**:
```json
{
  "success": true,
  "settings": [
    {
      "key": "editor_theme",
      "value": "vs-light",
      "description": "Thème de l'éditeur Monaco"
    }
  ]
}
```

### Mettre à jour un paramètre global
```
POST /settings/<key>
Body: value=nouvelle_valeur
```
**Réponse**: `{"success": true, "message": "Paramètre sauvegardé"}`

---

## Proxy Applications

### Accéder à une application
```
GET|POST|PUT|DELETE /<app_name>/app/
GET|POST|PUT|DELETE /<app_name>/app/<path>
```
**Réponse**: Proxy transparent vers l'application Flask en cours d'exécution

**Exemple**:
- Application sur port 6000
- Accès via: `http://localhost:5000/mon_app/app/`
- Redirige vers: `http://localhost:6000/`

---

## Codes de Statut HTTP

- `200 OK`: Succès
- `400 Bad Request`: Paramètres invalides
- `404 Not Found`: Ressource non trouvée
- `500 Internal Server Error`: Erreur serveur
- `502 Bad Gateway`: Erreur proxy
- `503 Service Unavailable`: Application non démarrée

## Format des Réponses

Toutes les réponses JSON suivent ce format:

```json
{
  "success": true|false,
  "message": "Message descriptif",
  "data": {...}
}
```

## Authentification

🔒 **À venir**: Système d'authentification avec tokens JWT

## Rate Limiting

⚠️ **À implémenter**: Limitation du nombre de requêtes par IP

## WebSocket

🔄 **Prévu**: Stream en temps réel des logs via WebSocket

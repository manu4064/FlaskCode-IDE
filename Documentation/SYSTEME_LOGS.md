# Système de Logs pour FlaskCode

## Vue d'ensemble

Le système de logging capture automatiquement tous les événements des applications Flask gérées par FlaskCode et les stocke dans une base de données SQLite.

## Fonctionnalités

### 1. Capture automatique des événements

Le système enregistre automatiquement :
- **Démarrage** : Quand une application démarre
- **Arrêt** : Quand une application s'arrête normalement
- **Plantage** : Quand une application se termine avec une erreur
- **Erreurs** : Toutes les erreurs de démarrage ou d'exécution
- **Informations** : Événements informatifs (tentatives de démarrage, etc.)

### 2. Types de logs

- `start` : Démarrage de l'application
- `stop` : Arrêt normal
- `crash` : Plantage avec code d'erreur
- `error` : Erreur générale
- `warning` : Avertissement
- `info` : Information

### 3. Base de données SQLite

Les logs sont stockés dans `flaskcode_logs.db` avec la structure suivante :

```sql
CREATE TABLE app_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    app_name TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    log_type TEXT NOT NULL,
    message TEXT NOT NULL,
    details TEXT
)
```

### 4. Interface utilisateur

Dans le panneau de contrôle, chaque application dispose d'un bouton **Logs** qui ouvre une modal affichant :
- L'historique complet des logs
- Les logs colorés par type (erreur en rouge, succès en vert, etc.)
- La date/heure de chaque événement
- Les détails supplémentaires si disponibles

### 5. Actions disponibles

- **Actualiser** : Recharger les logs en temps réel
- **Effacer les logs** : Supprimer tous les logs d'une application
- **Auto-nettoyage** : Les logs sont automatiquement supprimés quand une application est supprimée

## Surveillance des processus

Un thread de surveillance est créé pour chaque application démarrée :
- Vérifie si le processus démarre correctement (2 secondes)
- Détecte les plantages immédiats
- Surveille l'état du processus toutes les 5 secondes
- Enregistre le code de retour en cas d'arrêt

## API

### Routes disponibles

```python
GET  /apps/<app_name>/logs        # Récupérer les logs (limit=100 par défaut)
GET  /apps/<app_name>/errors      # Récupérer uniquement les erreurs (limit=10)
POST /apps/<app_name>/clear-logs  # Effacer tous les logs
```

### Utilisation programmatique

```python
from flaskcode.app_logger import log_app_event, get_app_logs, get_recent_errors

# Enregistrer un événement
log_app_event('mon_app', 'error', 'Erreur de connexion', 'Détails: timeout')

# Récupérer les logs
logs = get_app_logs('mon_app', limit=50)

# Récupérer les erreurs récentes
errors = get_recent_errors('mon_app', limit=5)
```

## Avantages

1. **Débogage facile** : Voir immédiatement pourquoi une application ne démarre pas
2. **Historique complet** : Tous les événements sont conservés
3. **Performance** : SQLite est rapide et léger
4. **Thread-safe** : Utilisation de locks pour éviter les conflits
5. **Pas de configuration** : Fonctionne automatiquement dès l'installation

## Exemple de logs

```
2024-01-15 10:30:45 | start | Application démarrée sur le port 6000
2024-01-15 10:30:47 | info  | Application démarrée avec succès
2024-01-15 10:35:12 | stop  | Application arrêtée manuellement
2024-01-15 10:36:00 | start | Application démarrée sur le port 6001
2024-01-15 10:36:02 | crash | Application plantée (code: 1)
                            | Le processus s'est terminé avec le code d'erreur 1
```

## Maintenance

La base de données est créée automatiquement au premier démarrage. Pour réinitialiser complètement :

```bash
# Supprimer la base de données
rm flaskcode_logs.db

# Elle sera recréée au prochain démarrage
```

## Limitations actuelles

- Les logs stdout/stderr des applications ne sont pas encore capturés (prévu pour v2)
- Pas de limite de taille de la base de données (à implémenter si nécessaire)
- Pas d'export des logs en fichier (peut être ajouté facilement)

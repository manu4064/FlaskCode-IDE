# Architecture Complète de FlaskCode IDE

## Vue d'ensemble

FlaskCode est un IDE web complet pour le développement, le déploiement et la gestion d'applications Flask avec éditeur Monaco, gestion de versions, base de données intégrée et système de logs.

## Architecture Globale

```
┌─────────────────────────────────────────────────────────────────┐
│                        FlaskCode IDE                             │
├─────────────────────────────────────────────────────────────────┤
│  Panneau de Contrôle  │  Éditeur Monaco  │  Gestion Versions   │
│  - Créer/Supprimer    │  - Édition code  │  - Git intégré      │
│  - Start/Stop         │  - Syntaxe       │  - Commits          │
│  - Import/Export      │  - Auto-complete │  - Branches         │
│  - Logs & Monitoring  │  - Multi-fichiers│  - Historique       │
├─────────────────────────────────────────────────────────────────┤
│                    Base de Données SQLite                        │
│  - Logs applications  │  - Configurations │  - Métadonnées     │
│  - Historique versions│  - Utilisateurs   │  - Statistiques    │
├─────────────────────────────────────────────────────────────────┤
│                    Système de Fichiers                           │
│  apps/                │  flaskcode/       │  data/             │
│  - app1/             │  - templates/     │  - logs.db         │
│  - app2/             │  - static/        │  - versions.db     │
│  - app3/             │  - views.py       │  - config.db       │
└─────────────────────────────────────────────────────────────────┘
```

## Modules Principaux

### 1. Gestion des Applications (Application Management)

**Fichier**: `flaskcode/views.py`

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/` | GET | Panneau de contrôle principal |
| `/apps` | GET | Liste toutes les applications |
| `/apps` | POST | Créer une nouvelle application |
| `/apps/<app_name>/start` | POST | Démarrer une application |
| `/apps/<app_name>/stop` | POST | Arrêter une application |
| `/apps/<app_name>/restart` | POST | Redémarrer une application |
| `/apps/<app_name>/delete` | POST | Supprimer une application |
| `/apps/<app_name>/export` | GET | Exporter en ZIP |
| `/apps/import` | POST | Importer depuis ZIP |
| `/apps/<app_name>/status` | GET | Statut de l'application |

### 2. Éditeur de Code (Code Editor)

**Fichier**: `flaskcode/views.py`, `flaskcode/static/js/flaskcode.js`

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/<app_name>/` | GET | Interface éditeur Monaco |
| `/<app_name>/resource-data/<path>.txt` | GET/HEAD | Récupérer contenu fichier |
| `/<app_name>/update-resource-data/<path>` | POST | Sauvegarder fichier |
| `/<app_name>/delete-resource/<path>` | POST | Supprimer fichier |
| `/<app_name>/create-folder/<path>` | POST | Créer dossier |
| `/<app_name>/upload-file` | POST | Upload fichiers |
| `/<app_name>/move-resource` | POST | Déplacer fichier/dossier |

### 3. Gestion de Versions (Version Control)

**Fichier**: `flaskcode/version_control.py` (à créer)

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/<app_name>/git/init` | POST | Initialiser dépôt Git |
| `/<app_name>/git/status` | GET | Statut Git |
| `/<app_name>/git/commit` | POST | Créer commit |
| `/<app_name>/git/log` | GET | Historique commits |
| `/<app_name>/git/diff` | GET | Différences |
| `/<app_name>/git/branches` | GET | Liste branches |
| `/<app_name>/git/checkout` | POST | Changer de branche |
| `/<app_name>/git/revert` | POST | Annuler commit |

### 4. Système de Logs (Logging System)

**Fichier**: `flaskcode/app_logger.py`

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/apps/<app_name>/logs` | GET | Récupérer logs |
| `/apps/<app_name>/errors` | GET | Récupérer erreurs |
| `/apps/<app_name>/clear-logs` | POST | Effacer logs |
| `/apps/<app_name>/export-logs` | GET | Exporter logs CSV |
| `/apps/<app_name>/logs/stream` | GET | Stream logs temps réel |

### 5. Base de Données (Database Management)

**Fichier**: `flaskcode/database_manager.py` (à créer)

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/<app_name>/db/tables` | GET | Liste tables |
| `/<app_name>/db/query` | POST | Exécuter requête SQL |
| `/<app_name>/db/export` | GET | Exporter base |
| `/<app_name>/db/import` | POST | Importer base |
| `/<app_name>/db/backup` | POST | Créer backup |
| `/<app_name>/db/restore` | POST | Restaurer backup |

### 6. Authentification (Authentication)

**Fichier**: `flaskcode/auth.py` (à créer)

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/login` | GET/POST | Page de connexion |
| `/logout` | POST | Déconnexion |
| `/register` | GET/POST | Inscription |
| `/users` | GET | Liste utilisateurs |
| `/users/<id>` | PUT | Modifier utilisateur |
| `/users/<id>` | DELETE | Supprimer utilisateur |

### 7. Proxy Applications (App Routing)

**Fichier**: `flaskcode/views.py`

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/<app_name>/app/` | ALL | Proxy vers application |
| `/<app_name>/app/<path>` | ALL | Proxy avec sous-routes |

### 8. Configuration (Settings)

**Fichier**: `flaskcode/config_manager.py` (à créer)

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/settings` | GET | Page paramètres |
| `/settings/general` | POST | Paramètres généraux |
| `/settings/editor` | POST | Paramètres éditeur |
| `/settings/apps` | POST | Paramètres applications |
| `/<app_name>/config` | GET | Config application |
| `/<app_name>/config` | POST | Modifier config |

### 9. Monitoring & Statistiques

**Fichier**: `flaskcode/monitoring.py` (à créer)

#### Routes

| Route | Méthode | Description |
|-------|---------|-------------|
| `/apps/<app_name>/stats` | GET | Statistiques app |
| `/apps/<app_name>/performance` | GET | Métriques performance |
| `/apps/<app_name>/health` | GET | Health check |
| `/dashboard` | GET | Dashboard global |

## Structure des Bases de Données

### 1. flaskcode_logs.db

```sql
-- Logs des applications
CREATE TABLE app_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    app_name TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    log_type TEXT NOT NULL,
    message TEXT NOT NULL,
    details TEXT,
    INDEX idx_app_name (app_name),
    INDEX idx_timestamp (timestamp DESC)
);

-- Métriques de performance
CREATE TABLE app_metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    app_name TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    cpu_usage REAL,
    memory_usage REAL,
    request_count INTEGER,
    response_time REAL
);
```

### 2. flaskcode_versions.db

```sql
-- Historique des versions
CREATE TABLE version_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    app_name TEXT NOT NULL,
    commit_hash TEXT,
    commit_message TEXT,
    author TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    files_changed TEXT
);

-- Branches
CREATE TABLE branches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    app_name TEXT NOT NULL,
    branch_name TEXT NOT NULL,
    is_active BOOLEAN DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### 3. flaskcode_config.db

```sql
-- Configuration des applications
CREATE TABLE app_config (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    app_name TEXT NOT NULL UNIQUE,
    port INTEGER,
    auto_start BOOLEAN DEFAULT 0,
    environment TEXT DEFAULT 'development',
    python_version TEXT,
    requirements TEXT,
    env_vars TEXT
);

-- Utilisateurs
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    email TEXT,
    role TEXT DEFAULT 'developer',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Permissions
CREATE TABLE permissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    app_name TEXT,
    can_read BOOLEAN DEFAULT 1,
    can_write BOOLEAN DEFAULT 0,
    can_execute BOOLEAN DEFAULT 0,
    can_delete BOOLEAN DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## Améliorations Proposées

### Phase 1: Gestion de Versions (Priorité Haute)

1. **Intégration Git**
   - Initialisation automatique de dépôt Git
   - Interface pour commits, branches, merge
   - Visualisation des différences
   - Historique des modifications

2. **Éditeur de Script Amélioré**
   - Sélection de version Python
   - Test d'exécution avec affichage print()
   - Modification des scripts via interface
   - Programmation d'exécution (cron-like)

### Phase 2: Base de Données (Priorité Haute)

1. **Gestionnaire de Base de Données**
   - Interface pour créer/modifier tables
   - Éditeur de requêtes SQL
   - Export/Import de données
   - Visualisation des données

2. **Backups Automatiques**
   - Sauvegarde programmée
   - Restauration point-in-time
   - Gestion des snapshots

### Phase 3: Authentification (Priorité Moyenne)

1. **Système d'Authentification**
   - Login/Logout
   - Gestion des utilisateurs
   - Rôles et permissions
   - Sessions sécurisées

2. **Contrôle d'Accès**
   - Permissions par application
   - Audit des actions
   - Logs de sécurité

### Phase 4: Monitoring (Priorité Moyenne)

1. **Surveillance en Temps Réel**
   - CPU, RAM, Disque
   - Nombre de requêtes
   - Temps de réponse
   - Graphiques temps réel

2. **Alertes**
   - Notifications plantage
   - Seuils de performance
   - Emails/Webhooks

### Phase 5: Déploiement (Priorité Basse)

1. **Page de Garde**
   - Routage vers applications
   - Accès direct /app1, /app2, etc.
   - Redirection automatique

2. **Production Ready**
   - Mode production
   - Mise à jour en temps réel
   - Zero-downtime deployment

## Technologies Utilisées

- **Backend**: Flask, SQLite, GitPython
- **Frontend**: Monaco Editor, jQuery, Bootstrap
- **Monitoring**: psutil, threading
- **Version Control**: GitPython
- **Database**: SQLite3, SQLAlchemy (optionnel)

## Sécurité

1. **Authentification**: Sessions Flask sécurisées
2. **Validation**: Validation des entrées utilisateur
3. **Isolation**: Processus séparés par application
4. **Permissions**: Contrôle d'accès granulaire
5. **Logs**: Audit trail complet

## Performance

1. **Threading**: Surveillance asynchrone
2. **Caching**: Cache des ressources statiques
3. **Optimisation**: Index sur bases de données
4. **Lazy Loading**: Chargement à la demande

## Roadmap

### Version 1.0 (Actuelle)
- ✅ Gestion applications
- ✅ Éditeur Monaco
- ✅ Système de logs
- ✅ Import/Export

### Version 1.5 (Prochaine)
- 🔄 Gestion de versions Git
- 🔄 Base de données manager
- 🔄 Authentification
- 🔄 Monitoring avancé

### Version 2.0 (Future)
- ⏳ Déploiement production
- ⏳ Clustering
- ⏳ API REST complète
- ⏳ Plugins système

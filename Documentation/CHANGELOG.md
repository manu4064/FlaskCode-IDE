# Changelog - FlaskCode Manager

## [Phase 1] - 2025-11-19

### ✨ Nouvelles Fonctionnalités

#### Navigation
- Navbar complètement repensée avec 5 sections principales
- Indicateur système en temps réel (CPU) dans la navbar
- Navigation active avec mise en surbrillance de la page courante

#### Dashboard
- **Métriques système** avec graphiques dynamiques (CPU, Mémoire, Disque)
- **Graphiques historiques** avec Chart.js et sélection de période (1h/6h/24h)
- **Statistiques réseau** : requêtes sur 24h et connexions actives
- **Liste des applications actives** en temps réel
- **Système d'alertes** avec résolution interactive
- Actualisation automatique toutes les 5 secondes

#### Monitoring
- Suivi des requêtes HTTP (méthode, chemin, temps de réponse, IP)
- Suivi des connexions actives par application
- Statistiques de requêtes par heure
- API REST pour récupérer les statistiques

#### Applications
- **Page dédiée** pour consulter les applications accessibles
- Affichage des permissions (lecture/écriture/exécution/suppression)
- Cartes visuelles avec effets hover
- Barre de recherche pour filtrer les applications
- Accès rapide (Éditer/Ouvrir)

#### Panneau de Contrôle
- **Colonnes ressources** : CPU et RAM par application
- **Filtre de recherche** en temps réel
- Compteur d'applications filtrées
- Mise à jour automatique des ressources toutes les 5 secondes

#### Permissions
- API pour récupérer les permissions utilisateur
- API pour définir les permissions
- Intégration dans la page des applications accessibles

### 🔧 Améliorations Techniques

#### Base de Données
- Nouvelle table `http_requests` pour le suivi des requêtes
- Nouvelle table `active_connections` pour les connexions actives
- Index optimisés pour les performances

#### Backend
- `log_http_request()` : Enregistrement des requêtes HTTP
- `update_active_connection()` : Mise à jour des connexions
- `get_request_stats()` : Statistiques de requêtes
- `get_user_permissions()` : Récupération des permissions

#### Frontend
- Intégration de Chart.js 3.9.1 pour les graphiques
- Script global de monitoring dans le template de base
- Mise à jour automatique des indicateurs
- Interface responsive et moderne

### 📝 Nouvelles Routes

```
GET  /dashboard                    - Dashboard de monitoring
GET  /monitoring/requests          - Statistiques de requêtes
GET  /apps/accessible              - Applications accessibles
GET  /users/<id>/permissions       - Permissions utilisateur
POST /users/<id>/permissions       - Définir permissions
```

### 📦 Dépendances

- Chart.js 3.9.1 (CDN)
- psutil (Python)
- SQLite3

### 🐛 Corrections

- Correction de la navbar pour éviter les conflits de classes
- Amélioration de la gestion des erreurs dans le monitoring
- Optimisation des requêtes SQL avec index

---

## [Phase 2] - 2025-11-19

### ✨ Nouvelles Fonctionnalités

#### Terminal Intégré
- **Panneau terminal** interactif en bas de l'écran
- Exécution de commandes shell dans le dossier de l'application
- Historique des commandes (navigation ↑/↓)
- Affichage coloré (commandes, stdout, stderr)
- Boutons Clear et Close
- Timeout de 30 secondes

#### Vue des Erreurs
- **Panneau d'erreurs** dédié avec liste des erreurs récentes
- Affichage du type, message, timestamp et détails
- Bouton d'actualisation
- Design avec code couleur

#### Réduction de Dossiers
- Boutons +/- sur chaque dossier de l'arborescence
- Animation slide pour ouverture/fermeture
- Boutons globaux "Réduire tout" / "Développer tout"
- Icônes dynamiques

#### Ouverture Conditionnelle selon Format
- **Images** : Viewer avec affichage responsive et téléchargement
- **CSV/TSV** : Tableau HTML avec détection automatique du séparateur
- **Markdown** : Éditeur avec prévisualisation en temps réel
- **Autres** : Monaco Editor par défaut

### 🔧 Améliorations Techniques

#### Fichiers Créés
- `editor-advanced.js` : Terminal, erreurs, dossiers (200 lignes)
- `file-viewers.js` : Viewers spécialisés (250 lignes)
- `editor-advanced.css` : Styles avancés (180 lignes)
- `_editor_panels.html` : Templates panneaux (100 lignes)

#### Routes API
```
POST /<app_name>/terminal/execute    # Terminal
GET  /<app_name>/errors               # Erreurs
```

### 📦 Total Ajouté
- **~770 lignes de code**
- **2 routes API**
- **4 nouveaux fichiers**

## [Phase 3] - 2025-11-19

### ✨ Nouvelles Fonctionnalités

#### Gestion d'Environnements Python
- **Création d'environnements virtuels** (venv)
- **Installation de packages** via pip
- **Liste des environnements** avec cartes visuelles
- **Liste des packages** installés avec versions
- **Suppression d'environnements**
- **Interface utilisateur complète** avec modals
- **Page dédiée** `/python-envs-page`
- **Lien dans la navbar** (icône Python)
- Support Windows et Linux

#### Autocomplétion Python
- **Analyse des imports** (import, from...import)
- **Extraction des définitions** (fonctions, classes)
- **Suggestions contextuelles** basées sur les imports
- **Mots-clés Python** et built-ins
- **Membres des modules** importés
- **Signatures de fonctions**
- **Documentation inline**
- **Intégration Monaco Editor**

### 🔧 Améliorations Techniques

#### Backend
- `python_env_manager.py` : Gestion complète des environnements (300 lignes)
- `python_autocomplete.py` : Analyse et suggestions (200 lignes)
- Base de données `flaskcode_python_envs.db`

#### Frontend
- `python-autocomplete.js` : Intégration Monaco (150 lignes)
- `python_envs.html` : Interface utilisateur (350 lignes)

#### Routes API
```
GET    /python-envs-page                 # Page interface
GET    /python-envs                      # Liste environnements
POST   /python-envs                      # Créer environnement
GET    /python-envs/<id>                 # Détails
DELETE /python-envs/<id>                 # Supprimer
GET    /python-envs/<id>/packages        # Liste packages
POST   /python-envs/<id>/packages        # Installer package
POST   /python/analyze                   # Analyser code
POST   /python/suggestions               # Suggestions
GET    /python/module/<name>             # Info module
```

### 📦 Total Ajouté Phase 3
- **~1080 lignes de code**
- **5 nouveaux fichiers**
- **10 routes API**

## Prochaines Versions

### [Phase 4] - Synchronisation & Documentation (À venir)
- Gestion d'environnements Python
- Points d'arrêt et débogage
- Planifications fines
- Vue globale des planifications

### [Phase 4] - Synchronisation & Documentation (À venir)
- Surveillance prod/dev
- Documentation modifiable
- Habilitations avancées

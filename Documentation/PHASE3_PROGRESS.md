# Phase 3 - Scripts Avancés 🚧 EN COURS

## Fonctionnalités Implémentées

### 1. Gestion d'Environnements Python ✅

#### Backend Complet
- **Fichier** : `python_env_manager.py` (300+ lignes)
- **Base de données** : `flaskcode_python_envs.db`
  - Table `python_envs` : Environnements virtuels
  - Table `env_packages` : Packages installés

#### Fonctionnalités
- ✅ Création d'environnements virtuels (venv)
- ✅ Liste des environnements
- ✅ Suppression d'environnements
- ✅ Installation de packages (pip)
- ✅ Liste des packages installés
- ✅ Détection automatique de la version Python
- ✅ Support Windows et Linux

#### Routes API
```python
GET    /python-envs                      # Liste environnements
POST   /python-envs                      # Créer environnement
GET    /python-envs/<id>                 # Détails environnement
DELETE /python-envs/<id>                 # Supprimer environnement
GET    /python-envs/<id>/packages        # Liste packages
POST   /python-envs/<id>/packages        # Installer package
```

#### Fonctions Python
- `create_venv(name, python_version)` : Créer un venv
- `list_envs()` : Lister tous les environnements
- `get_env(env_id)` : Récupérer un environnement
- `install_package(env_id, package_name)` : Installer un package
- `list_packages(env_id)` : Lister les packages
- `delete_env(env_id)` : Supprimer un environnement
- `get_python_executable(env_id)` : Chemin de l'exécutable Python

## Fonctionnalités À Implémenter

### 2. Autocomplétion Avancée 🔄
- [ ] Analyse des imports Python
- [ ] Extraction des fonctions et classes
- [ ] Intégration avec Monaco Editor
- [ ] Suggestions contextuelles
- [ ] Documentation inline (docstrings)
- [ ] Support des modules standards
- [ ] Support des packages installés

### 3. Points d'Arrêt et Débogage 🔄
- [ ] Interface de débogage
- [ ] Points d'arrêt visuels
- [ ] Exécution pas à pas
- [ ] Inspection des variables
- [ ] Stack trace
- [ ] Console de débogage
- [ ] Breakpoints conditionnels

### 4. Planifications Fines 🔄
- [ ] Planification par minute
- [ ] Expressions cron avancées
- [ ] Calendrier visuel
- [ ] Exclusions de dates
- [ ] Dépendances entre scripts
- [ ] Retry automatique en cas d'échec

### 5. Vue Globale des Planifications 🔄
- [ ] Calendrier mensuel
- [ ] Timeline des exécutions
- [ ] Filtres par script/statut
- [ ] Export des planifications
- [ ] Statistiques d'exécution
- [ ] Prédiction de charge

## Architecture Technique

### Fichiers Créés
```
flaskcode/
├── python_env_manager.py     ✅ Gestion environnements (300 lignes)
└── views.py                   ✅ Routes API ajoutées
```

### Base de Données
```sql
-- Environnements Python
CREATE TABLE python_envs (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE,
    path TEXT,
    python_version TEXT,
    created_at DATETIME,
    is_active BOOLEAN
);

-- Packages installés
CREATE TABLE env_packages (
    id INTEGER PRIMARY KEY,
    env_id INTEGER,
    package_name TEXT,
    version TEXT,
    installed_at DATETIME,
    FOREIGN KEY (env_id) REFERENCES python_envs(id)
);
```

## Utilisation

### Créer un Environnement
```python
from flaskcode.python_env_manager import create_venv

result = create_venv('mon_env', 'python3.9')
# {'success': True, 'env_id': 1, 'path': '/path/to/env', ...}
```

### Installer un Package
```python
from flaskcode.python_env_manager import install_package

result = install_package(env_id=1, package_name='requests')
# {'success': True, 'package': 'requests', 'version': '2.28.0', ...}
```

### Via API REST
```bash
# Créer un environnement
curl -X POST http://localhost:5001/python-envs \
  -d "name=mon_env&python_version=python3"

# Installer un package
curl -X POST http://localhost:5001/python-envs/1/packages \
  -d "package_name=flask"

# Lister les environnements
curl http://localhost:5001/python-envs
```

## Interface Utilisateur (À Créer)

### Page Environnements Python
```
┌─────────────────────────────────────────┐
│ Environnements Python                   │
├─────────────────────────────────────────┤
│ [+ Nouvel Environnement]                │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ mon_env                             │ │
│ │ Python 3.9.7                        │ │
│ │ 15 packages installés               │ │
│ │ [Gérer] [Supprimer]                 │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ prod_env                            │ │
│ │ Python 3.10.2                       │ │
│ │ 23 packages installés               │ │
│ │ [Gérer] [Supprimer]                 │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

### Modal Gestion Packages
```
┌─────────────────────────────────────────┐
│ Packages - mon_env                      │
├─────────────────────────────────────────┤
│ [Installer un package]                  │
│ ┌─────────────────────────────────────┐ │
│ │ Package: [____________] [Installer] │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ Packages installés:                     │
│ • flask (2.0.1)                         │
│ • requests (2.28.0)                     │
│ • sqlalchemy (1.4.25)                   │
│ • ...                                   │
└─────────────────────────────────────────┘
```

## Prochaines Étapes

### Priorité 1 - Interface Environnements
1. Créer la page de gestion des environnements
2. Modal de création d'environnement
3. Modal de gestion des packages
4. Intégration dans scripts_manager.html

### Priorité 2 - Autocomplétion
1. Parser les imports Python
2. Extraire les définitions (fonctions, classes)
3. Intégrer avec Monaco Editor
4. Ajouter les suggestions

### Priorité 3 - Débogage
1. Interface de débogage
2. Points d'arrêt visuels
3. Exécution pas à pas
4. Inspection des variables

## Tests À Effectuer

- [ ] Création d'environnement
- [ ] Installation de packages
- [ ] Suppression d'environnement
- [ ] Liste des environnements
- [ ] Liste des packages
- [ ] Support Windows
- [ ] Support Linux
- [ ] Gestion des erreurs

## Notes Techniques

### Environnements Virtuels
- Utilise le module `venv` de Python
- Compatible Python 3.3+
- Isolation complète des packages
- Pas de conflit avec le système

### Installation de Packages
- Utilise `pip` de l'environnement
- Timeout de 5 minutes
- Capture stdout/stderr
- Enregistrement en base

### Sécurité
- Validation des noms d'environnements
- Timeout sur les opérations longues
- Isolation des environnements
- Pas d'exécution de code arbitraire

---

**Phase 3 - Progression : 20%** 🚧

**Prochaine étape** : Créer l'interface utilisateur pour les environnements Python

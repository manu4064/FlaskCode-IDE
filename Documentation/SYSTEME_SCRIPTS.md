# Système de Gestion de Scripts Python

## Vue d'ensemble

Le système de gestion de scripts permet d'enregistrer, exécuter et planifier des scripts Python directement depuis l'interface FlaskCode. Chaque script peut être configuré avec une version Python spécifique et exécuté manuellement ou automatiquement selon un planning.

## Fonctionnalités

### 1. Enregistrement de Scripts

#### Via l'Interface
1. Aller dans l'onglet "Scripts" de l'éditeur
2. Cliquer sur "Enregistrer un Script"
3. Remplir le formulaire :
   - **Nom du script** : Identifiant unique
   - **Chemin du fichier** : Chemin relatif depuis la racine de l'app
   - **Description** : Description optionnelle
   - **Version Python** : python3, python, python3.9, etc.

#### Via l'API
```bash
POST /<app_name>/scripts
Body:
  script_name: mon_script
  script_path: scripts/mon_script.py
  description: Script de traitement
  python_version: python3
```

### 2. Exécution de Scripts

#### Exécution Manuelle
1. Sélectionner un script dans la liste
2. Cliquer sur "Exécuter"
3. Voir les résultats en temps réel :
   - Sortie standard (stdout)
   - Erreurs (stderr)
   - Code de sortie
   - Durée d'exécution

#### Via l'API
```bash
POST /scripts/<script_id>/execute
Body (optionnel):
  args: ["arg1", "arg2"]  # Arguments pour le script
```

**Réponse** :
```json
{
  "success": true,
  "execution_id": 123,
  "exit_code": 0,
  "stdout": "Hello World\n",
  "stderr": "",
  "duration": 0.52
}
```

### 3. Planification d'Exécution

#### Types de Planification

**Intervalle (minutes)**
```
Type: interval
Valeur: 30
Résultat: Exécution toutes les 30 minutes
```

**Quotidien (HH:MM)**
```
Type: daily
Valeur: 14:30
Résultat: Exécution tous les jours à 14h30
```

**Hebdomadaire (jour:HH:MM)**
```
Type: weekly
Valeur: 1:09:00
Résultat: Exécution tous les mardis à 9h00
(0=lundi, 1=mardi, ..., 6=dimanche)
```

#### Via l'Interface
1. Sélectionner un script
2. Cliquer sur "Planifier"
3. Choisir le type et la valeur
4. Valider

#### Via l'API
```bash
POST /scripts/<script_id>/schedule
Body:
  schedule_type: daily
  schedule_value: 14:30
```

### 4. Historique des Exécutions

#### Via l'Interface
1. Sélectionner un script
2. Cliquer sur "Historique"
3. Voir toutes les exécutions passées
4. Cliquer sur "Détails" pour voir stdout/stderr

#### Via l'API
```bash
GET /scripts/<script_id>/executions?limit=50
```

**Réponse** :
```json
{
  "success": true,
  "executions": [
    {
      "id": 123,
      "script_id": 1,
      "started_at": "2024-01-15 10:30:00",
      "finished_at": "2024-01-15 10:30:05",
      "status": "success",
      "exit_code": 0,
      "stdout": "...",
      "stderr": "",
      "duration_seconds": 5.2,
      "triggered_by": "manual"
    }
  ]
}
```

### 5. Gestion des Planifications

#### Via l'Interface
1. Sélectionner un script
2. Cliquer sur "Planifications"
3. Voir toutes les planifications actives
4. Activer/Désactiver avec le bouton pause/play
5. Supprimer avec le bouton poubelle

#### Via l'API

**Lister les planifications**
```bash
GET /scripts/<script_id>/schedules?active_only=true
```

**Activer/Désactiver**
```bash
PUT /schedules/<schedule_id>
Body:
  is_active: true
```

**Supprimer**
```bash
DELETE /schedules/<schedule_id>
```

## Base de Données

### Table scripts
```sql
CREATE TABLE scripts (
    id INTEGER PRIMARY KEY,
    app_name TEXT NOT NULL,
    script_name TEXT NOT NULL,
    script_path TEXT NOT NULL,
    description TEXT,
    python_version TEXT DEFAULT 'python3',
    created_at DATETIME,
    updated_at DATETIME,
    UNIQUE(app_name, script_name)
);
```

### Table script_executions
```sql
CREATE TABLE script_executions (
    id INTEGER PRIMARY KEY,
    script_id INTEGER NOT NULL,
    started_at DATETIME,
    finished_at DATETIME,
    status TEXT,
    exit_code INTEGER,
    stdout TEXT,
    stderr TEXT,
    duration_seconds REAL,
    triggered_by TEXT,
    FOREIGN KEY (script_id) REFERENCES scripts(id)
);
```

### Table script_schedules
```sql
CREATE TABLE script_schedules (
    id INTEGER PRIMARY KEY,
    script_id INTEGER NOT NULL,
    schedule_type TEXT NOT NULL,
    schedule_value TEXT NOT NULL,
    is_active BOOLEAN DEFAULT 1,
    last_run DATETIME,
    next_run DATETIME,
    created_at DATETIME,
    FOREIGN KEY (script_id) REFERENCES scripts(id)
);
```

## Routes API Complètes

### Scripts

| Route | Méthode | Description |
|-------|---------|-------------|
| `/<app_name>/scripts` | GET | Liste les scripts |
| `/<app_name>/scripts` | POST | Enregistre un script |
| `/scripts/<id>` | GET | Récupère un script |
| `/scripts/<id>` | DELETE | Supprime un script |
| `/scripts/<id>/execute` | POST | Exécute un script |
| `/scripts/<id>/executions` | GET | Historique d'un script |
| `/scripts/executions` | GET | Toutes les exécutions |

### Planifications

| Route | Méthode | Description |
|-------|---------|-------------|
| `/scripts/<id>/schedule` | POST | Crée une planification |
| `/scripts/<id>/schedules` | GET | Liste les planifications |
| `/schedules` | GET | Toutes les planifications |
| `/schedules/<id>` | PUT | Modifie une planification |
| `/schedules/<id>` | DELETE | Supprime une planification |

## Exemples d'Utilisation

### Exemple 1 : Script de Backup Quotidien

**Script** : `scripts/backup.py`
```python
import os
import shutil
from datetime import datetime

# Créer un backup de la base de données
db_path = 'app.db'
backup_dir = 'backups'
os.makedirs(backup_dir, exist_ok=True)

timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
backup_path = f'{backup_dir}/backup_{timestamp}.db'

shutil.copy2(db_path, backup_path)
print(f'Backup créé: {backup_path}')
```

**Enregistrement** :
```bash
POST /mon_app/scripts
Body:
  script_name: backup_daily
  script_path: scripts/backup.py
  description: Backup quotidien de la base
  python_version: python3
```

**Planification** :
```bash
POST /scripts/1/schedule
Body:
  schedule_type: daily
  schedule_value: 02:00
```

### Exemple 2 : Script de Nettoyage Hebdomadaire

**Script** : `scripts/cleanup.py`
```python
import os
import time

# Supprimer les fichiers temporaires de plus de 7 jours
temp_dir = 'temp'
now = time.time()
week_ago = now - (7 * 24 * 60 * 60)

for filename in os.listdir(temp_dir):
    filepath = os.path.join(temp_dir, filename)
    if os.path.getmtime(filepath) < week_ago:
        os.remove(filepath)
        print(f'Supprimé: {filename}')
```

**Planification** :
```bash
POST /scripts/2/schedule
Body:
  schedule_type: weekly
  schedule_value: 0:03:00  # Lundi à 3h du matin
```

### Exemple 3 : Script de Monitoring

**Script** : `scripts/check_health.py`
```python
import requests
import sys

# Vérifier la santé de l'application
try:
    response = requests.get('http://localhost:5000/health', timeout=5)
    if response.status_code == 200:
        print('✓ Application en bonne santé')
        sys.exit(0)
    else:
        print(f'✗ Erreur: Status {response.status_code}')
        sys.exit(1)
except Exception as e:
    print(f'✗ Erreur: {e}')
    sys.exit(1)
```

**Planification** :
```bash
POST /scripts/3/schedule
Body:
  schedule_type: interval
  schedule_value: 5  # Toutes les 5 minutes
```

## Planificateur Automatique

Le planificateur s'exécute en arrière-plan et vérifie toutes les 30 secondes s'il y a des scripts à exécuter.

**Fonctionnement** :
1. Récupère les planifications actives dont `next_run <= now`
2. Exécute chaque script
3. Enregistre l'exécution dans `script_executions`
4. Calcule le prochain `next_run`
5. Met à jour `last_run` et `next_run`

**Démarrage** :
```python
from flaskcode.script_manager import start_scheduler
start_scheduler()  # Démarre automatiquement au lancement
```

## Sécurité

### Bonnes Pratiques

1. **Validation des chemins** : Les scripts doivent être dans le dossier de l'application
2. **Timeout** : Exécution limitée à 5 minutes maximum
3. **Isolation** : Chaque script s'exécute dans son propre processus
4. **Logs** : Toutes les exécutions sont enregistrées
5. **Permissions** : Nécessite d'être connecté (`@login_required`)

### Limitations

- Timeout de 5 minutes par exécution
- Pas d'exécution parallèle du même script
- Stdout/stderr limités en taille (stockage SQLite)

## Monitoring

### Métriques Disponibles

- Nombre total d'exécutions
- Taux de succès/échec
- Durée moyenne d'exécution
- Dernière exécution
- Prochaine exécution planifiée

### Alertes

Le système peut être étendu pour créer des alertes si :
- Un script échoue plusieurs fois de suite
- Un script dépasse un certain temps d'exécution
- Un script n'a pas été exécuté depuis longtemps

## Interface Utilisateur

### Onglet Scripts

**Liste des Scripts** (gauche) :
- Nom du script
- Description
- Clic pour sélectionner

**Détails du Script** (droite) :
- Informations complètes
- Boutons d'action :
  - ▶️ Exécuter
  - 🕐 Planifier
  - 📜 Historique
  - 📅 Planifications
  - 🗑️ Supprimer

### Modales

**Modal Enregistrer** :
- Formulaire complet
- Validation en temps réel
- Messages d'erreur

**Modal Planifier** :
- Sélection du type
- Aide contextuelle
- Calcul automatique de next_run

## Intégration avec d'Autres Modules

### Avec Monitoring
```python
# Créer une alerte si un script échoue
if execution['status'] == 'error':
    create_alert(app_name, 'script_failed', 'error', 
                f'Script {script_name} a échoué')
```

### Avec Logs
```python
# Logger les exécutions importantes
log_app_event(app_name, 'info', 
             f'Script {script_name} exécuté avec succès')
```

### Avec Git
```python
# Versionner les scripts
git.commit(f'Update script {script_name}')
```

## Roadmap

### Version Actuelle (2.0)
- ✅ Enregistrement de scripts
- ✅ Exécution manuelle
- ✅ Planification (interval, daily, weekly)
- ✅ Historique des exécutions
- ✅ Interface graphique complète

### Version Future (2.1)
- ⏳ Arguments personnalisés par exécution
- ⏳ Variables d'environnement par script
- ⏳ Dépendances Python (requirements)
- ⏳ Exécution en parallèle
- ⏳ Webhooks de notification
- ⏳ Export des logs en CSV
- ⏳ Graphiques de performance
- ⏳ Cron expression complète

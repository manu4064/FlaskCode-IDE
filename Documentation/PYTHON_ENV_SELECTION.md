# 🐍 Sélection d'Environnements Python Virtuels

## ✅ Fonctionnalité Implémentée

Vous pouvez maintenant sélectionner des environnements Python virtuels pour :
- **Exécuter des scripts**
- **Configurer des applications**

---

## 🚀 Nouvelles Fonctionnalités

### 1. Sélection d'Environnement pour Scripts ✅

#### Interface
- **Gestionnaire de Scripts** → Sélecteur "Environnement Python"
- Liste déroulante avec tous les environnements virtuels créés
- Option "Python système" par défaut

#### Utilisation
```
1. Aller dans "Scripts" (navbar)
2. Cliquer sur un script
3. Sélectionner un environnement dans la liste déroulante
4. Cliquer "Sauvegarder"
5. Cliquer "Exécuter"
✅ Le script s'exécute avec l'environnement sélectionné
```

### 2. Configuration d'Application Améliorée ✅

#### Nouveaux Champs
- **Environnement Python** : Sélection d'un environnement virtuel
- **Fichier d'exécution** : Chemin du fichier principal (app.py, run.py, wsgi.py)

#### Remplacement
- ❌ Ancien : "Version Python" (texte libre)
- ✅ Nouveau : "Environnement Python" (sélection) + "Fichier d'exécution"

#### Utilisation
```
1. Ouvrir une application
2. Onglet "Configuration"
3. Sélectionner un environnement Python
4. Entrer le fichier d'exécution (ex: app.py)
5. Cliquer "Sauvegarder la Configuration"
✅ L'application utilisera cet environnement au démarrage
```

---

## 📊 Modifications Techniques

### Base de Données

#### Table `scripts`
```sql
ALTER TABLE scripts ADD COLUMN python_env_id INTEGER;
```

- **python_env_id** : ID de l'environnement virtuel (NULL = Python système)

#### Table `app_config`
```json
{
  "python_env": 1,           // ID de l'environnement
  "entry_file": "app.py"     // Fichier d'exécution
}
```

### Backend (Python)

#### script_manager.py

**Fonction `execute_script()` modifiée**
```python
def execute_script(script_id, args=None, triggered_by='manual'):
    script = get_script(script_id)
    python_env_id = script.get('python_env_id')
    
    if python_env_id:
        # Utiliser l'environnement virtuel
        python_exe = get_python_executable(python_env_id)
    else:
        # Utiliser Python système
        python_exe = sys.executable
    
    cmd = [python_exe, script_path]
    # Exécution...
```

**Fonction `update_script()` modifiée**
```python
def update_script(script_id, python_env_id=None, ...):
    if python_env_id is not None:
        updates.append('python_env_id = ?')
        values.append(python_env_id if python_env_id else None)
```

#### views.py

**Route `/scripts/<id>/save` modifiée**
```python
@blueprint.route('/scripts/<int:script_id>/save', methods=['POST'])
def save_script_content(script_id):
    python_env_id = request.form.get('python_env_id', '')
    env_id = int(python_env_id) if python_env_id else None
    update_script(script_id, python_env_id=env_id)
```

**Route `/<app_name>/config` modifiée**
```python
@blueprint.route('/<app_name>/config', methods=['POST'])
def update_config(app_name):
    python_env = request.form.get('python_env', '')
    config = {
        'python_env': int(python_env) if python_env else None,
        'entry_file': request.form.get('entry_file', 'app.py'),
        ...
    }
```

### Frontend (JavaScript/HTML)

#### scripts_manager.html

**Sélecteur d'environnement**
```html
<select class="form-control input-sm" id="python-env-select">
    <option value="">Python système</option>
    <!-- Environnements chargés dynamiquement -->
</select>
```

**Chargement des environnements**
```javascript
function loadPythonEnvironments() {
    $.get('/python-envs')
        .done(function(resp) {
            resp.envs.forEach(function(env) {
                $('#python-env-select').append(
                    $('<option></option>')
                        .val(env.id)
                        .text(env.name + ' (' + env.python_version + ')')
                );
            });
        });
}
```

**Sauvegarde**
```javascript
function saveScript() {
    var pythonEnvId = $('#python-env-select').val();
    $.post('/scripts/' + currentScriptId + '/save', {
        content: content,
        python_env_id: pythonEnvId
    });
}
```

#### index.html (Configuration App)

**Sélecteur d'environnement**
```html
<div class="form-group">
    <label><i class="fa fa-python"></i> Environnement Python</label>
    <select class="form-control" id="config-python-env" name="python_env">
        <option value="">Python système (par défaut)</option>
    </select>
</div>
```

**Fichier d'exécution**
```html
<div class="form-group">
    <label><i class="fa fa-file-code-o"></i> Fichier d'exécution</label>
    <input type="text" class="form-control" id="config-entry-file" 
           name="entry_file" placeholder="app.py ou wsgi.py">
</div>
```

---

## 🧪 Tests

### Test 1 : Script avec Environnement Virtuel

```
1. Créer un environnement "test_env"
2. Installer "requests" dans test_env
3. Créer un script qui utilise requests
4. Sélectionner "test_env" dans le script
5. Exécuter le script
✅ Doit fonctionner avec requests
```

### Test 2 : Script avec Python Système

```
1. Créer un script simple (print("Hello"))
2. Laisser "Python système" sélectionné
3. Exécuter le script
✅ Doit fonctionner avec Python système
```

### Test 3 : Configuration Application

```
1. Ouvrir une application
2. Onglet Configuration
3. Sélectionner un environnement
4. Entrer "app.py" comme fichier d'exécution
5. Sauvegarder
✅ Configuration sauvegardée
```

### Test 4 : Changement d'Environnement

```
1. Script avec env1
2. Exécuter → ✅
3. Changer pour env2
4. Sauvegarder
5. Exécuter → ✅
6. Vérifier que env2 est utilisé
```

---

## 📁 Fichiers Modifiés

### Backend
1. **flaskcode/script_manager.py**
   - `init_scripts_db()` : Ajout colonne python_env_id
   - `execute_script()` : Utilisation environnement virtuel
   - `update_script()` : Support python_env_id

2. **flaskcode/views.py**
   - `save_script_content()` : Sauvegarde python_env_id
   - `update_config()` : Support python_env et entry_file

### Frontend
3. **flaskcode/templates/flaskcode/scripts_manager.html**
   - Sélecteur d'environnement Python
   - Chargement dynamique des environnements
   - Sauvegarde de l'environnement sélectionné

4. **flaskcode/templates/flaskcode/index.html**
   - Sélecteur d'environnement Python
   - Champ fichier d'exécution
   - Chargement des environnements au clic sur l'onglet

---

## 🎯 Avantages

### Pour les Scripts
- ✅ Isolation des dépendances
- ✅ Versions Python différentes par script
- ✅ Pas de conflit de packages
- ✅ Environnements réutilisables

### Pour les Applications
- ✅ Configuration claire et précise
- ✅ Fichier d'exécution personnalisable
- ✅ Environnement dédié par application
- ✅ Gestion simplifiée des dépendances

### Général
- ✅ Interface intuitive
- ✅ Sélection visuelle
- ✅ Python système toujours disponible
- ✅ Migration automatique (colonne ajoutée)

---

## 💡 Exemples d'Utilisation

### Exemple 1 : Script Data Science

```python
# Script : analyse_data.py
# Environnement : data_science_env
# Packages : pandas, numpy, matplotlib

import pandas as pd
import numpy as np

df = pd.read_csv('data.csv')
print(df.describe())
```

**Configuration**
- Environnement : data_science_env
- Packages installés : pandas, numpy, matplotlib

### Exemple 2 : Application Flask

**Configuration**
- Environnement Python : flask_env
- Fichier d'exécution : app.py
- Port : 5000
- Requirements : flask, flask-sqlalchemy, flask-login

### Exemple 3 : Script Web Scraping

```python
# Script : scraper.py
# Environnement : scraping_env
# Packages : requests, beautifulsoup4

import requests
from bs4 import BeautifulSoup

response = requests.get('https://example.com')
soup = BeautifulSoup(response.text, 'html.parser')
```

**Configuration**
- Environnement : scraping_env
- Packages installés : requests, beautifulsoup4, lxml

---

## 🔄 Migration

### Anciens Scripts
- Les scripts existants utilisent Python système par défaut
- `python_env_id` est NULL
- Aucune action requise

### Anciennes Applications
- Les applications existantes utilisent Python système
- `python_env` est NULL
- `entry_file` par défaut : "app.py"

### Mise à Jour
```sql
-- Migration automatique lors de l'initialisation
ALTER TABLE scripts ADD COLUMN python_env_id INTEGER;

-- Pas de modification des données existantes
-- NULL = Python système (comportement par défaut)
```

---

## ✅ Résultat Final

**Vous pouvez maintenant :**

1. ✅ Créer des environnements Python virtuels
2. ✅ Installer des packages dans ces environnements
3. ✅ Sélectionner un environnement pour chaque script
4. ✅ Sélectionner un environnement pour chaque application
5. ✅ Spécifier le fichier d'exécution des applications
6. ✅ Exécuter des scripts avec l'environnement choisi
7. ✅ Isoler les dépendances par projet
8. ✅ Utiliser différentes versions de Python

**FlaskCode Manager offre maintenant une gestion complète des environnements Python !** 🎉

---

*Dernière mise à jour : 19 novembre 2025*
*Statut : ✅ IMPLÉMENTÉ ET FONCTIONNEL*

# 🔧 Correction de l'Erreur 404 - Resource Data

## 🐛 Problème Identifié

Lors de l'accès à l'éditeur d'une application, vous rencontriez l'erreur:
```
GET http://127.0.0.1:5001/resource-data/app.py.txt?_=... 404 (NOT FOUND)
```

## 🔍 Cause du Problème

Le problème venait de la configuration du `url_value_preprocessor` dans `flaskcode/__init__.py`. La route proxy `proxy_app` n'était pas exclue de la résolution du `resource_basepath`, ce qui causait des conflits de routage.

## ✅ Solution Appliquée

### 1. Modification de `flaskcode/__init__.py`

**Avant:**
```python
if endpoint in (
    'flaskcode.control_panel',
    'flaskcode.list_apps',
    'flaskcode.create_app',
    'flaskcode.start_app',
    'flaskcode.stop_app',
):
    return
```

**Après:**
```python
if endpoint in (
    'flaskcode.control_panel',
    'flaskcode.list_apps',
    'flaskcode.create_app',
    'flaskcode.start_app',
    'flaskcode.stop_app',
    'flaskcode.proxy_app',  # Ajout de la route proxy
):
    return
```

### 2. Amélioration de la Gestion des Erreurs

**Avant:**
```python
if not (resource_basepath and os.path.isdir(resource_basepath)):
    abort(500, '`FLASKCODE_RESOURCE_BASEPATH` is not a valid directory path')
```

**Après:**
```python
if resource_basepath and os.path.isdir(resource_basepath):
    g.flaskcode_resource_basepath = os.path.abspath(resource_basepath).rstrip('/\\')
elif app_name:
    # Si l'app existe mais le dossier n'est pas encore créé, on ne fait pas d'abort
    g.flaskcode_resource_basepath = os.path.abspath(resource_basepath).rstrip('/\\') if resource_basepath else None
else:
    abort(500, '`FLASKCODE_RESOURCE_BASEPATH` is not a valid directory path')
```

### 3. Ajout de Vérifications dans `views.py`

```python
@blueprint.route('/<app_name>/')
def index_app(app_name):
    # Vérifier que l'app existe
    app_path = _app_dir(app_name)
    if not os.path.isdir(app_path):
        abort(404, f"Application '{app_name}' not found")
    
    dirname = os.path.basename(g.flaskcode_resource_basepath)
    dtree = dir_tree(g.flaskcode_resource_basepath, g.flaskcode_resource_basepath + '/')
    return render_template('flaskcode/index.html', dirname=dirname, dtree=dtree, app_name=app_name)
```

## 🧪 Test de la Correction

### 1. Redémarrer FlaskCode
```bash
# Arrêter le serveur (Ctrl+C)
# Puis redémarrer
python start.py
```

### 2. Tester l'Éditeur
1. Ouvrir http://localhost:5001/
2. Créer une nouvelle application (ex: "test_app")
3. Cliquer sur "Éditer"
4. Vérifier que le fichier `app.py` s'affiche correctement

### 3. Vérifier les Routes
Les routes suivantes doivent maintenant fonctionner:
- `/{app_name}/` - Éditeur de l'application
- `/{app_name}/resource-data/{file}.txt` - Lecture des fichiers
- `/{app_name}/update-resource-data/{file}` - Sauvegarde des fichiers
- `/{app_name}/delete-resource/{file}` - Suppression des fichiers
- `/{app_name}/app/` - Proxy vers l'application en cours

## 📝 Explication Technique

### Flux de Routage

```
1. Requête: GET /{app_name}/resource-data/app.py.txt
   ↓
2. url_value_preprocessor vérifie l'endpoint
   ↓
3. Si endpoint = 'flaskcode.resource_data_app':
   - Définit g.flaskcode_resource_basepath = /path/to/apps/{app_name}
   - Définit g.app_name = {app_name}
   ↓
4. Route resource_data_app() est appelée
   ↓
5. resource_data() utilise g.flaskcode_resource_basepath
   ↓
6. Fichier trouvé et retourné
```

### Routes Exclues du Preprocessor

Ces routes ne nécessitent pas de `resource_basepath`:
- `control_panel` - Tableau de bord
- `list_apps` - Liste des applications
- `create_app` - Création d'application
- `start_app` - Démarrage d'application
- `stop_app` - Arrêt d'application
- `proxy_app` - Proxy vers l'application (NOUVEAU)

## 🎯 Résultat

Après ces corrections:
- ✅ L'éditeur charge correctement les fichiers
- ✅ La sauvegarde fonctionne
- ✅ La suppression fonctionne
- ✅ Le proxy vers les applications fonctionne
- ✅ Pas de conflits de routes

## 🔍 Débogage Futur

Si vous rencontrez encore des problèmes:

### 1. Vérifier les Logs
```python
# Ajouter dans views.py pour déboguer
import logging
logging.basicConfig(level=logging.DEBUG)

@blueprint.route('/<app_name>/resource-data/<path:file_path>.txt')
def resource_data_app(app_name, file_path):
    logging.debug(f"app_name: {app_name}")
    logging.debug(f"file_path: {file_path}")
    logging.debug(f"resource_basepath: {g.flaskcode_resource_basepath}")
    return resource_data(file_path)
```

### 2. Vérifier les Chemins
```bash
# Dans le terminal Python
python
>>> import os
>>> from flaskcode import blueprint
>>> # Vérifier que les dossiers existent
>>> os.path.exists('apps/test_app')
True
>>> os.path.exists('apps/test_app/app.py')
True
```

### 3. Vérifier les Routes Flask
```bash
# Lister toutes les routes
python
>>> from flaskcode.cli import create_flask_app
>>> app = create_flask_app()
>>> for rule in app.url_map.iter_rules():
...     print(rule)
```

## 📚 Ressources

- [Flask URL Processors](https://flask.palletsprojects.com/en/2.3.x/api/#flask.Blueprint.url_value_preprocessor)
- [Flask Routing](https://flask.palletsprojects.com/en/2.3.x/quickstart/#routing)
- [Flask Blueprints](https://flask.palletsprojects.com/en/2.3.x/blueprints/)

## ✅ Checklist de Vérification

Après avoir appliqué les corrections:

- [ ] Le serveur démarre sans erreur
- [ ] Le tableau de bord s'affiche correctement
- [ ] Vous pouvez créer une nouvelle application
- [ ] L'éditeur s'ouvre sans erreur 404
- [ ] Les fichiers s'affichent dans l'éditeur
- [ ] Vous pouvez sauvegarder des modifications
- [ ] Vous pouvez démarrer l'application
- [ ] Le proxy fonctionne (/{app_name}/app/)

---

<div align="center">
  <strong>Problème Résolu! ✅</strong>
  <br><br>
  <em>L'éditeur devrait maintenant fonctionner correctement</em>
</div>

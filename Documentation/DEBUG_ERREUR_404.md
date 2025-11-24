# 🔍 Debug de l'Erreur 404 - Resource Data

## 🎯 Objectif

Ce guide vous aide à déboguer l'erreur 404 lors du chargement des fichiers dans l'éditeur.

---

## 📝 Étapes de Débogage

### 1. Redémarrer le Serveur

```bash
# Arrêter le serveur (Ctrl+C)
# Puis redémarrer
python start.py
```

### 2. Ouvrir la Console du Navigateur

1. Ouvrir http://localhost:5001/
2. Créer ou sélectionner une application
3. Cliquer sur "Éditer"
4. Appuyer sur `F12` pour ouvrir les outils de développement
5. Aller dans l'onglet "Console"

### 3. Vérifier les Messages de Debug

Vous devriez voir dans la console:
```javascript
App Name: test_app
Update Resource Base URL: /test_app/update-resource-data/
Resource URL Template: /test_app/resource-data/__pathname__.txt
```

### 4. Analyser les Résultats

#### ✅ Si vous voyez `App Name: test_app` (ou le nom de votre app)
**C'est bon!** L'app_name est correctement passé au template.

Les URLs devraient être:
- `/test_app/resource-data/app.py.txt` ✅
- `/test_app/update-resource-data/app.py` ✅

#### ❌ Si vous voyez `App Name:` (vide)
**Problème!** L'app_name n'est pas passé au template.

Les URLs seront incorrectes:
- `/resource-data/app.py.txt` ❌
- `/update-resource-data/app.py` ❌

---

## 🔧 Solutions selon le Problème

### Cas 1: App Name est Vide

**Cause:** La variable `app_name` n'est pas passée au template.

**Solution:**
1. Vérifier que vous accédez à l'éditeur via `/{app_name}/` et non `/`
2. Vérifier que l'application existe dans le dossier `apps/`
3. Redémarrer le serveur

**Vérification:**
```bash
# Vérifier que l'app existe
dir apps\test_app  # Windows
ls apps/test_app   # Linux/Mac
```

### Cas 2: Erreur 404 malgré App Name Correct

**Cause:** Les routes ne sont pas correctement configurées.

**Solution:**
1. Vérifier les routes avec le script de test:
```bash
python test_urls.py
```

2. Vérifier que les routes suivantes existent:
```
flaskcode.resource_data_app    /<app_name>/resource-data/<path:file_path>.txt
```

### Cas 3: URL Générée Incorrecte

**Cause:** Le JavaScript utilise une mauvaise configuration.

**Solution:**
1. Vérifier dans la console que `resourceUrlTemplate` contient bien `/{app_name}/`
2. Si non, vérifier le template `index.html`

---

## 🧪 Tests Manuels

### Test 1: Accès Direct à un Fichier

Essayez d'accéder directement à:
```
http://localhost:5001/test_app/resource-data/app.py.txt
```

**Résultat attendu:** Le contenu du fichier `app.py` s'affiche

**Si erreur 404:**
- Vérifier que `apps/test_app/app.py` existe
- Vérifier les permissions du fichier
- Vérifier les logs du serveur

### Test 2: Vérifier le Preprocessor

Ajouter un print dans `flaskcode/__init__.py`:

```python
@blueprint.url_value_preprocessor
def manipulate_url_values(endpoint, values):
    print(f"DEBUG: endpoint={endpoint}, values={values}")  # AJOUT
    if endpoint != 'flaskcode.static':
        # ... reste du code
```

Redémarrer et vérifier les logs.

### Test 3: Vérifier g.flaskcode_resource_basepath

Ajouter un print dans `flaskcode/views.py`:

```python
@blueprint.route('/<app_name>/resource-data/<path:file_path>.txt')
def resource_data_app(app_name, file_path):
    print(f"DEBUG: app_name={app_name}, file_path={file_path}")  # AJOUT
    print(f"DEBUG: resource_basepath={g.flaskcode_resource_basepath}")  # AJOUT
    return resource_data(file_path)
```

---

## 📊 Checklist de Vérification

Avant de continuer, vérifiez:

- [ ] Le serveur est redémarré
- [ ] L'application existe dans `apps/`
- [ ] Le fichier `app.py` existe dans `apps/{app_name}/`
- [ ] Vous accédez via `/{app_name}/` et non `/`
- [ ] La console du navigateur est ouverte (F12)
- [ ] Les messages de debug s'affichent
- [ ] `App Name` n'est pas vide dans la console

---

## 🎯 Résolution Finale

### Si App Name est Correct mais Erreur 404 Persiste

Le problème vient probablement du JavaScript `flaskcode.js` qui ne construit pas correctement les URLs.

**Solution Temporaire:**

Modifier le template pour forcer les URLs correctes:

```javascript
// Dans index.html, remplacer:
flaskcode.config.set('resourceUrlTemplate', "{{ url_for('flaskcode.resource_data_app', app_name=app_name, file_path='__pathname__') if app_name else url_for('flaskcode.resource_data', file_path='__pathname__') }}");

// Par (en forçant app_name):
flaskcode.config.set('resourceUrlTemplate', "/{{ app_name }}/resource-data/__pathname__.txt");
```

### Si Rien ne Fonctionne

1. **Vérifier les fichiers JavaScript:**
```bash
dir flaskcode\static\js\flaskcode.js  # Windows
ls flaskcode/static/js/flaskcode.js   # Linux/Mac
```

2. **Vérifier la version de Flask:**
```bash
pip show flask
```

3. **Réinstaller les dépendances:**
```bash
pip uninstall flask -y
pip install -r requirements.txt
```

4. **Vider le cache du navigateur:**
- `Ctrl+Shift+Delete`
- Cocher "Images et fichiers en cache"
- Cliquer "Effacer les données"

---

## 📞 Obtenir de l'Aide

Si le problème persiste:

1. **Collecter les informations:**
   - Message d'erreur complet
   - Logs de la console (F12)
   - Logs du serveur (terminal)
   - Résultat de `python test_urls.py`

2. **Consulter la documentation:**
   - [DEPANNAGE_RAPIDE.md](DEPANNAGE_RAPIDE.md)
   - [CORRECTION_ERREUR_404.md](CORRECTION_ERREUR_404.md)

3. **Ouvrir une issue:**
   - Inclure toutes les informations collectées
   - Décrire les étapes pour reproduire
   - Indiquer votre système d'exploitation

---

## 🔄 Prochaines Étapes

Une fois le problème résolu:

1. Retirer les messages de debug du template
2. Tester avec plusieurs applications
3. Vérifier que la sauvegarde fonctionne
4. Vérifier que le proxy fonctionne

---

<div align="center">
  <strong>Bon Débogage! 🔍</strong>
  <br><br>
  <em>N'hésitez pas à demander de l'aide si nécessaire</em>
</div>

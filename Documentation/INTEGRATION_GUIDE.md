# Guide d'Intégration - FlaskCode Manager

Ce guide explique comment intégrer les nouvelles fonctionnalités des Phases 1 et 2 dans votre installation FlaskCode.

## 📋 Prérequis

- FlaskCode installé et fonctionnel
- Python 3.9+
- Accès en écriture aux fichiers du projet

## 🔧 Étape 1 : Vérifier les Fichiers

### Fichiers à Vérifier
```bash
# Backend
flaskcode/views.py
flaskcode/monitoring.py
flaskcode/auth.py

# Frontend - JavaScript
flaskcode/static/js/editor-advanced.js
flaskcode/static/js/file-viewers.js

# Frontend - CSS
flaskcode/static/css/editor-advanced.css

# Templates
flaskcode/templates/flaskcode/_header.html
flaskcode/templates/flaskcode/_base.html
flaskcode/templates/flaskcode/dashboard.html
flaskcode/templates/flaskcode/control_panel.html
flaskcode/templates/flaskcode/accessible_apps.html
flaskcode/templates/flaskcode/_editor_panels.html
```

## 🚀 Étape 2 : Intégration dans index.html

### 2.1 Ajouter les CSS dans `<head>`

```html
<link rel="stylesheet" href="{{ url_for('flaskcode.static', filename='css/editor-advanced.css') }}" />
```

### 2.2 Ajouter les Scripts avant `</body>`

```html
<!-- Après les scripts existants -->
<script src="{{ url_for('flaskcode.static', filename='js/editor-advanced.js') }}"></script>
<script src="{{ url_for('flaskcode.static', filename='js/file-viewers.js') }}"></script>
```

### 2.3 Inclure les Panneaux

```html
<!-- Avant la fermeture du body -->
{% include 'flaskcode/_editor_panels.html' %}
```

### 2.4 Ajouter les Boutons dans la Barre d'Outils

```html
<!-- Dans la section header-action-group -->
<a href="javascript:void(0);" id="toggle-terminal" title="Terminal">
    <span class="badge badge-primary">
        <i class="fa fa-terminal" aria-hidden="true"></i> Terminal
    </span>
</a>
&nbsp;|&nbsp;
<a href="javascript:void(0);" id="toggle-errors" title="Erreurs">
    <span class="badge badge-danger">
        <i class="fa fa-exclamation-triangle" aria-hidden="true"></i> Erreurs
    </span>
</a>
```

### 2.5 Ajouter les Boutons de Contrôle des Dossiers

```html
<!-- Dans la section list-header -->
<div class="folder-controls">
    <button class="btn btn-xs btn-default" id="collapse-all-folders" title="Réduire tout">
        <i class="fa fa-compress"></i>
    </button>
    <button class="btn btn-xs btn-default" id="expand-all-folders" title="Développer tout">
        <i class="fa fa-expand"></i>
    </button>
</div>
```

## 🔌 Étape 3 : Configuration JavaScript

### 3.1 Initialiser les Viewers

Ajouter dans le code d'initialisation de flaskcode.js:

```javascript
// Après la création de l'éditeur
flaskcode.loadEditor = function(resource, forceReload, isNewResource) {
    // Code existant...
    
    // Vérifier si c'est un fichier spécial
    var fileType = flaskcodeViewers.getFileType(resource.filePath);
    if (fileType !== 'code') {
        // Charger le contenu
        $.get(resource.url).done(function(content) {
            if (flaskcodeViewers.openFile(resource.url, resource.filePath, content)) {
                // Fichier ouvert avec viewer spécialisé
                flaskcode.setEditorState(flaskcode.editorStates.LOADED);
                return;
            }
        });
    }
    
    // Sinon, utiliser Monaco Editor (code existant)
    // ...
};
```

### 3.2 Gérer le Terminal

```javascript
// Événements du terminal
$('#toggle-terminal').on('click', function() {
    flaskcodeAdvanced.terminal.toggle();
});

$('#terminal-close').on('click', function() {
    flaskcodeAdvanced.terminal.close();
});
```

### 3.3 Gérer les Erreurs

```javascript
// Événements des erreurs
$('#toggle-errors').on('click', function() {
    $('#errors-panel').slideToggle(300);
    flaskcodeAdvanced.errors.refresh();
});
```

## 🗄️ Étape 4 : Vérifier la Base de Données

### 4.1 Tables Requises

Les tables suivantes doivent exister:

```sql
-- Monitoring
http_requests
active_connections

-- Auth
users
sessions
permissions

-- Scripts
scripts
script_executions
script_schedules

-- Logs
app_logs
```

### 4.2 Initialisation Automatique

Les tables sont créées automatiquement au démarrage via:
- `init_monitoring_db()`
- `init_auth_db()`
- `init_scripts_db()`
- `init_db()` (logs)

## 🧪 Étape 5 : Tests

### 5.1 Test du Terminal

```bash
# Dans le terminal de l'éditeur
pwd
ls -la
echo "Hello FlaskCode"
python --version
```

### 5.2 Test des Viewers

Créer des fichiers de test:
```bash
# Image
touch test.png

# CSV
echo "nom,age,ville\nJohn,30,Paris\nJane,25,Lyon" > test.csv

# Markdown
echo "# Test\n\nCeci est un **test**." > test.md
```

### 5.3 Test du Dashboard

1. Ouvrir http://localhost:5001/dashboard
2. Vérifier les graphiques
3. Vérifier les métriques en temps réel
4. Tester les boutons d'actualisation

### 5.4 Test des Permissions

1. Créer un utilisateur
2. Définir des permissions
3. Se connecter avec ce compte
4. Vérifier l'accès aux applications

## 🔍 Étape 6 : Débogage

### 6.1 Console JavaScript

Ouvrir la console du navigateur (F12) et vérifier:

```javascript
// Vérifier que les objets sont définis
console.log(flaskcodeAdvanced);
console.log(flaskcodeViewers);

// Tester le terminal
flaskcodeAdvanced.terminal.open();

// Tester les viewers
flaskcodeViewers.getFileType('test.png'); // 'image'
```

### 6.2 Logs Python

Vérifier les logs dans la console:

```python
# Les routes doivent être enregistrées
# Vérifier dans la sortie du serveur:
# * Running on http://127.0.0.1:5001/
```

### 6.3 Erreurs Courantes

#### Terminal ne s'ouvre pas
- Vérifier que `editor-advanced.js` est chargé
- Vérifier la console pour les erreurs JavaScript
- Vérifier que l'élément `#terminal-panel` existe

#### Viewers ne fonctionnent pas
- Vérifier que `file-viewers.js` est chargé
- Vérifier la détection du type de fichier
- Vérifier les URLs des ressources

#### Dashboard vide
- Vérifier que Chart.js est chargé
- Vérifier les routes API (`/monitoring/system/current`)
- Vérifier la base de données de monitoring

## 📊 Étape 7 : Vérification Finale

### Checklist Complète

- [ ] Navbar affiche 5 sections
- [ ] Indicateur CPU dans la navbar
- [ ] Dashboard affiche les graphiques
- [ ] Terminal s'ouvre et exécute des commandes
- [ ] Vue des erreurs fonctionne
- [ ] Dossiers se réduisent/développent
- [ ] Images s'affichent dans le viewer
- [ ] CSV s'affiche en tableau
- [ ] Markdown a la prévisualisation
- [ ] Filtre de recherche fonctionne
- [ ] Colonnes CPU/RAM affichées
- [ ] Page applications accessibles fonctionne

## 🚨 Dépannage

### Problème : Routes 404

**Solution** : Vérifier que les routes sont bien enregistrées dans `views.py`

```python
# Vérifier la présence de:
@blueprint.route('/<app_name>/terminal/execute', methods=['POST'])
@blueprint.route('/<app_name>/errors', methods=['GET'])
@blueprint.route('/monitoring/requests', methods=['GET'])
```

### Problème : Styles non appliqués

**Solution** : Vider le cache du navigateur (Ctrl+F5)

### Problème : JavaScript non chargé

**Solution** : Vérifier les chemins dans les templates

```html
<!-- Doit être -->
{{ url_for('flaskcode.static', filename='js/editor-advanced.js') }}

<!-- Pas -->
/static/js/editor-advanced.js
```

### Problème : Base de données

**Solution** : Supprimer et recréer les bases

```bash
rm flaskcode_*.db
python start.py
```

## 📞 Support

Si vous rencontrez des problèmes:

1. Vérifier les logs dans la console
2. Vérifier la console JavaScript (F12)
3. Consulter IMPLEMENTATION_SUMMARY.md
4. Vérifier les fichiers de documentation

## ✅ Validation

Une fois l'intégration terminée, vous devriez avoir:

- ✅ Une navbar moderne avec 5 sections
- ✅ Un dashboard avec graphiques en temps réel
- ✅ Un terminal intégré fonctionnel
- ✅ Des viewers pour images, CSV et Markdown
- ✅ Une arborescence avec réduction de dossiers
- ✅ Un système de permissions opérationnel

---

**Félicitations! FlaskCode Manager est maintenant complètement intégré.** 🎉

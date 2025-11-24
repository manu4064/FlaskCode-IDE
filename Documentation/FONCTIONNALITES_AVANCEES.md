# 🚀 Fonctionnalités Avancées - FlaskCode IDE

## ✨ Nouvelles Fonctionnalités Ajoutées

J'ai ajouté des fonctionnalités avancées de gestion d'applications:

### 📦 Dans le Manager (Control Panel)

1. **🗑️ Suppression d'applications** - Supprimez complètement une application
2. **📥 Export d'applications** - Exportez une application en fichier ZIP
3. **📤 Import d'applications** - Importez une application depuis un fichier ZIP

### 📁 Dans l'Éditeur

4. **🔄 Déplacement de fichiers/dossiers** - API backend prête (interface à venir)

---

## 🗑️ 1. Suppression d'Applications

### Comment Utiliser

1. Dans le tableau de bord, trouver l'application à supprimer
2. Cliquer sur le bouton **"Delete"** (rouge)
3. Confirmer la suppression dans la boîte de dialogue
4. ✅ L'application est supprimée et disparaît de la liste

### Fonctionnalités

- ✅ Arrêt automatique de l'application si elle tourne
- ✅ Suppression complète du dossier
- ✅ Confirmation avant suppression
- ✅ Mise à jour automatique de la liste
- ✅ Messages d'erreur clairs

### Sécurité

- ⚠️ **Action irréversible** - Confirmation obligatoire
- ✅ Arrêt propre du processus avant suppression
- ✅ Gestion des erreurs de permissions

---

## 📥 2. Export d'Applications

### Comment Utiliser

1. Dans le tableau de bord, trouver l'application à exporter
2. Cliquer sur le bouton **"Export"** (bleu)
3. ✅ Le fichier ZIP est téléchargé automatiquement

### Fonctionnalités

- ✅ Export complet de l'application en ZIP
- ✅ Nom du fichier: `{nom_app}.zip`
- ✅ Tous les fichiers et dossiers inclus
- ✅ Structure préservée
- ✅ Téléchargement direct

### Cas d'Usage

- **Backup** - Sauvegarder une application
- **Partage** - Partager une application avec d'autres
- **Migration** - Déplacer une application vers un autre serveur
- **Versioning** - Créer des snapshots de l'application

---

## 📤 3. Import d'Applications

### Comment Utiliser

1. Dans le panneau "Créer une Nouvelle Application"
2. Section **"Importer une Application (ZIP)"**
3. Cliquer sur **"Choisir un fichier"**
4. Sélectionner un fichier ZIP
5. Cliquer sur **"Importer l'Application"**
6. ✅ L'application est importée et apparaît dans la liste

### Fonctionnalités

- ✅ Import depuis un fichier ZIP
- ✅ Extraction automatique
- ✅ Validation du fichier
- ✅ Détection automatique du nom
- ✅ Vérification des doublons
- ✅ Rechargement automatique de la page

### Format du ZIP

Le ZIP doit contenir les fichiers de l'application à la racine:

```
mon_app.zip
├── app.py
├── templates/
│   └── index.html
└── static/
    └── style.css
```

**Nom de l'application:** Extrait du nom du fichier ZIP (ex: `mon_app.zip` → `mon_app`)

---

## 🔄 4. Déplacement de Fichiers/Dossiers

### API Backend (Prête)

**Route:** `POST /{app_name}/move-resource`

**Paramètres:**
- `source_path`: Chemin source
- `target_path`: Chemin de destination

**Exemple:**
```javascript
$.post('/demo_app/move-resource', {
    source_path: 'old_folder/file.py',
    target_path: 'new_folder'
});
```

### Interface (À Implémenter)

Pour implémenter le drag & drop dans l'interface:

1. **Rendre les éléments draggables**
```javascript
$('.file-item, .dir-item').attr('draggable', 'true');
```

2. **Gérer les événements drag**
```javascript
.on('dragstart', function(e) {
    e.originalEvent.dataTransfer.setData('text', $(this).data('pathName'));
})
.on('dragover', function(e) {
    e.preventDefault();
})
.on('drop', function(e) {
    e.preventDefault();
    var sourcePath = e.originalEvent.dataTransfer.getData('text');
    var targetPath = $(this).data('pathName');
    // Appeler l'API move-resource
});
```

---

## 🎨 Interface du Manager

### Tableau de Bord Amélioré

```
┌─────────────────────────────────────────────────────────────┐
│  Nom      │ Statut    │ Port │ URL    │ Actions             │
├───────────┼───────────┼──────┼────────┼─────────────────────┤
│  myapp    │ ● En cours│ 6000 │ Ouvrir │ [Éditer] [Start]    │
│           │           │      │        │ [Stop]              │
│           │           │      │        │ [Export] [Delete]   │
└─────────────────────────────────────────────────────────────┘
```

### Boutons d'Action

**Groupe 1 (Gestion):**
- 🔵 **Éditer** - Ouvrir l'éditeur de code
- 🟢 **Start** - Démarrer l'application
- 🟡 **Stop** - Arrêter l'application

**Groupe 2 (Fichiers):**
- 🔵 **Export** - Télécharger en ZIP
- 🔴 **Delete** - Supprimer l'application

### Panneau de Création/Import

```
┌─────────────────────────────────────────┐
│  Créer une Nouvelle Application         │
├─────────────────────────────────────────┤
│  Nom: [_____________]                   │
│  [Créer l'Application]                  │
│                                         │
│  ─────────────────────────────────────  │
│                                         │
│  Importer une Application (ZIP)         │
│  [Choisir un fichier]                   │
│  [Importer l'Application]               │
└─────────────────────────────────────────┘
```

---

## 🔧 Détails Techniques

### Nouvelles Routes Backend

#### 1. Suppression d'Application
```python
POST /apps/{app_name}/delete
```

**Fonctionnement:**
1. Arrête l'application si elle tourne
2. Supprime le dossier complet avec `shutil.rmtree()`
3. Retourne un message de succès

#### 2. Export d'Application
```python
GET /apps/{app_name}/export
```

**Fonctionnement:**
1. Crée un ZIP en mémoire avec `zipfile`
2. Parcourt tous les fichiers avec `os.walk()`
3. Retourne le ZIP avec `send_file()`

#### 3. Import d'Application
```python
POST /apps/import
```

**Fonctionnement:**
1. Reçoit le fichier ZIP
2. Extrait le nom de l'application
3. Crée le dossier de destination
4. Extrait le ZIP avec `zipfile.extractall()`
5. Nettoie en cas d'erreur

#### 4. Déplacement de Ressource
```python
POST /{app_name}/move-resource
```

**Fonctionnement:**
1. Vérifie que la source existe
2. Construit le chemin de destination
3. Crée les dossiers parents si nécessaire
4. Déplace avec `shutil.move()`

---

## 🚀 Pour Tester

### Étape 1: Redémarrer le Serveur

```bash
# Arrêter le serveur (Ctrl+C)
python start.py
```

### Étape 2: Tester l'Export

1. Ouvrir http://localhost:5001/
2. Cliquer sur **"Export"** pour une application
3. ✅ Le fichier ZIP est téléchargé

### Étape 3: Tester l'Import

1. Cliquer sur **"Choisir un fichier"** dans la section Import
2. Sélectionner le ZIP téléchargé
3. Cliquer sur **"Importer l'Application"**
4. ✅ L'application est importée (avec un nouveau nom si nécessaire)

### Étape 4: Tester la Suppression

1. Créer une application de test
2. Cliquer sur **"Delete"**
3. Confirmer la suppression
4. ✅ L'application disparaît

---

## 📊 Workflow Complet

### Scénario 1: Backup et Restauration

```
1. Export de "mon_app" → mon_app.zip téléchargé
2. Suppression de "mon_app"
3. Import de mon_app.zip → "mon_app" restaurée
```

### Scénario 2: Duplication

```
1. Export de "mon_app" → mon_app.zip
2. Renommer le ZIP en "mon_app_copy.zip"
3. Import de mon_app_copy.zip → "mon_app_copy" créée
```

### Scénario 3: Partage

```
1. Développeur A: Export de "api_rest" → api_rest.zip
2. Envoi du ZIP à Développeur B
3. Développeur B: Import de api_rest.zip → "api_rest" disponible
```

---

## ✅ Fonctionnalités Implémentées

### Manager (Control Panel)

- ✅ Suppression d'applications
- ✅ Export d'applications en ZIP
- ✅ Import d'applications depuis ZIP
- ✅ Confirmation avant suppression
- ✅ Messages de succès/erreur
- ✅ Mise à jour automatique de l'interface

### Backend

- ✅ Route de suppression
- ✅ Route d'export
- ✅ Route d'import
- ✅ Route de déplacement (API prête)
- ✅ Gestion des erreurs
- ✅ Validation des fichiers

### Interface

- ✅ Boutons Export/Delete dans le tableau
- ✅ Formulaire d'import
- ✅ Design cohérent avec le thème
- ✅ Feedback visuel
- ✅ Animations

---

## 🎯 Fonctionnalités À Venir

### Drag & Drop dans l'Éditeur

Pour implémenter complètement le drag & drop:

1. **Rendre les éléments draggables**
   - Ajouter `draggable="true"` aux éléments de l'arborescence
   - Gérer les événements `dragstart`, `dragover`, `drop`

2. **Indicateurs visuels**
   - Highlight de la zone de drop
   - Curseur de déplacement
   - Animation de déplacement

3. **Validation**
   - Empêcher de déplacer un dossier dans lui-même
   - Vérifier les permissions
   - Gérer les conflits de noms

4. **Mise à jour de l'arborescence**
   - Déplacer l'élément visuellement
   - Mettre à jour les chemins
   - Rafraîchir si nécessaire

---

## 🔒 Sécurité

### Validation

- ✅ Noms de fichiers sécurisés avec `os.path.basename()`
- ✅ Vérification des chemins
- ✅ Validation des extensions (.zip pour import)
- ✅ Détection des doublons

### Gestion des Erreurs

- ✅ Try/catch sur toutes les opérations
- ✅ Nettoyage en cas d'erreur (import)
- ✅ Messages d'erreur clairs
- ✅ Pas de crash du serveur

### Permissions

- ✅ Vérification de l'existence des fichiers
- ✅ Gestion des erreurs de permissions
- ✅ Arrêt propre des processus

---

## 📝 Notes

### Limitations

- Les très gros fichiers ZIP peuvent prendre du temps
- La suppression est irréversible
- Le nom de l'app importée est extrait du nom du ZIP

### Améliorations Futures

- [ ] Drag & drop complet dans l'éditeur
- [ ] Barre de progression pour les uploads
- [ ] Prévisualisation du contenu du ZIP avant import
- [ ] Gestion des versions (snapshots)
- [ ] Export sélectif (choisir les fichiers)
- [ ] Import avec renommage
- [ ] Historique des exports/imports

---

<div align="center">
  <h1>🎊 Fonctionnalités Avancées Ajoutées! 🎊</h1>
  <br>
  <h2>Export, Import et Suppression d'Applications</h2>
  <br>
  <p><strong>Redémarrez le serveur et testez!</strong></p>
  <br>
  <p>✨ <code>python start.py</code> ✨</p>
  <br>
  <p><em>Gérez vos applications comme un pro!</em></p>
  <br>
  <p>🚀 Backup, Partage, Migration facilités! 🚀</p>
</div>

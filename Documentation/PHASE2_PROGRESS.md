# Phase 2 - Éditeur Avancé 🚧 EN COURS

## Fonctionnalités Implémentées

### 1. Terminal Intégré ✅
- **Panneau terminal** en bas de l'écran
  - Affichage/masquage avec animation
  - Historique des commandes (flèches haut/bas)
  - Exécution de commandes dans le dossier de l'application
  - Affichage stdout/stderr avec coloration
  - Bouton Clear pour effacer l'historique
  - Timeout de 30 secondes par commande

#### Routes Backend
- `POST /<app_name>/terminal/execute` : Exécuter une commande

#### Fichiers Créés
- `flaskcode/static/js/editor-advanced.js` : Logique JavaScript
- `flaskcode/templates/flaskcode/_editor_panels.html` : Templates des panneaux
- `flaskcode/static/css/editor-advanced.css` : Styles avancés

### 2. Vue des Erreurs ✅
- **Panneau d'erreurs** dédié
  - Liste des erreurs récentes de l'application
  - Affichage du type, message, timestamp et détails
  - Bouton d'actualisation
  - Design avec code couleur (rouge pour erreurs)

#### Routes Backend
- `GET /<app_name>/errors` : Récupérer les erreurs

### 3. Réduction de Dossiers ✅
- **Boutons de réduction/expansion** sur chaque dossier
  - Icônes +/- pour indiquer l'état
  - Animation de slide pour l'ouverture/fermeture
  - Boutons globaux "Réduire tout" / "Développer tout"
  - État persistant pendant la session

#### Fonctionnalités JavaScript
- `folderCollapse.toggle()` : Basculer un dossier
- `folderCollapse.collapseAll()` : Réduire tous les dossiers
- `folderCollapse.expandAll()` : Développer tous les dossiers

## Fonctionnalités À Implémenter

### 4. Ouverture Conditionnelle selon Format 🔄

#### Images (PNG, JPG, GIF, SVG)
- [ ] Détection automatique du format
- [ ] Viewer d'images intégré
- [ ] Zoom et pan
- [ ] Informations sur l'image (dimensions, taille)

#### CSV / XLSX / XLS
- [ ] Détection des fichiers tableur
- [ ] Affichage en tableau HTML
- [ ] Tri des colonnes
- [ ] Filtrage des données
- [ ] Export en différents formats

#### DOCX / DOC
- [ ] Détection des documents Word
- [ ] Conversion en HTML pour affichage
- [ ] Éditeur WYSIWYG basique
- [ ] Préservation du formatage

#### Markdown (MD)
- [ ] Détection des fichiers Markdown
- [ ] Éditeur avec prévisualisation en temps réel
- [ ] Barre d'outils de formatage
- [ ] Support des tableaux, code, images
- [ ] Export en HTML/PDF

### 5. Autocomplétion Python 🔄
- [ ] Analyse des imports dans les fichiers .py
- [ ] Suggestions basées sur les modules importés
- [ ] Complétion des fonctions et classes
- [ ] Documentation inline (docstrings)
- [ ] Intégration avec Monaco Editor

### 6. Configuration du Script de Lancement 🔄
- [ ] Champ pour définir le script de démarrage
- [ ] Sélection du fichier principal (app.py, main.py, etc.)
- [ ] Arguments de lancement personnalisés
- [ ] Variables d'environnement spécifiques

## Architecture Technique

### Fichiers JavaScript
```
flaskcode/static/js/
├── flaskcode.js              # Éditeur principal (existant)
├── editor-advanced.js        # Nouvelles fonctionnalités ✅
├── git-manager.js            # Gestion Git (existant)
├── database-manager.js       # Gestion BDD (existant)
└── script-manager.js         # Gestion scripts (existant)
```

### Fichiers CSS
```
flaskcode/static/css/
├── styles.css                # Styles de base (existant)
├── modern-theme.css          # Thème moderne (existant)
└── editor-advanced.css       # Styles avancés ✅
```

### Templates
```
flaskcode/templates/flaskcode/
├── index.html                # Template principal éditeur
├── _editor_panels.html       # Panneaux terminal/erreurs ✅
└── _base.html                # Template de base
```

## Routes API Ajoutées

```
POST /<app_name>/terminal/execute    - Exécuter commande terminal ✅
GET  /<app_name>/errors               - Récupérer erreurs ✅
```

## Prochaines Étapes

### Priorité 1 - Viewers de Fichiers
1. Implémenter le viewer d'images
2. Implémenter le viewer CSV/Excel
3. Implémenter l'éditeur Markdown avec prévisualisation

### Priorité 2 - Autocomplétion
1. Analyser les imports Python
2. Intégrer avec Monaco Editor
3. Ajouter les suggestions contextuelles

### Priorité 3 - Configuration
1. Ajouter le champ script de lancement
2. Gérer les arguments personnalisés
3. Tester le démarrage avec différents scripts

## Notes Techniques

### Terminal
- Utilise `subprocess.run()` avec `shell=True`
- Timeout de 30 secondes pour éviter les blocages
- Exécution dans le dossier de l'application (`cwd=app_path`)
- Capture stdout et stderr séparément

### Sécurité
⚠️ **Important** : Le terminal exécute des commandes shell directement
- À utiliser uniquement en environnement de développement
- Ajouter une authentification forte en production
- Limiter les commandes autorisées si nécessaire

### Performance
- Les panneaux sont chargés à la demande
- Animations CSS pour fluidité
- Pas de polling constant (actualisation manuelle)

## Tests À Effectuer

- [ ] Terminal : commandes simples (ls, pwd, echo)
- [ ] Terminal : commandes avec erreurs
- [ ] Terminal : historique des commandes
- [ ] Erreurs : affichage correct
- [ ] Erreurs : actualisation
- [ ] Dossiers : réduction/expansion
- [ ] Dossiers : état persistant
- [ ] Responsive : mobile et tablette

---

**Phase 2 - Progression : 30%** 🚧

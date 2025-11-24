# Interface Utilisateur - FlaskCode IDE

## Vue d'ensemble

L'interface utilisateur de FlaskCode est organisée en **4 onglets principaux** dans l'éditeur, plus un **panneau de contrôle** pour la gestion globale des applications.

## 1. Panneau de Contrôle (`/`)

### Fonctionnalités
- **Liste des applications** avec statut en temps réel
- **Créer une application** via formulaire
- **Importer une application** depuis ZIP
- **Actions par application**:
  - ✏️ Éditer (ouvre l'éditeur Monaco)
  - ▶️ Start (démarre l'application)
  - ⏹️ Stop (arrête l'application)
  - 📋 Logs (affiche les logs dans une modal)
  - 📥 Export (télécharge en ZIP)
  - 🗑️ Delete (supprime l'application)

### Boutons et Formulaires

#### Créer une Application
```
Formulaire:
- Nom de l'application (input text)
- Bouton "Créer l'Application"
```

#### Importer une Application
```
Formulaire:
- Fichier ZIP (input file)
- Bouton "Importer l'Application"
```

#### Modal Logs
```
Affichage:
- Tableau des logs avec timestamp, type, message
- Bouton "Actualiser"
- Bouton "Effacer les logs"
- Filtrage par couleur (erreur=rouge, succès=vert, etc.)
```

---

## 2. Onglet Éditeur (`/<app_name>/`)

### Fonctionnalités
- **Monaco Editor** avec coloration syntaxique Python
- **Arbre de fichiers** avec navigation
- **Menu contextuel** (clic droit):
  - Créer fichier
  - Créer dossier
  - Upload fichiers
  - Supprimer
  - Ouvrir

### Boutons et Actions

#### Barre d'outils
```
- 💾 Save (Ctrl+S)
- 🔄 Reload
- 🔁 Force Reload
- 📋 Toggle Minimap
```

#### Arbre de fichiers
```
Icônes en haut:
- 📄 Créer fichier à la racine
- 📁 Créer dossier à la racine
- 📤 Upload fichiers
```

#### Modales

**Modal Créer Fichier**
```
Formulaire:
- Chemin de base (affiché)
- Nom du fichier (input text)
- Bouton "Create"
```

**Modal Créer Dossier**
```
Formulaire:
- Chemin de base (affiché)
- Nom du dossier (input text)
- Bouton "Create"
```

**Modal Upload Fichiers**
```
Formulaire:
- Sélection multiple de fichiers (input file multiple)
- Chemin de destination (affiché)
- Bouton "Upload"
```

---

## 3. Onglet Git (`/<app_name>/` → Git)

### Fonctionnalités
- **Initialisation** de dépôt Git
- **Statut** des fichiers modifiés
- **Commits** avec message
- **Historique** des commits
- **Branches** (liste, création, changement)
- **Diff** des modifications

### Boutons et Actions

#### Barre d'outils Git
```
- ℹ️ Statut (affiche les fichiers modifiés)
- ✅ Commit (ouvre modal de commit)
- 📜 Historique (affiche les commits)
- 🔀 Branches (gestion des branches)
- 🔄 Diff (affiche les différences)
```

#### Bouton Initialiser
```
Visible si Git n'est pas initialisé:
- "Initialiser Git" (crée le dépôt)
```

#### Modales

**Modal Commit**
```
Formulaire:
- Message du commit (textarea)
- Auteur (input text, pré-rempli)
- Bouton "Créer le Commit"
```

**Modal Nouvelle Branche**
```
Formulaire:
- Nom de la branche (input text)
- Bouton "Créer la Branche"
```

### Affichages

**Statut**
```
Tableau:
- Colonne Statut (badge coloré: M=Modifié, A=Ajouté, D=Supprimé)
- Colonne Fichier (nom du fichier)
```

**Historique**
```
Liste de cartes:
- Message du commit
- Auteur et email
- Date/heure
- Hash du commit (8 premiers caractères)
```

**Branches**
```
Liste:
- Nom de la branche
- Badge "Actuelle" si c'est la branche active
- Bouton "Activer" pour changer de branche
- Bouton "Nouvelle Branche" en haut
```

**Diff**
```
Bloc de code:
- Affichage du diff Git en format texte
- Lignes ajoutées en vert (+)
- Lignes supprimées en rouge (-)
```

---

## 4. Onglet Base de Données (`/<app_name>/` → Base de données)

### Fonctionnalités
- **Liste des tables** SQLite
- **Visualisation des données** par table
- **Exécution de requêtes SQL** personnalisées
- **Statistiques** de la base

### Interface

#### Panneau gauche (Tables)
```
Liste cliquable:
- 📊 Nom de la table
- Clic pour afficher les données
```

#### Panneau droit (Données)
```
Affichage:
- Titre avec nom de la table
- Nombre de lignes
- Tableau avec toutes les colonnes
- Scroll horizontal/vertical
```

### Boutons et Actions

#### Barre d'outils Base de données
```
- 🔄 Actualiser (recharge les tables)
- 💻 Requête SQL (ouvre modal)
- 📊 Statistiques (affiche les stats)
```

#### Modales

**Modal Requête SQL**
```
Formulaire:
- Requête SQL (textarea)
- Exemples suggérés
- Bouton "Exécuter"

Affichage des résultats:
- Tableau si SELECT
- Message "X ligne(s) affectée(s)" si INSERT/UPDATE/DELETE
- Messages d'erreur si échec
```

### Affichages

**Données de Table**
```
Tableau:
- En-têtes = noms des colonnes
- Lignes = données
- NULL affiché en italique gris
- Texte long tronqué à 100 caractères
```

**Statistiques**
```
Deux panneaux:

Panneau 1 - Informations Générales:
- Taille du fichier (MB)
- Nombre de tables

Panneau 2 - Tables:
- Tableau: Nom de table | Nombre de lignes
```

---

## 5. Onglet Configuration (`/<app_name>/` → Configuration)

### Fonctionnalités
- **Configuration de l'application**
- **Variables d'environnement**
- **Requirements Python**
- **Paramètres de démarrage**

### Formulaire

```
Colonne gauche:
- Port (input number)
- Environnement (select: development/production/testing)
- Version Python (input text)

Colonne droite:
- Démarrage automatique (checkbox)
- Requirements (textarea, un par ligne)

Pleine largeur:
- Variables d'environnement (textarea JSON)

Boutons:
- 💾 Sauvegarder la Configuration
- 🔄 Recharger
```

### Champs du Formulaire

**Port**
```
Type: number
Placeholder: 6000
Description: Port sur lequel l'application démarre
```

**Environnement**
```
Type: select
Options:
- development (par défaut)
- production
- testing
```

**Version Python**
```
Type: text
Placeholder: 3.9
Description: Version Python à utiliser
```

**Démarrage automatique**
```
Type: checkbox
Description: Démarre l'app automatiquement au lancement de FlaskCode
```

**Requirements**
```
Type: textarea
Placeholder:
flask
requests
sqlalchemy

Description: Dépendances Python, une par ligne
```

**Variables d'environnement**
```
Type: textarea
Format: JSON
Placeholder:
{
  "DEBUG": "1",
  "SECRET_KEY": "..."
}

Description: Variables d'environnement pour l'application
```

---

## Design et Couleurs

### Palette de Couleurs
```css
--color-cream: #f8faf9       /* Fond principal */
--color-teal: #7ec4c1         /* Accent principal */
--color-emerald: #5aa897      /* Accent secondaire */
--text-primary: #2c3e3c       /* Texte principal */
--text-secondary: #4a5f5c     /* Texte secondaire */
```

### Composants

**Onglets**
- Fond blanc avec bordure teal en bas
- Onglet actif: fond teal clair avec bordure emerald
- Hover: fond crème foncé

**Boutons**
- Primary: Gradient bleu-vert
- Success: Gradient vert
- Warning: Gradient orange
- Danger: Gradient rouge
- Hover: Élévation avec shadow

**Tableaux**
- En-têtes: Fond gris clair
- Lignes alternées: Blanc / Crème
- Hover: Fond crème foncé

**Modales**
- Fond blanc avec bordure grise
- En-tête: Gradient crème
- Ombres douces

**Formulaires**
- Champs: Fond blanc, bordure grise
- Focus: Bordure teal avec shadow
- Labels: Texte foncé, gras

---

## Navigation

### Flux Utilisateur

```
1. Panneau de Contrôle (/)
   ↓
2. Créer/Importer une application
   ↓
3. Cliquer sur "Éditer"
   ↓
4. Éditeur Monaco (/<app_name>/)
   ├─ Onglet Éditeur (éditer le code)
   ├─ Onglet Git (versionner)
   ├─ Onglet Base de données (gérer les données)
   └─ Onglet Configuration (configurer)
   ↓
5. Retour au Panneau de Contrôle
   ↓
6. Démarrer l'application
   ↓
7. Ouvrir l'application (lien externe)
```

### Raccourcis Clavier

**Éditeur**
- `Ctrl+S` : Sauvegarder
- `Ctrl+R` : Recharger
- `Ctrl+Shift+R` : Force Reload

**Monaco Editor**
- `Ctrl+F` : Rechercher
- `Ctrl+H` : Remplacer
- `Ctrl+/` : Commenter/Décommenter
- `Alt+Shift+F` : Formater le code

---

## Responsive Design

### Desktop (> 768px)
- Arbre de fichiers: 2 colonnes (16.67%)
- Éditeur: 10 colonnes (83.33%)
- Tous les boutons visibles

### Tablet (768px)
- Arbre de fichiers: 3 colonnes (25%)
- Éditeur: 9 colonnes (75%)
- Certains boutons masqués

### Mobile (< 768px)
- Arbre de fichiers: 3 colonnes (25%)
- Éditeur: 9 colonnes (75%)
- Boutons en mode compact

---

## Feedback Utilisateur

### Messages de Succès
```
Couleur: Vert (#10b981)
Icône: ✓ (fa-check)
Durée: 3 secondes
Position: En haut du composant
```

### Messages d'Erreur
```
Couleur: Rouge (#dc2626)
Icône: ✗ (fa-exclamation-triangle)
Durée: 7 secondes
Position: En haut du composant
```

### États de Chargement
```
Icône: Spinner animé (fa-spinner fa-spin)
Texte: "Chargement..." / "Exécution..." / "Sauvegarde..."
Position: Centre du composant
```

### Confirmations
```
Type: Alert JavaScript natif
Utilisé pour:
- Suppression d'application
- Changement de branche Git
- Effacement des logs
```

---

## Accessibilité

- ✅ Contraste de couleurs WCAG AA
- ✅ Labels sur tous les formulaires
- ✅ Attributs ARIA sur les modales
- ✅ Navigation au clavier
- ✅ Focus visible
- ✅ Textes alternatifs sur les icônes

---

## Performance

- ✅ Lazy loading des onglets (chargement à la demande)
- ✅ Pagination des résultats (100 lignes max)
- ✅ Debouncing sur les recherches
- ✅ Cache des ressources statiques
- ✅ Minification CSS/JS (en production)

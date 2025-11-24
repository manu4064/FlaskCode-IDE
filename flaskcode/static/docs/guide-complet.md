# 📚 Guide Complet - FlaskCode IDE

Bienvenue dans FlaskCode IDE ! Ce guide vous accompagnera pas à pas dans l'utilisation de toutes les fonctionnalités.

---

## 🎯 Table des Matières

1. [Introduction](#introduction)
2. [Premiers Pas](#premiers-pas)
3. [Gestion des Applications](#gestion-des-applications)
4. [Éditeur de Code](#editeur-de-code)
5. [Gestionnaire de Scripts](#gestionnaire-de-scripts)
6. [Planification des Scripts](#planification-des-scripts)
7. [Environnements Python](#environnements-python)
8. [Analyse de Sécurité](#analyse-de-securite)
9. [Analyse d'Erreurs](#analyse-derreurs)
10. [Gestion de Versions (Git)](#gestion-de-versions-git)
11. [Base de Données](#base-de-donnees)
12. [Monitoring](#monitoring)
13. [Astuces et Raccourcis](#astuces-et-raccourcis)
14. [FAQ](#faq)

---

## 📖 Introduction

### Qu'est-ce que FlaskCode IDE ?

FlaskCode IDE est un **environnement de développement intégré** (IDE) basé sur le web, spécialement conçu pour développer des applications Flask Python. Il vous permet de :

- ✅ Créer et gérer plusieurs applications Flask
- ✅ Éditer du code avec coloration syntaxique
- ✅ Exécuter et tester vos applications
- ✅ Gérer vos scripts Python
- ✅ Analyser la sécurité de votre code
- ✅ Utiliser Git pour le versioning
- ✅ Gérer vos bases de données

### Pourquoi utiliser FlaskCode IDE ?

- **🌐 Accessible partout** : Fonctionne dans votre navigateur
- **🚀 Rapide à démarrer** : Pas d'installation complexe
- **🎨 Interface moderne** : Design intuitif et professionnel
- **🔧 Tout-en-un** : Tous les outils dont vous avez besoin
- **📱 Responsive** : Fonctionne sur ordinateur, tablette et mobile

---

## 🚀 Premiers Pas

### Lancer FlaskCode IDE

#### Sur Windows
```bash
# Double-cliquez sur run.cmd
# OU dans le terminal :
python main.py
```

#### Sur Mac/Linux
```bash
python3 main.py
```

### Accéder à l'Interface

Ouvrez votre navigateur et allez à :
```
http://localhost:5001
```

### Page d'Accueil

La page d'accueil affiche :
- 📊 **Dashboard** : Vue d'ensemble de vos applications
- 📁 **Liste des applications** : Toutes vos applications Flask
- ➕ **Bouton "Nouvelle Application"** : Pour créer une nouvelle app

---

## 📁 Gestion des Applications

### Créer une Nouvelle Application

1. **Cliquez sur "Nouvelle Application"**
2. **Entrez un nom** (ex: "mon_blog")
3. **Cliquez sur "Créer"**

L'application est créée avec un fichier `app.py` de base.

### Structure d'une Application

```
mon_blog/
├── app.py          # Fichier principal
├── templates/      # Templates HTML (créé automatiquement)
├── static/         # Fichiers CSS, JS, images
└── requirements.txt # Dépendances Python
```

### Démarrer une Application

1. **Cliquez sur le bouton ▶️ "Démarrer"**
2. **Attendez** que le statut passe à "En cours"
3. **Cliquez sur "Voir l'app"** pour ouvrir dans un nouvel onglet

### Arrêter une Application

1. **Cliquez sur le bouton ⏹️ "Arrêter"**
2. L'application s'arrête immédiatement

### Supprimer une Application

1. **Cliquez sur le bouton 🗑️ "Supprimer"**
2. **Confirmez** la suppression
3. ⚠️ **Attention** : Cette action est irréversible !

### Exporter une Application

1. **Cliquez sur "Exporter"**
2. Un fichier ZIP est téléchargé
3. Contient tous les fichiers de l'application

### Importer une Application

1. **Cliquez sur "Importer"**
2. **Sélectionnez un fichier ZIP**
3. L'application est extraite et ajoutée

---

## ✏️ Éditeur de Code

### Ouvrir l'Éditeur

1. **Cliquez sur le nom de l'application**
2. L'éditeur s'ouvre avec l'arborescence des fichiers

### Interface de l'Éditeur

```
┌─────────────────────────────────────────┐
│ Arborescence │ Éditeur │ Panneaux      │
│              │         │                │
│ 📁 mon_blog  │ Code    │ 🐛 Erreurs    │
│  ├─ app.py   │ Python  │ 🛡️ Sécurité   │
│  ├─ static/  │ avec    │ 📊 Git        │
│  └─ templates│ colora- │ 💾 Database   │
│              │ tion    │                │
└─────────────────────────────────────────┘
```

### Créer un Nouveau Fichier

1. **Clic droit** sur un dossier
2. **Sélectionnez "Nouveau fichier"**
3. **Entrez le nom** (ex: `utils.py`)
4. **Appuyez sur Entrée**

### Créer un Nouveau Dossier

1. **Clic droit** sur un dossier
2. **Sélectionnez "Nouveau dossier"**
3. **Entrez le nom** (ex: `models`)
4. **Appuyez sur Entrée**

### Sauvegarder un Fichier

- **Ctrl + S** (Windows/Linux)
- **Cmd + S** (Mac)
- Ou cliquez sur l'icône 💾

### Supprimer un Fichier

1. **Clic droit** sur le fichier
2. **Sélectionnez "Supprimer"**
3. **Confirmez**

### Renommer un Fichier

1. **Clic droit** sur le fichier
2. **Sélectionnez "Renommer"**
3. **Entrez le nouveau nom**

### Autocomplétion

L'éditeur propose automatiquement :
- **Mots-clés Python** : `def`, `class`, `import`
- **Fonctions** : `print()`, `len()`, `range()`
- **Modules** : `flask`, `os`, `sys`

Appuyez sur **Tab** ou **Entrée** pour accepter.

---

## 🔧 Gestionnaire de Scripts

### Qu'est-ce qu'un Script ?

Un script est un **fichier Python** que vous pouvez exécuter à la demande ou planifier.

Exemples d'utilisation :
- 🔄 Tâches de maintenance
- 📧 Envoi d'emails
- 📊 Génération de rapports
- 🧹 Nettoyage de données

### Accéder au Gestionnaire

1. **Cliquez sur "Scripts"** dans le menu
2. Ou allez à `/scripts-manager`

### Créer un Script

1. **Cliquez sur "Nouveau Script"**
2. **Entrez un nom** (ex: "backup_database")
3. **Ajoutez une description** (optionnel)
4. **Cliquez sur "Créer"**

Un fichier est créé dans `scripts/` avec un template de base.

### Éditer un Script

1. **Cliquez sur le nom du script**
2. **Modifiez le code** dans l'éditeur
3. **Sauvegardez** (Ctrl + S)

### Exécuter un Script

1. **Cliquez sur le bouton ▶️ "Exécuter"**
2. **Entrez les arguments** si nécessaire
3. **Cliquez sur "Lancer"**

Le script s'exécute et vous voyez :
- ✅ **Statut** : Succès ou Échec
- 📝 **Sortie** : Ce que le script a affiché
- ⏱️ **Durée** : Temps d'exécution

### Voir l'Historique

1. **Cliquez sur "Historique"**
2. Vous voyez toutes les exécutions passées :
   - 📅 Date et heure
   - ✅ Statut
   - ⏱️ Durée
   - 📝 Sortie

### Supprimer un Script

1. **Cliquez sur le bouton 🗑️**
2. **Confirmez** la suppression

---

## ⏰ Planification des Scripts

### Qu'est-ce que la Planification ?

La planification permet d'**exécuter automatiquement** un script :
- 🕐 À une heure précise
- 📅 Tous les jours
- 📆 Toutes les semaines
- 🔄 À intervalles réguliers

### Créer une Planification

1. **Ouvrez un script**
2. **Cliquez sur "Planifier"**
3. **Choisissez le type** :
   - **Quotidien** : Tous les jours à une heure
   - **Hebdomadaire** : Un jour spécifique
   - **Intervalle** : Toutes les X heures/minutes
4. **Configurez** les paramètres
5. **Cliquez sur "Créer"**

### Exemples de Planification

#### Tous les jours à 2h du matin
```
Type: Quotidien
Heure: 02:00
```

#### Tous les lundis à 9h
```
Type: Hebdomadaire
Jour: Lundi
Heure: 09:00
```

#### Toutes les 6 heures
```
Type: Intervalle
Intervalle: 6 heures
```

### Voir les Planifications

1. **Cliquez sur "Planifications"** dans le menu
2. Vous voyez toutes les planifications :
   - 📝 Script associé
   - ⏰ Fréquence
   - 📅 Prochaine exécution
   - ✅ Statut (Actif/Inactif)

### Activer/Désactiver une Planification

1. **Trouvez la planification**
2. **Cliquez sur le bouton ⏸️/▶️**
3. La planification est activée ou désactivée

### Modifier une Planification

1. **Cliquez sur "Modifier"**
2. **Changez** les paramètres
3. **Sauvegardez**

### Supprimer une Planification

1. **Cliquez sur le bouton 🗑️**
2. **Confirmez** la suppression
3. Le script n'est plus exécuté automatiquement

### Voir les Exécutions Planifiées

1. **Cliquez sur "Historique"** d'une planification
2. Vous voyez toutes les exécutions automatiques :
   - 📅 Date et heure
   - ✅ Statut
   - ⏱️ Durée
   - 📝 Sortie

---

## 🐍 Environnements Python

### Qu'est-ce qu'un Environnement ?

Un environnement Python est un **espace isolé** avec ses propres packages.

Avantages :
- 🔒 **Isolation** : Pas de conflits entre projets
- 📦 **Packages spécifiques** : Chaque projet a ses dépendances
- 🧪 **Tests** : Tester différentes versions

### Créer un Environnement

1. **Cliquez sur "Environnements Python"**
2. **Cliquez sur "Nouveau"**
3. **Entrez un nom** (ex: "mon_blog_env")
4. **Sélectionnez la version** de Python
5. **Cliquez sur "Créer"**

La création prend quelques secondes.

### Installer des Packages

1. **Ouvrez l'environnement**
2. **Cliquez sur "Installer un package"**
3. **Entrez le nom** (ex: "flask", "requests")
4. **Cliquez sur "Installer"**

### Voir les Packages Installés

1. **Ouvrez l'environnement**
2. La liste des packages s'affiche avec :
   - 📦 Nom
   - 🔢 Version
   - 📅 Date d'installation

### Désinstaller un Package

1. **Trouvez le package**
2. **Cliquez sur "Désinstaller"**
3. **Confirmez**

### Utiliser un Environnement

1. **Ouvrez un script**
2. **Sélectionnez l'environnement** dans la liste
3. **Sauvegardez**

Le script utilisera cet environnement lors de l'exécution.

### Supprimer un Environnement

1. **Cliquez sur le bouton 🗑️**
2. **Confirmez** la suppression
3. ⚠️ Tous les packages sont supprimés

---

## 🛡️ Analyse de Sécurité

### Qu'est-ce que l'Analyse de Sécurité ?

L'analyse de sécurité **détecte les vulnérabilités** dans votre code Python.

Elle trouve :
- 🔴 **Critiques** : eval(), exec(), injection SQL
- 🟡 **Élevées** : Mots de passe en clair, pickle
- 🔵 **Moyennes** : Imports dangereux
- ⚪ **Faibles** : Mauvaises pratiques

### Lancer une Analyse

1. **Ouvrez un fichier Python**
2. **Cliquez sur "Analyser"** dans le panneau Sécurité
3. **Attendez** quelques secondes
4. Les résultats s'affichent

### Comprendre les Résultats

Chaque problème affiche :
- 🎯 **Sévérité** : Critique, Élevé, Moyen, Faible
- 📝 **Message** : Description du problème
- 📍 **Ligne** : Où se trouve le problème
- 💡 **Recommandation** : Comment le corriger
- 🏷️ **CWE** : Référence de sécurité
- 🛡️ **OWASP** : Catégorie OWASP Top 10

### Filtrer les Résultats

Utilisez les boutons de filtre :
- **Tous** : Affiche tout
- **Critique** : Seulement les critiques
- **Élevé** : Seulement les élevés
- **Moyen** : Seulement les moyens
- **Faible** : Seulement les faibles

### Corriger un Problème

1. **Cliquez sur le problème**
2. **Lisez la recommandation**
3. **Modifiez le code**
4. **Relancez l'analyse**

### Exemple de Correction

#### ❌ Avant (Dangereux)
```python
result = eval(user_input)  # 🔴 CRITIQUE
```

#### ✅ Après (Sécurisé)
```python
import ast
result = ast.literal_eval(user_input)  # ✅ Sûr
```

---

## 🐛 Analyse d'Erreurs

### Qu'est-ce que l'Analyse d'Erreurs ?

L'analyse d'erreurs **détecte les bugs** dans votre code Python.

Elle trouve :
- ❌ **Erreurs de syntaxe** : Parenthèses manquantes, etc.
- ⚠️ **Avertissements** : Mauvaises pratiques
- ℹ️ **Informations** : Suggestions d'amélioration

### Lancer une Analyse

1. **Cliquez sur "Analyser Tout"** dans le panneau Erreurs
2. **Attendez** l'analyse de tous les fichiers
3. Les résultats s'affichent groupés par fichier

### Comprendre les Résultats

Chaque erreur affiche :
- 🎯 **Type** : SyntaxError, NameError, etc.
- 📝 **Message** : Description de l'erreur
- 📍 **Ligne et colonne** : Position exacte
- 📄 **Fichier** : Quel fichier contient l'erreur
- 💻 **Code** : La ligne problématique

### Filtrer les Résultats

- **Tous** : Affiche tout
- **Erreurs** : Seulement les erreurs
- **Avertissements** : Seulement les avertissements

### Naviguer vers une Erreur

1. **Cliquez sur l'erreur**
2. Le fichier s'ouvre automatiquement
3. Le curseur se place sur la ligne

### Exemples d'Erreurs Courantes

#### Parenthèse manquante
```python
def hello()  # ❌ Manque :
    print("Hello")
```

#### Variable non définie
```python
print(nom)  # ❌ nom n'existe pas
```

#### Indentation incorrecte
```python
def test():
print("test")  # ❌ Pas d'indentation
```

---

## 📊 Gestion de Versions (Git)

### Qu'est-ce que Git ?

Git est un système de **contrôle de version** qui :
- 💾 Sauvegarde l'historique de vos modifications
- 🔄 Permet de revenir en arrière
- 🌿 Gère les branches
- 👥 Facilite la collaboration

### Initialiser Git

1. **Ouvrez l'onglet "Git"**
2. **Cliquez sur "Initialiser Git"**
3. Un dépôt Git est créé

### Voir le Statut

1. **Cliquez sur "Statut"**
2. Vous voyez :
   - 📝 Fichiers modifiés
   - ➕ Fichiers ajoutés
   - ➖ Fichiers supprimés

### Créer un Commit

1. **Cliquez sur "Commit"**
2. **Entrez un message** (ex: "Ajout de la page d'accueil")
3. **Entrez votre nom** (optionnel)
4. **Cliquez sur "Créer"**

Un commit sauvegarde l'état actuel.

### Voir l'Historique

1. **Cliquez sur "Historique"**
2. Vous voyez tous les commits :
   - 📅 Date
   - 👤 Auteur
   - 📝 Message
   - 🔑 Hash (identifiant unique)

### Voir les Différences

1. **Cliquez sur "Diff"**
2. Vous voyez les modifications :
   - 🟢 Lignes ajoutées
   - 🔴 Lignes supprimées

### Créer une Branche

1. **Cliquez sur "Branches"**
2. **Cliquez sur "Nouvelle branche"**
3. **Entrez un nom** (ex: "feature-login")
4. **Cliquez sur "Créer"**

### Changer de Branche

1. **Cliquez sur "Branches"**
2. **Sélectionnez une branche**
3. **Cliquez sur "Changer"**

### Annuler un Commit

1. **Cliquez sur "Historique"**
2. **Trouvez le commit** à annuler
3. **Cliquez sur "Annuler"**
4. **Confirmez**

---

## 💾 Base de Données

### Qu'est-ce que le Gestionnaire de BD ?

Le gestionnaire de base de données vous permet de :
- 📊 Voir vos tables
- 🔍 Consulter les données
- ✏️ Exécuter des requêtes SQL
- 📈 Voir les statistiques

### Ouvrir le Gestionnaire

1. **Ouvrez l'onglet "Base de données"**
2. Si vous avez un fichier `.db`, il est détecté automatiquement

### Voir les Tables

1. La liste des tables s'affiche à gauche
2. **Cliquez sur une table** pour voir son contenu

### Voir le Schéma

1. **Sélectionnez une table**
2. **Cliquez sur "Schéma"**
3. Vous voyez :
   - 📋 Colonnes
   - 🔑 Types de données
   - 🔒 Contraintes

### Exécuter une Requête

1. **Cliquez sur "Requête SQL"**
2. **Entrez votre requête** :
```sql
SELECT * FROM users WHERE age > 18
```
3. **Cliquez sur "Exécuter"**
4. Les résultats s'affichent

### Voir les Statistiques

1. **Cliquez sur "Statistiques"**
2. Vous voyez :
   - 📊 Nombre de lignes par table
   - 💾 Taille de la base
   - 📈 Graphiques

---

## 📊 Monitoring

### Qu'est-ce que le Monitoring ?

Le monitoring surveille :
- 🖥️ **Système** : CPU, RAM, disque
- 🌐 **Applications** : Requêtes, erreurs
- ⚠️ **Alertes** : Problèmes détectés

### Accéder au Dashboard

1. **Cliquez sur "Dashboard"** dans le menu
2. Vous voyez :
   - 📊 Graphiques en temps réel
   - 📈 Statistiques
   - ⚠️ Alertes actives

### Métriques Système

- **CPU** : Utilisation du processeur
- **RAM** : Mémoire utilisée
- **Disque** : Espace disponible
- **Réseau** : Trafic entrant/sortant

### Métriques Application

- **Requêtes** : Nombre de requêtes HTTP
- **Temps de réponse** : Moyenne
- **Erreurs** : Nombre d'erreurs
- **Utilisateurs actifs** : Connexions

### Alertes

Les alertes vous préviennent quand :
- 🔴 CPU > 90%
- 🔴 RAM > 90%
- 🔴 Disque > 90%
- 🔴 Erreurs fréquentes

### Résoudre une Alerte

1. **Cliquez sur l'alerte**
2. **Lisez les détails**
3. **Prenez des mesures**
4. **Marquez comme résolue**

---

## 💡 Astuces et Raccourcis

### Raccourcis Clavier

#### Éditeur
- **Ctrl + S** : Sauvegarder
- **Ctrl + F** : Rechercher
- **Ctrl + H** : Remplacer
- **Ctrl + Z** : Annuler
- **Ctrl + Y** : Refaire
- **Ctrl + /** : Commenter/Décommenter

#### Navigation
- **Ctrl + P** : Ouvrir un fichier
- **Ctrl + B** : Basculer l'arborescence
- **Ctrl + `** : Ouvrir le terminal

### Astuces

#### 1. Recherche Rapide
Utilisez **Ctrl + P** pour ouvrir rapidement n'importe quel fichier.

#### 2. Multi-Curseur
Maintenez **Alt** et cliquez pour placer plusieurs curseurs.

#### 3. Sélection de Colonne
Maintenez **Alt + Shift** et glissez pour sélectionner une colonne.

#### 4. Dupliquer une Ligne
**Ctrl + D** duplique la ligne actuelle.

#### 5. Déplacer une Ligne
**Alt + ↑/↓** déplace la ligne vers le haut/bas.

---

## ❓ FAQ

### Comment créer ma première application ?

1. Cliquez sur "Nouvelle Application"
2. Entrez un nom
3. Cliquez sur "Créer"
4. Ouvrez l'application
5. Modifiez `app.py`
6. Cliquez sur "Démarrer"

### Comment installer des packages Python ?

1. Créez un environnement Python
2. Ouvrez l'environnement
3. Cliquez sur "Installer un package"
4. Entrez le nom (ex: "flask")
5. Cliquez sur "Installer"

### Comment planifier un script ?

1. Créez un script
2. Cliquez sur "Planifier"
3. Choisissez la fréquence
4. Configurez les paramètres
5. Cliquez sur "Créer"

### Comment corriger une erreur de sécurité ?

1. Lancez l'analyse de sécurité
2. Cliquez sur l'erreur
3. Lisez la recommandation
4. Modifiez le code
5. Relancez l'analyse

### Comment sauvegarder mon travail ?

1. Utilisez Git pour versionner
2. Créez des commits régulièrement
3. Exportez vos applications en ZIP
4. Sauvegardez sur un disque externe

### Comment collaborer avec d'autres ?

1. Initialisez Git
2. Créez des branches
3. Faites des commits
4. Exportez et partagez le ZIP
5. Ou utilisez un dépôt Git distant

### Que faire en cas d'erreur ?

1. Lisez le message d'erreur
2. Vérifiez les logs
3. Utilisez l'analyse d'erreurs
4. Consultez cette documentation
5. Cherchez sur Google/Stack Overflow

### Comment améliorer les performances ?

1. Surveillez le monitoring
2. Optimisez les requêtes SQL
3. Utilisez un cache
4. Minimisez les fichiers CSS/JS
5. Utilisez un CDN pour les assets

---

## 🎓 Conclusion

Félicitations ! Vous connaissez maintenant toutes les fonctionnalités de FlaskCode IDE.

### Prochaines Étapes

1. ✅ Créez votre première application
2. ✅ Explorez l'éditeur
3. ✅ Créez des scripts
4. ✅ Planifiez des tâches
5. ✅ Analysez votre code
6. ✅ Utilisez Git
7. ✅ Surveillez vos applications

### Ressources Supplémentaires

- 📚 [Documentation Flask](https://flask.palletsprojects.com/)
- 🐍 [Documentation Python](https://docs.python.org/)
- 🔒 [OWASP Top 10](https://owasp.org/Top10/)
- 📊 [Git Documentation](https://git-scm.com/doc)

### Support

Besoin d'aide ? Consultez :
- 📖 Cette documentation
- 💬 Les forums de la communauté
- 🐛 Le système de tickets
- 📧 Le support par email

---

**Bonne programmation avec FlaskCode IDE !** 🚀

*Version 1.0.0 - Novembre 2025*

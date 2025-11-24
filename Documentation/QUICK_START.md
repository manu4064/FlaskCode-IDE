# FlaskCode Manager - Guide de Démarrage Rapide

## 🚀 Démarrage

```bash
# Lancer l'application
python start.py
```

Accès : **http://localhost:5001/**

## 🔑 Connexion

- **Username** : admin
- **Password** : admin

## 📱 Navigation

### Menu Principal
1. **Gestion** - Panneau de contrôle des applications
2. **Applications** - Applications accessibles
3. **Dashboard** - Monitoring système
4. **Scripts** - Gestionnaire de scripts
5. **Permissions** - Gestion des permissions

## ✨ Nouvelles Fonctionnalités (Phases 1 & 2)

### Dashboard Enrichi
- Graphiques en temps réel (CPU, Mémoire, Disque)
- Historique des métriques (1h/6h/24h)
- Statistiques réseau
- Alertes avec résolution

### Éditeur Avancé

#### Terminal Intégré
- Cliquer sur **Terminal** dans la barre d'outils
- Exécuter des commandes dans le dossier de l'application
- Historique avec ↑/↓
- Bouton Clear pour effacer

#### Vue des Erreurs
- Cliquer sur **Erreurs** dans la barre d'outils
- Liste des erreurs récentes
- Bouton Actualiser

#### Arborescence Améliorée
- Boutons **Réduire tout** / **Développer tout**
- Clic sur +/- pour chaque dossier

#### Viewers Spécialisés
- **Images** : Affichage automatique (PNG, JPG, GIF, SVG)
- **CSV** : Tableau interactif
- **Markdown** : Éditeur avec prévisualisation

### Environnements Python (Backend)
- API REST complète
- Création d'environnements virtuels
- Installation de packages
- Interface à venir

## 🎯 Utilisation Rapide

### Créer une Application
1. Aller dans **Gestion**
2. Entrer un nom dans "Créer une Nouvelle Application"
3. Cliquer sur **Créer l'Application**

### Éditer le Code
1. Cliquer sur **Éditer** pour l'application
2. Sélectionner un fichier dans l'arborescence
3. Modifier le code
4. **Ctrl+S** pour sauvegarder

### Utiliser le Terminal
1. Dans l'éditeur, cliquer sur **Terminal**
2. Taper une commande (ex: `ls`, `pwd`, `python --version`)
3. Appuyer sur **Entrée**
4. Utiliser ↑/↓ pour l'historique

### Démarrer une Application
1. Dans **Gestion**, cliquer sur **Start**
2. L'application démarre sur un port automatique
3. Cliquer sur **Ouvrir** pour y accéder

### Voir les Erreurs
1. Dans l'éditeur, cliquer sur **Erreurs**
2. Liste des erreurs récentes
3. Cliquer sur **Actualiser** pour recharger

## 📊 Dashboard

### Métriques Système
- **CPU** : Utilisation en temps réel avec graphique
- **Mémoire** : Pourcentage et graphique
- **Disque** : Espace utilisé

### Historique
- Sélectionner **1h**, **6h** ou **24h**
- Graphique combiné CPU + Mémoire

### Alertes
- Liste des alertes actives
- Bouton **Résoudre** pour chaque alerte

## 🔧 Scripts Python

### Créer un Script
1. Aller dans **Scripts**
2. Cliquer sur **Nouveau**
3. Entrer nom, chemin, description
4. Cliquer sur **Enregistrer**

### Exécuter un Script
1. Sélectionner le script
2. Cliquer sur **Exécuter**
3. Voir les résultats dans l'historique

### Planifier un Script
1. Sélectionner le script
2. Cliquer sur **Planifier**
3. Choisir le type (interval, daily, weekly)
4. Entrer la valeur
5. Cliquer sur **Planifier**

## 🐍 Environnements Python (API)

### Créer un Environnement
```bash
curl -X POST http://localhost:5001/python-envs \
  -d "name=mon_env&python_version=python3"
```

### Installer un Package
```bash
curl -X POST http://localhost:5001/python-envs/1/packages \
  -d "package_name=flask"
```

### Lister les Environnements
```bash
curl http://localhost:5001/python-envs
```

## 🔐 Permissions

### Créer un Utilisateur
1. Aller dans **Permissions**
2. Cliquer sur **Nouvel Utilisateur**
3. Entrer username, password, email, rôle
4. Cliquer sur **Créer**

### Définir des Permissions
1. Sélectionner un utilisateur
2. Choisir une application
3. Cocher les permissions (lecture, écriture, exécution, suppression)
4. Cliquer sur **Sauvegarder**

## 🔍 Recherche et Filtres

### Filtrer les Applications
- Dans **Gestion**, utiliser la barre de recherche
- Filtrage en temps réel

### Rechercher dans les Applications Accessibles
- Dans **Applications**, utiliser la barre de recherche
- Filtrage instantané

## 🎨 Personnalisation

### Thème de l'Éditeur
- Par défaut : **vs-dark**
- Modifier dans la configuration

### Minimap
- Cliquer sur l'icône **Minimap** dans la barre d'outils
- Active/désactive la minimap de Monaco Editor

## 🐛 Débogage

### Voir les Logs d'une Application
1. Dans **Gestion**, cliquer sur **Logs**
2. Liste des événements
3. Boutons **Actualiser** et **Effacer**

### Console du Navigateur
- **F12** pour ouvrir les outils développeur
- Onglet **Console** pour voir les messages JavaScript
- Onglet **Network** pour voir les requêtes API

## 📝 Raccourcis Clavier

### Éditeur
- **Ctrl+S** : Sauvegarder
- **Ctrl+R** : Recharger
- **Ctrl+Shift+R** : Forcer le rechargement
- **Ctrl+F** : Rechercher
- **Ctrl+H** : Remplacer

### Terminal
- **↑** : Commande précédente
- **↓** : Commande suivante
- **Entrée** : Exécuter

## ⚠️ Notes Importantes

### Sécurité
- **Terminal** : Environnement de développement uniquement
- **Mot de passe** : Changer le mot de passe admin par défaut
- **Production** : Désactiver le terminal et ajouter HTTPS

### Performance
- **Graphiques** : Actualisation toutes les 5 secondes
- **Terminal** : Timeout de 30 secondes par commande
- **Monitoring** : Enregistrement toutes les 60 secondes

### Compatibilité
- **Navigateurs** : Chrome, Firefox, Edge (dernières versions)
- **Python** : 3.9+
- **OS** : Windows, Linux, macOS

## 🆘 Problèmes Courants

### L'application ne démarre pas
- Vérifier que le port n'est pas déjà utilisé
- Voir les logs dans **Gestion** > **Logs**

### Le terminal ne fonctionne pas
- Vérifier que les scripts JS sont chargés (F12 > Console)
- Actualiser la page (Ctrl+F5)

### Le dashboard est vide
- Attendre quelques secondes pour le chargement
- Vérifier la console (F12)
- Actualiser avec le bouton **Actualiser**

### Les viewers ne s'affichent pas
- Vérifier l'extension du fichier
- Actualiser la page
- Voir la console pour les erreurs

## 📚 Documentation Complète

- **README.md** : Vue d'ensemble
- **PHASE1_COMPLETE.md** : Détails Phase 1
- **PHASE2_COMPLETE.md** : Détails Phase 2
- **PHASE3_PROGRESS.md** : Détails Phase 3
- **INTEGRATION_GUIDE.md** : Guide d'intégration
- **FINAL_STATUS.md** : État du projet

## 🎉 Profitez de FlaskCode Manager!

Pour toute question, consultez la documentation ou ouvrez une issue sur GitHub.

---

**Version** : 2.5 (Phases 1 & 2 complètes, Phase 3 en cours)
**Date** : 19 Novembre 2025

# FlaskCode Manager 🚀

**Gestionnaire d'applications Flask tout-en-un avec éditeur de code intégré, monitoring, scripts et bien plus.**

## 🎯 Fonctionnalités Principales

### 📱 Gestion d'Applications
- Créer, éditer et supprimer des applications Flask
- Démarrer/arrêter les applications
- Proxy intégré pour accéder aux applications en cours
- Import/Export d'applications (ZIP)
- Monitoring des ressources (CPU, RAM)

### 💻 Éditeur de Code Avancé
- **Monaco Editor** avec coloration syntaxique
- **Terminal intégré** pour exécuter des commandes
- **Vue des erreurs** en temps réel
- **Viewers spécialisés** :
  - Images (PNG, JPG, GIF, SVG, etc.)
  - CSV/TSV avec tableau interactif
  - Markdown avec prévisualisation
- **Arborescence** avec réduction de dossiers
- Autocomplétion et minimap

### 📊 Dashboard de Monitoring
- Métriques système en temps réel (CPU, Mémoire, Disque)
- Graphiques historiques avec Chart.js
- Statistiques réseau (requêtes, connexions)
- Alertes avec résolution interactive
- Applications actives

### 🔧 Gestion de Scripts Python
- Enregistrement et exécution de scripts
- Planification (interval, daily, weekly)
- Historique des exécutions
- Logs détaillés
- Support multi-versions Python

### 🔀 Contrôle de Version (Git)
- Initialisation de dépôts
- Commits avec auteur personnalisable
- Branches et checkout
- Historique et diff
- Revert de commits

### 🗄️ Gestionnaire de Base de Données
- Exploration des tables SQLite
- Requêtes SQL personnalisées
- Visualisation des données
- Statistiques de base

### 🔐 Système de Permissions
- Authentification utilisateur
- Rôles (admin, developer)
- Permissions par application (lecture, écriture, exécution, suppression)
- Page de consultation des applications accessibles

## 🚀 Installation

### Prérequis
- Python 3.9+
- pip

### Installation des dépendances
```bash
pip install -r requirements.txt
```

### Dépendances principales
- Flask
- psutil (monitoring système)
- requests (proxy)
- SQLite3 (bases de données)

## 📖 Utilisation

### Démarrage
```bash
python start.py
```

Ou avec configuration personnalisée:
```bash
export FLASKCODE_HOST=0.0.0.0
export FLASKCODE_PORT=5001
export FLASKCODE_APPS_BASEPATH=/path/to/apps
python start.py
```

### Accès
- **Interface principale** : http://localhost:5001/
- **Dashboard** : http://localhost:5001/dashboard
- **Scripts** : http://localhost:5001/scripts-manager
- **Applications** : http://localhost:5001/apps/accessible

### Identifiants par défaut
- **Username** : admin
- **Password** : admin

⚠️ **Changez le mot de passe en production!**

## 📁 Structure du Projet

```
flaskcode/
├── flaskcode/
│   ├── __init__.py
│   ├── views.py              # Routes principales
│   ├── auth.py               # Authentification
│   ├── monitoring.py         # Monitoring système
│   ├── script_manager.py     # Gestion scripts
│   ├── version_control.py    # Git
│   ├── database_manager.py   # BDD
│   ├── static/
│   │   ├── css/
│   │   │   ├── modern-theme.css
│   │   │   └── editor-advanced.css
│   │   └── js/
│   │       ├── flaskcode.js
│   │       ├── editor-advanced.js
│   │       └── file-viewers.js
│   └── templates/
│       └── flaskcode/
│           ├── control_panel.html
│           ├── dashboard.html
│           ├── index.html
│           └── ...
├── apps/                     # Applications Flask
├── scripts/                  # Scripts Python
├── start.py                  # Script de démarrage
└── README.md
```

## 🎨 Captures d'écran

### Panneau de Contrôle
Gérez toutes vos applications Flask depuis une interface unique.

### Dashboard
Surveillez les performances système et les applications en temps réel.

### Éditeur de Code
Monaco Editor avec terminal intégré et viewers spécialisés.

## 🔧 Configuration

### Variables d'Environnement
```bash
FLASKCODE_HOST=127.0.0.1          # Hôte du serveur
FLASKCODE_PORT=5001               # Port du serveur
FLASKCODE_APPS_BASEPATH=./apps    # Dossier des applications
FLASKCODE_EDITOR_THEME=vs-dark    # Thème de l'éditeur
```

### Configuration par Application
Chaque application peut avoir sa propre configuration:
- Port de démarrage
- Environnement (dev/prod/test)
- Version Python
- Requirements
- Variables d'environnement

## 📚 Documentation

### Phase 1 - Navigation & Dashboard
Voir [PHASE1_COMPLETE.md](PHASE1_COMPLETE.md)
- Navbar améliorée
- Dashboard enrichi
- Monitoring avancé
- Page applications accessibles

### Phase 2 - Éditeur Avancé
Voir [PHASE2_COMPLETE.md](PHASE2_COMPLETE.md)
- Terminal intégré
- Vue des erreurs
- Réduction de dossiers
- Viewers spécialisés

### Changelog
Voir [CHANGELOG.md](CHANGELOG.md)

## 🛡️ Sécurité

### Recommandations
- ⚠️ **Terminal** : Désactiver en production ou limiter les commandes
- 🔐 **Authentification** : Changer les identifiants par défaut
- 🔒 **Permissions** : Configurer les permissions utilisateur
- 🌐 **Réseau** : Ne pas exposer sur Internet sans HTTPS

### Environnement de Développement
FlaskCode est conçu pour le développement local. Pour la production:
- Utiliser un reverse proxy (nginx, Apache)
- Activer HTTPS
- Configurer un firewall
- Limiter les accès réseau

## 🤝 Contribution

Les contributions sont les bienvenues! Pour contribuer:
1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📝 Licence

MIT License - Voir le fichier LICENSE pour plus de détails.

## 🙏 Remerciements

- **Monaco Editor** : Éditeur de code
- **Chart.js** : Graphiques
- **Bootstrap 3** : Framework CSS
- **Font Awesome** : Icônes
- **Flask** : Framework web Python

## 📞 Support

Pour toute question ou problème:
- Ouvrir une issue sur GitHub
- Consulter la documentation
- Vérifier les logs dans `flaskcode_*.db`

## 🗺️ Roadmap

### Phase 3 - Scripts Avancés (À venir)
- [ ] Gestion d'environnements Python
- [ ] Points d'arrêt et débogage
- [ ] Planifications fines
- [ ] Vue globale des planifications

### Phase 4 - Synchronisation & Documentation (À venir)
- [ ] Surveillance prod/dev
- [ ] Documentation modifiable
- [ ] Habilitations avancées

---

**Développé avec ❤️ pour simplifier le développement Flask**

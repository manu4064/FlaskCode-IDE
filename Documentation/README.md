# 🚀 FlaskCode IDE - Multi-App Development Environment

[![MIT License](https://img.shields.io/github/license/sujeetkv/flaskcode.svg)](https://github.com/sujeetkv/flaskcode/blob/master/LICENSE)

Un environnement de développement intégré (IDE) web moderne pour créer, éditer, héberger et exécuter plusieurs applications Flask depuis une interface unique.

## ✨ Nouvelles Fonctionnalités

- 🎨 **Design Moderne** - Interface avec gradient bleu indigo → vert émeraude
- 🚀 **Multi-Applications** - Gérez plusieurs apps Flask simultanément
- 🔗 **Routage Automatique** - Chaque app accessible via `/{nom_app}/app/`
- ▶️ **Contrôle en Direct** - Démarrez/arrêtez vos applications en un clic
- 💻 **Monaco Editor** - Éditeur de code puissant (moteur de VS Code)
- 📊 **Tableau de Bord** - Vue d'ensemble de toutes vos applications
- 🎯 **Interface Intuitive** - Design optimisé pour la productivité

![FlaskCode IDE](https://user-images.githubusercontent.com/17122995/92307134-bc8f9e00-efb1-11ea-93c3-49aa6c52cca3.png)


## 📦 Installation

### Installation Rapide

```bash
# Cloner le repository
git clone <votre-repo>
cd flaskcode

# Installer les dépendances
pip install -r requirements.txt

# Tester l'installation
python test_installation.py
```

### Installation via pip (version originale)

```bash
pip install flaskcode
```

## 🚀 Démarrage Rapide

### Méthode 1: Script de Démarrage (Recommandé)

```bash
python start.py
```

### Méthode 2: CLI

```bash
# Démarrage simple
python -m flaskcode

# Avec options
python -m flaskcode --host 0.0.0.0 --port 5001 --editor-theme vs-dark
```

### Méthode 3: Script de Développement

```bash
python run_dev.py
```

Puis ouvrez votre navigateur : **http://localhost:5001/**

## 📖 Utilisation

### 1️⃣ Créer une Application

1. Accédez au tableau de bord
2. Entrez un nom dans "Créer une Nouvelle Application"
3. Cliquez sur "Créer l'Application"
4. Une structure Flask de base est générée

### 2️⃣ Éditer le Code

1. Cliquez sur "Éditer" pour votre application
2. Utilisez l'éditeur Monaco (comme VS Code)
3. Sauvegardez avec `Ctrl+S`

### 3️⃣ Démarrer l'Application

1. Cliquez sur "Start" dans le tableau de bord
2. L'app démarre sur un port automatique
3. Cliquez sur "Ouvrir" pour y accéder

### 4️⃣ Accéder à votre Application

- **Via le bouton "Ouvrir"** dans le tableau de bord
- **URL directe**: `http://localhost:5001/{nom_app}/app/`

## ⚙️ Configuration

### Variables d'Environnement

```bash
FLASKCODE_HOST=127.0.0.1
FLASKCODE_PORT=5001
FLASKCODE_APPS_BASEPATH=./apps
FLASKCODE_EDITOR_THEME=vs-dark
```

### Options CLI

```bash
Options:
  -h, --host TEXT                 IP ou hostname (défaut: 127.0.0.1)
  -p, --port INTEGER              Port (défaut: 5001)
  --username TEXT                 Nom d'utilisateur HTTP Basic Auth
  --password TEXT                 Mot de passe HTTP Basic Auth
  --editor-theme [vs|vs-dark|hc-black|hc-light]
                                  Thème de l'éditeur (défaut: vs-dark)
  --debug                         Mode debug Flask
  --env TEXT                      Environnement Flask (défaut: development)
  --version                       Afficher la version
  --help                          Afficher l'aide
```


## 🔧 Intégration dans votre Application Flask

FlaskCode peut être intégré dans votre propre application Flask :

```python
from flask import Flask
import flaskcode

app = Flask(__name__)
app.config.from_object(flaskcode.default_config)
app.config['FLASKCODE_APPS_BASEPATH'] = '/path/to/apps/folder'
app.register_blueprint(flaskcode.blueprint)

@app.route('/')
def hello():
    return "Hello World!"

if __name__ == '__main__':
    app.run()
```

Accédez ensuite à FlaskCode : http://127.0.0.1:5000/

## 📚 Documentation

- **[Guide d'Utilisation Complet](GUIDE_UTILISATION.md)** - Guide détaillé en français
- **[README Français](README_FR.md)** - Documentation complète en français
- **[Configuration](.env.example)** - Exemple de configuration

## 🎯 Exemples

### Application Simple

Une application de démonstration est incluse dans `apps/demo_app/`. Elle montre :
- Design moderne avec le thème indigo → émeraude
- API REST avec endpoints
- Interface interactive
- Mise à jour en temps réel

### Créer votre Propre Application

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Mon Application Flask</h1>'

@app.route('/api/data')
def api_data():
    return jsonify({'message': 'Hello from API!'})

if __name__ == '__main__':
    app.run()
```


## 🛠️ Technologies

- **[Flask](http://flask.pocoo.org)** - Framework web Python
- **[Monaco Editor](https://microsoft.github.io/monaco-editor)** - Éditeur de code (moteur de VS Code)
- **[Bootstrap](https://getbootstrap.com/)** - Framework CSS
- **[jQuery](https://jquery.com/)** - Manipulation DOM
- **[Font Awesome](https://fontawesome.com/)** - Icônes
- **[Requests](https://requests.readthedocs.io/)** - Client HTTP pour le proxy

## 🎨 Caractéristiques du Design

- **Gradient Moderne** : Bleu indigo foncé (#1a1f3a) → Vert émeraude (#10b981)
- **Interface Glassmorphism** : Effets de transparence et de flou
- **Animations Fluides** : Transitions et effets visuels
- **Responsive** : Adapté aux différentes tailles d'écran
- **Dark Theme** : Optimisé pour réduire la fatigue oculaire

## 📋 Fonctionnalités Détaillées

### Gestionnaire d'Applications
- ✅ Créer plusieurs applications Flask
- ✅ Démarrer/arrêter les applications
- ✅ Voir le statut en temps réel
- ✅ Accès direct via proxy

### Éditeur de Code
- ✅ Coloration syntaxique
- ✅ Auto-complétion
- ✅ Rechercher/Remplacer
- ✅ Minimap
- ✅ Support multi-fichiers
- ✅ Sauvegarde automatique

### Système de Routage
- ✅ Chaque app sur `/{nom_app}/app/`
- ✅ Proxy transparent
- ✅ Gestion automatique des ports
- ✅ Isolation des applications

## 🧪 Tests

```bash
# Tester l'installation
python test_installation.py

# Lancer les tests unitaires
pytest

# Linter
pylint flaskcode
```

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet
2. Créez une branche (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

## 📝 Changelog

### Version Améliorée (2024)
- ✨ Design moderne bleu indigo → vert émeraude
- ✨ Gestionnaire multi-applications
- ✨ Système de proxy pour routage
- ✨ Interface utilisateur optimisée
- ✨ Documentation en français
- ✨ Scripts de démarrage améliorés

### Version Originale
- Éditeur de code web basique
- Support Flask
- Monaco Editor

## 👥 Auteurs

- **Version Originale** : [Sujeet Kumar](https://github.com/sujeetkv)
- **Améliorations** : Design moderne, multi-apps, proxy routing, interface optimisée

## 📄 Licence

Ce projet est sous licence MIT - voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 🙏 Remerciements

- Sujeet Kumar pour FlaskCode original
- Microsoft pour Monaco Editor
- La communauté Flask
- Tous les contributeurs

## 📞 Support

- 📖 [Guide d'Utilisation](GUIDE_UTILISATION.md)
- 🐛 [Signaler un Bug](https://github.com/sujeetkv/flaskcode/issues)
- 💡 [Demander une Fonctionnalité](https://github.com/sujeetkv/flaskcode/issues)

---

<div align="center">
  <strong>Fait avec ❤️ pour la communauté Flask</strong>
  <br>
  <sub>Développez, testez et déployez vos applications Flask en toute simplicité</sub>
</div>

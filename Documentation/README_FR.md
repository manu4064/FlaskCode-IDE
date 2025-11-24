# FlaskCode - IDE Web pour Applications Flask

Un environnement de développement intégré (IDE) web moderne permettant de créer, éditer, héberger et exécuter plusieurs applications Flask depuis une interface unique.

## 🎨 Design

Interface moderne avec un dégradé de couleurs allant du **bleu indigo foncé** au **vert émeraude**, offrant une expérience visuelle agréable et professionnelle.

## ✨ Fonctionnalités

- 🚀 **Gestionnaire d'applications** - Créez et gérez plusieurs applications Flask
- 💻 **Éditeur Monaco** - Éditeur de code puissant avec coloration syntaxique
- ▶️ **Exécution en direct** - Démarrez/arrêtez vos applications en un clic
- 🔗 **Routage automatique** - Chaque app est accessible via `/{nom_app}/app/`
- 🎯 **Interface intuitive** - Design moderne et facile à utiliser
- 📁 **Explorateur de fichiers** - Navigation dans l'arborescence de vos projets

## 📦 Installation

```bash
# Cloner le repository
git clone <votre-repo>
cd flaskcode

# Installer les dépendances
pip install -r requirements.txt

# Ou installer en mode développement
pip install -r requirements-dev.txt
```

## 🚀 Démarrage

### Méthode 1: CLI

```bash
# Démarrer avec le dossier par défaut
python -m flaskcode

# Ou spécifier un dossier
python -m flaskcode /chemin/vers/vos/apps

# Avec options
python -m flaskcode --host 0.0.0.0 --port 5001 --editor-theme vs-dark
```

### Méthode 2: Script Python

```bash
python run_dev.py
```

### Méthode 3: Intégration dans votre app Flask

```python
from flask import Flask
import flaskcode

app = Flask(__name__)
app.config.from_object(flaskcode.default_config)
app.config['FLASKCODE_APPS_BASEPATH'] = '/chemin/vers/apps'
app.register_blueprint(flaskcode.blueprint)

if __name__ == '__main__':
    app.run()
```

## 📖 Utilisation

1. **Accédez au tableau de bord** : `http://localhost:5001/`

2. **Créez une nouvelle application** :
   - Entrez un nom (lettres, chiffres, tirets, underscores)
   - Cliquez sur "Créer l'Application"
   - Une structure Flask de base est générée automatiquement

3. **Éditez votre code** :
   - Cliquez sur "Éditer" pour ouvrir l'éditeur Monaco
   - Modifiez vos fichiers Python, HTML, CSS, etc.
   - Sauvegardez avec Ctrl+S ou le bouton "Save"

4. **Démarrez votre application** :
   - Cliquez sur "Start" dans le tableau de bord
   - L'application démarre sur un port automatique
   - Cliquez sur "Ouvrir" pour accéder à votre app

5. **Accédez à votre application** :
   - URL: `http://localhost:5001/{nom_app}/app/`
   - Exemple: `http://localhost:5001/myapp/app/`

## 🎯 Structure d'une Application

Quand vous créez une application, la structure suivante est générée :

```
apps/
└── mon_app/
    └── app.py          # Point d'entrée Flask
```

Vous pouvez ajouter d'autres fichiers via l'éditeur :
- Templates HTML
- Fichiers CSS/JS statiques
- Modules Python supplémentaires
- Configuration, etc.

## ⚙️ Configuration

### Variables d'environnement

```bash
FLASKCODE_APPS_BASEPATH=/chemin/vers/apps
FLASKCODE_EDITOR_THEME=vs-dark
FLASKCODE_USERNAME=admin
FLASKCODE_PASSWORD=secret
```

### Options CLI

```
Options:
  -h, --host TEXT                 IP ou hostname (défaut: 127.0.0.1)
  -p, --port INTEGER              Port (défaut: 5001)
  --username TEXT                 Nom d'utilisateur HTTP Basic Auth
  --password TEXT                 Mot de passe HTTP Basic Auth
  --editor-theme [vs|vs-dark|hc-black|hc-light]
                                  Thème de l'éditeur (défaut: vs-dark)
  --debug                         Mode debug Flask
  --env TEXT                      Environnement Flask (défaut: development)
```

## 🎨 Thèmes Disponibles

- `vs` - Visual Studio clair
- `vs-dark` - Visual Studio sombre (par défaut)
- `hc-black` - Contraste élevé noir
- `hc-light` - Contraste élevé clair

## 🔧 Développement

```bash
# Installer les dépendances de développement
pip install -r requirements-dev.txt

# Lancer les tests
pytest

# Linter
pylint flaskcode
```

## 📝 Notes Importantes

- Les applications sont exécutées dans des processus séparés
- Chaque application obtient un port unique automatiquement
- Le routage proxy permet d'accéder aux apps via `/{nom_app}/app/`
- Les modifications de code nécessitent un redémarrage de l'app

## 🛠️ Technologies Utilisées

- **Flask** - Framework web Python
- **Monaco Editor** - Éditeur de code (utilisé par VS Code)
- **Bootstrap** - Framework CSS
- **jQuery** - Manipulation DOM
- **Font Awesome** - Icônes

## 📄 Licence

MIT License - Voir le fichier LICENSE pour plus de détails

## 👤 Auteur

Basé sur FlaskCode par Sujeet Kumar, amélioré avec :
- Design moderne bleu indigo → vert émeraude
- Gestionnaire d'applications multi-instances
- Système de proxy pour le routage
- Interface utilisateur optimisée

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer des fonctionnalités
- Soumettre des pull requests

## 📞 Support

Pour toute question ou problème, ouvrez une issue sur GitHub.

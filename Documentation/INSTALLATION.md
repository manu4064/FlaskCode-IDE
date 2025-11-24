# 📦 Guide d'Installation - FlaskCode IDE

## 🎯 Prérequis

### Système d'Exploitation
- ✅ Windows 10/11
- ✅ macOS 10.15+
- ✅ Linux (Ubuntu, Debian, Fedora, etc.)

### Logiciels Requis
- **Python** : Version 3.7 ou supérieure
- **pip** : Gestionnaire de paquets Python
- **Git** : Pour cloner le repository (optionnel)

### Vérifier Python
```bash
python --version
# ou
python3 --version

# Devrait afficher: Python 3.7.x ou supérieur
```

### Vérifier pip
```bash
pip --version
# ou
pip3 --version

# Devrait afficher: pip 20.x.x ou supérieur
```

---

## 🚀 Installation

### Méthode 1: Installation Complète (Recommandée)

#### Étape 1: Cloner le Repository
```bash
# Avec Git
git clone <url-du-repository>
cd flaskcode

# Ou télécharger et extraire le ZIP
```

#### Étape 2: Créer un Environnement Virtuel (Recommandé)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Étape 3: Installer les Dépendances
```bash
pip install -r requirements.txt
```

#### Étape 4: Tester l'Installation
```bash
python test_installation.py
```

#### Étape 5: Démarrer FlaskCode
```bash
python start.py
```

#### Étape 6: Ouvrir le Navigateur
```
http://localhost:5001/
```

---

### Méthode 2: Installation Rapide

```bash
# Une seule commande
pip install -r requirements.txt && python start.py
```

---

### Méthode 3: Installation pour Développement

```bash
# Installer les dépendances de développement
pip install -r requirements-dev.txt

# Lancer en mode développement
python run_dev.py
```

---

## 🔧 Configuration

### Configuration de Base

#### Créer un fichier .env
```bash
# Copier l'exemple
cp .env.example .env

# Éditer selon vos besoins
```

#### Contenu du .env
```bash
# Serveur
FLASKCODE_HOST=127.0.0.1
FLASKCODE_PORT=5001

# Chemins
FLASKCODE_APPS_BASEPATH=./apps

# Éditeur
FLASKCODE_EDITOR_THEME=vs-dark

# Flask
FLASK_ENV=development
FLASK_DEBUG=1
```

### Configuration Avancée

#### Avec Authentification
```bash
# Dans .env
FLASKCODE_USERNAME=admin
FLASKCODE_PASSWORD=votre_mot_de_passe_securise
```

#### Changer le Port
```bash
# Dans .env
FLASKCODE_PORT=8080

# Ou via CLI
python start.py --port 8080
```

#### Changer le Thème
```bash
# Dans .env
FLASKCODE_EDITOR_THEME=vs  # Clair
# ou
FLASKCODE_EDITOR_THEME=vs-dark  # Sombre (défaut)
```

---

## 🐛 Résolution de Problèmes

### Problème: Python non trouvé

**Symptôme:**
```
'python' n'est pas reconnu en tant que commande interne
```

**Solution:**
```bash
# Essayez python3
python3 --version

# Ou installez Python depuis python.org
```

### Problème: pip non trouvé

**Symptôme:**
```
'pip' n'est pas reconnu en tant que commande interne
```

**Solution:**
```bash
# Essayez pip3
pip3 --version

# Ou installez pip
python -m ensurepip --upgrade
```

### Problème: Erreur d'import Flask

**Symptôme:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
# Installer Flask
pip install flask

# Ou toutes les dépendances
pip install -r requirements.txt
```

### Problème: Erreur d'import requests

**Symptôme:**
```
ModuleNotFoundError: No module named 'requests'
```

**Solution:**
```bash
# Installer requests
pip install requests

# Ou toutes les dépendances
pip install -r requirements.txt
```

### Problème: Port déjà utilisé

**Symptôme:**
```
OSError: [Errno 48] Address already in use
```

**Solution:**
```bash
# Changer le port
python start.py --port 5002

# Ou tuer le processus utilisant le port
# Windows
netstat -ano | findstr :5001
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:5001 | xargs kill -9
```

### Problème: Permission refusée

**Symptôme:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
```bash
# Exécuter avec les permissions appropriées
# Ou changer le dossier d'installation

# Linux/macOS
sudo chown -R $USER:$USER .
```

### Problème: Dossier apps non créé

**Symptôme:**
```
Le dossier apps n'existe pas
```

**Solution:**
```bash
# Créer manuellement
mkdir apps

# Ou lancer le test d'installation
python test_installation.py
```

---

## ✅ Vérification de l'Installation

### Test Complet
```bash
python test_installation.py
```

**Résultat attendu:**
```
🧪 Test d'Installation - FlaskCode IDE
============================================================

🔍 Test des imports...
  ✅ Flask installé
  ✅ Requests installé
  ✅ FlaskCode importable

📁 Test de la structure...
  ✅ flaskcode/__init__.py
  ✅ flaskcode/views.py
  ✅ flaskcode/utils.py
  ...

📂 Test du dossier apps...
  ✅ Dossier existe: /path/to/apps

🎯 Test de l'application de démonstration...
  ✅ Application de démo trouvée

============================================================
📊 Résultats des Tests
============================================================
✅ PASS - Imports
✅ PASS - Structure
✅ PASS - Dossier Apps
✅ PASS - Application Démo
============================================================

🎉 Tous les tests sont passés!
```

### Test Manuel

#### 1. Démarrer FlaskCode
```bash
python start.py
```

#### 2. Vérifier la Sortie
```
============================================================
🚀 FlaskCode IDE - Environnement de Développement Flask
============================================================

🌐 Serveur: http://127.0.0.1:5001/
📂 Dossier des apps: /path/to/apps
🎨 Thème: Indigo → Émeraude

💡 Conseils:
   - Créez une nouvelle app depuis le tableau de bord
   - Éditez le code avec Monaco Editor
   - Démarrez vos apps et accédez-y via /{nom_app}/app/

⌨️  Appuyez sur Ctrl+C pour arrêter le serveur
============================================================
```

#### 3. Ouvrir le Navigateur
```
http://localhost:5001/
```

#### 4. Vérifier l'Interface
- ✅ Tableau de bord s'affiche
- ✅ Design bleu indigo → vert émeraude
- ✅ Formulaire de création d'app visible
- ✅ Pas d'erreurs dans la console

---

## 🔄 Mise à Jour

### Mettre à Jour les Dépendances
```bash
pip install --upgrade -r requirements.txt
```

### Mettre à Jour FlaskCode
```bash
# Avec Git
git pull origin main

# Puis réinstaller les dépendances
pip install -r requirements.txt
```

---

## 🗑️ Désinstallation

### Supprimer l'Environnement Virtuel
```bash
# Désactiver l'environnement
deactivate

# Supprimer le dossier
# Windows
rmdir /s venv

# macOS/Linux
rm -rf venv
```

### Supprimer FlaskCode
```bash
# Supprimer le dossier complet
cd ..
# Windows
rmdir /s flaskcode

# macOS/Linux
rm -rf flaskcode
```

---

## 📚 Prochaines Étapes

Après l'installation réussie:

1. **Lisez le [Guide de Démarrage Rapide](QUICKSTART.md)**
2. **Consultez le [Guide d'Utilisation](GUIDE_UTILISATION.md)**
3. **Explorez l'[Application de Démo](apps/demo_app/)**
4. **Créez votre première application!**

---

## 🆘 Support

### Documentation
- [README Principal](README.md)
- [Guide d'Utilisation](GUIDE_UTILISATION.md)
- [FAQ et Dépannage](GUIDE_UTILISATION.md#-dépannage)

### Communauté
- Ouvrir une issue sur GitHub
- Consulter les issues existantes
- Contribuer au projet

### Ressources Externes
- [Documentation Flask](https://flask.palletsprojects.com/)
- [Documentation Python](https://docs.python.org/)
- [Monaco Editor](https://microsoft.github.io/monaco-editor/)

---

<div align="center">
  <strong>Installation Terminée! 🎉</strong>
  <br><br>
  <em>Prêt à développer avec FlaskCode IDE</em>
  <br><br>
  <a href="QUICKSTART.md">Démarrage Rapide →</a>
</div>

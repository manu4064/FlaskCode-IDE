# ⚡ Démarrage Rapide - FlaskCode IDE

## 🚀 En 3 Minutes

### 1️⃣ Installation (1 minute)

```bash
# Cloner le projet
git clone <votre-repo>
cd flaskcode

# Installer les dépendances
pip install -r requirements.txt
```

### 2️⃣ Démarrage (30 secondes)

```bash
# Lancer l'IDE
python start.py
```

### 3️⃣ Utilisation (1 minute 30)

1. **Ouvrir le navigateur** : http://localhost:5001/
2. **Créer une app** : Entrez "myapp" et cliquez "Créer"
3. **Éditer le code** : Cliquez "Éditer"
4. **Démarrer l'app** : Cliquez "Start"
5. **Voir le résultat** : Cliquez "Ouvrir"

🎉 **C'est tout !** Vous avez créé et lancé votre première application Flask.

---

## 📝 Exemple Complet

### Créer une API Simple

1. **Créer l'application "api"**
   ```
   Tableau de bord → Créer une Nouvelle Application
   Nom: api
   → Créer l'Application
   ```

2. **Éditer le code**
   ```
   Cliquez "Éditer" → Ouvrir app.py
   ```

3. **Remplacer le contenu par:**
   ```python
   from flask import Flask, jsonify
   
   app = Flask(__name__)
   
   @app.route('/')
   def home():
       return jsonify({
           'message': 'Bienvenue sur mon API!',
           'version': '1.0.0'
       })
   
   @app.route('/users')
   def users():
       return jsonify({
           'users': [
               {'id': 1, 'name': 'Alice'},
               {'id': 2, 'name': 'Bob'},
               {'id': 3, 'name': 'Charlie'}
           ]
       })
   
   if __name__ == '__main__':
       app.run()
   ```

4. **Sauvegarder** : `Ctrl+S`

5. **Démarrer** : Retour au tableau de bord → "Start"

6. **Tester** : Cliquez "Ouvrir" ou allez sur:
   - http://localhost:5001/api/app/
   - http://localhost:5001/api/app/users

---

## 🎨 Créer une Application Web

### 1. Créer l'application "webapp"

### 2. Éditer app.py
```python
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Ma WebApp</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #1a1f3a, #10b981);
            color: white;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .container {
            text-align: center;
            background: rgba(45, 53, 97, 0.9);
            padding: 50px;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }
        h1 { color: #10b981; }
        button {
            background: linear-gradient(135deg, #10b981, #34d399);
            border: none;
            padding: 15px 30px;
            border-radius: 8px;
            color: #1a1f3a;
            font-weight: bold;
            cursor: pointer;
            font-size: 16px;
        }
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(16, 185, 129, 0.4);
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Ma WebApp Flask</h1>
        <p>Créée avec FlaskCode IDE</p>
        <button onclick="alert('Hello from Flask!')">Cliquez-moi!</button>
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML)

if __name__ == '__main__':
    app.run()
```

### 3. Démarrer et tester!

---

## 🎯 Commandes Essentielles

### Dans l'Éditeur
- `Ctrl+S` : Sauvegarder
- `Ctrl+F` : Rechercher
- `Ctrl+Z` : Annuler
- `Ctrl+/` : Commenter

### Dans le Terminal
```bash
# Démarrer FlaskCode
python start.py

# Tester l'installation
python test_installation.py

# Avec options
python -m flaskcode --host 0.0.0.0 --port 8080
```

---

## 📚 Ressources

### Documentation
- [Guide Complet](GUIDE_UTILISATION.md)
- [Fonctionnalités](FEATURES.md)
- [README Français](README_FR.md)

### Exemples
- Application de démo : `apps/demo_app/`
- Exemples dans le guide d'utilisation

### Support
- Documentation Flask : https://flask.palletsprojects.com/
- Monaco Editor : https://microsoft.github.io/monaco-editor/

---

## 🐛 Problèmes Courants

### L'app ne démarre pas
```bash
# Vérifier les dépendances
pip install -r requirements.txt

# Tester l'installation
python test_installation.py
```

### Port déjà utilisé
```bash
# Changer le port
python start.py
# Puis modifier FLASKCODE_PORT dans .env
```

### Modifications non visibles
1. Sauvegarder le fichier (`Ctrl+S`)
2. Arrêter l'app (bouton "Stop")
3. Redémarrer l'app (bouton "Start")
4. Rafraîchir le navigateur (`Ctrl+F5`)

---

## 💡 Astuces

### Productivité
- Utilisez `Ctrl+D` pour sélection multiple
- `Alt+↑/↓` pour déplacer des lignes
- Minimap pour navigation rapide

### Organisation
```
mon_app/
├── app.py              # Point d'entrée
├── templates/          # HTML
├── static/            # CSS, JS, images
└── requirements.txt   # Dépendances
```

### Débogage
- Vérifiez la console du navigateur (F12)
- Regardez les logs dans le terminal
- Testez les routes une par une

---

## 🎉 Prochaines Étapes

1. **Explorez** l'application de démo
2. **Créez** votre première app
3. **Expérimentez** avec les routes
4. **Ajoutez** des templates HTML
5. **Partagez** vos créations!

---

<div align="center">
  <strong>Bon développement avec FlaskCode IDE! 🚀</strong>
  <br><br>
  <em>Questions? Consultez le <a href="GUIDE_UTILISATION.md">Guide Complet</a></em>
</div>

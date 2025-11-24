# 🔧 Dépannage Rapide - FlaskCode IDE

## 🚨 Problèmes Courants et Solutions

### 1. ❌ Erreur 404 - Resource Data

**Symptôme:**
```
GET http://127.0.0.1:5001/resource-data/app.py.txt 404 (NOT FOUND)
```

**Solution:**
✅ **CORRIGÉ!** Les modifications ont été appliquées dans:
- `flaskcode/__init__.py` - Ajout de `proxy_app` aux exclusions
- `flaskcode/views.py` - Amélioration de la gestion des routes
- `flaskcode/templates/flaskcode/index.html` - Ajout de messages de debug

**Action:** Redémarrez le serveur et vérifiez la console
```bash
# Ctrl+C pour arrêter
python start.py

# Puis ouvrir F12 dans le navigateur pour voir les messages de debug
```

**Guide de débogage détaillé:** [DEBUG_ERREUR_404.md](DEBUG_ERREUR_404.md)

---

### 2. ❌ L'application ne démarre pas

**Symptôme:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
pip install -r requirements.txt
```

---

### 3. ❌ Port déjà utilisé

**Symptôme:**
```
OSError: [Errno 48] Address already in use
```

**Solution:**
```bash
# Option 1: Changer le port
python start.py --port 5002

# Option 2: Tuer le processus (Windows)
netstat -ano | findstr :5001
taskkill /PID <PID> /F

# Option 2: Tuer le processus (Linux/Mac)
lsof -ti:5001 | xargs kill -9
```

---

### 4. ❌ L'éditeur ne charge pas les fichiers

**Symptôme:**
- L'éditeur s'ouvre mais reste vide
- Erreur 404 dans la console

**Solution:**
1. Vérifier que l'application existe:
```bash
dir apps\nom_app  # Windows
ls apps/nom_app   # Linux/Mac
```

2. Vérifier que `app.py` existe:
```bash
dir apps\nom_app\app.py  # Windows
ls apps/nom_app/app.py   # Linux/Mac
```

3. Redémarrer FlaskCode:
```bash
python start.py
```

---

### 5. ❌ Modifications non sauvegardées

**Symptôme:**
- Vous modifiez le code mais les changements ne sont pas visibles

**Solution:**
1. Sauvegarder avec `Ctrl+S`
2. Vérifier le message de confirmation
3. Arrêter et redémarrer l'application
4. Rafraîchir le navigateur (`Ctrl+F5`)

---

### 6. ❌ L'application ne démarre pas (Start)

**Symptôme:**
- Clic sur "Start" mais l'app reste "Arrêté"

**Solution:**
1. Vérifier les erreurs dans `app.py`:
```python
# app.py doit contenir au minimum:
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello!'

if __name__ == '__main__':
    app.run()
```

2. Vérifier que Flask est installé:
```bash
pip install flask
```

3. Vérifier les logs dans le terminal

---

### 7. ❌ Erreur 500 - Internal Server Error

**Symptôme:**
```
500 Internal Server Error
```

**Solution:**
1. Vérifier les logs dans le terminal
2. Activer le mode debug:
```bash
python start.py --debug
```

3. Vérifier la configuration:
```bash
# Créer .env si nécessaire
cp .env.example .env
```

---

### 8. ❌ Le proxy ne fonctionne pas

**Symptôme:**
- L'app démarre mais `/{app_name}/app/` retourne une erreur

**Solution:**
1. Vérifier que l'app est bien démarrée (statut "En cours")
2. Attendre quelques secondes après le démarrage
3. Vérifier le port assigné dans le tableau de bord
4. Tester directement: `http://localhost:{port}/`

---

### 9. ❌ Erreur d'import requests

**Symptôme:**
```
ModuleNotFoundError: No module named 'requests'
```

**Solution:**
```bash
pip install requests
# ou
pip install -r requirements.txt
```

---

### 10. ❌ Le design ne s'affiche pas correctement

**Symptôme:**
- Pas de couleurs bleu/vert
- Design basique

**Solution:**
1. Vider le cache du navigateur (`Ctrl+Shift+Delete`)
2. Rafraîchir avec `Ctrl+F5`
3. Vérifier que `modern-theme.css` existe:
```bash
dir flaskcode\static\css\modern-theme.css  # Windows
ls flaskcode/static/css/modern-theme.css   # Linux/Mac
```

---

## 🧪 Tests de Diagnostic

### Test Complet
```bash
python test_installation.py
```

**Résultat attendu:**
```
✅ PASS - Imports
✅ PASS - Structure
✅ PASS - Dossier Apps
✅ PASS - Application Démo
```

### Test Manuel

#### 1. Démarrage
```bash
python start.py
```
✅ Devrait afficher:
```
🚀 FlaskCode IDE - Environnement de Développement Flask
🌐 Serveur: http://127.0.0.1:5001/
```

#### 2. Tableau de Bord
- Ouvrir http://localhost:5001/
- ✅ Design bleu indigo → vert émeraude
- ✅ Formulaire de création visible
- ✅ Liste des applications (peut être vide)

#### 3. Création d'Application
- Entrer "test_app"
- Cliquer "Créer l'Application"
- ✅ Message de succès
- ✅ Application apparaît dans la liste

#### 4. Éditeur
- Cliquer "Éditer" sur test_app
- ✅ Monaco Editor s'ouvre
- ✅ Fichier `app.py` s'affiche
- ✅ Pas d'erreur 404 dans la console

#### 5. Sauvegarde
- Modifier le code
- `Ctrl+S`
- ✅ Message "File saved successfully"

#### 6. Démarrage de l'App
- Retour au tableau de bord
- Cliquer "Start"
- ✅ Statut passe à "En cours"
- ✅ Port s'affiche
- ✅ Bouton "Ouvrir" apparaît

#### 7. Accès à l'App
- Cliquer "Ouvrir"
- ✅ Nouvelle fenêtre s'ouvre
- ✅ Application s'affiche

---

## 🔍 Commandes de Débogage

### Vérifier Python
```bash
python --version
# Devrait afficher: Python 3.7+ ou supérieur
```

### Vérifier pip
```bash
pip --version
# Devrait afficher: pip 20.x ou supérieur
```

### Vérifier les Dépendances
```bash
pip list | findstr flask     # Windows
pip list | grep flask        # Linux/Mac
```

### Vérifier les Ports Utilisés
```bash
# Windows
netstat -ano | findstr :5001

# Linux/Mac
lsof -i :5001
```

### Vérifier la Structure
```bash
# Windows
tree /F apps

# Linux/Mac
tree apps
```

---

## 📞 Obtenir de l'Aide

### Documentation
1. **[LISEZMOI_DABORD.md](LISEZMOI_DABORD.md)** - Guide de démarrage
2. **[GUIDE_UTILISATION.md](GUIDE_UTILISATION.md)** - Guide complet
3. **[CORRECTION_ERREUR_404.md](CORRECTION_ERREUR_404.md)** - Correction de l'erreur 404

### Support
- 🐛 Ouvrir une issue sur GitHub
- 📖 Consulter la documentation complète
- 💬 Rejoindre la communauté

---

## ✅ Checklist de Vérification

Avant de demander de l'aide, vérifiez:

- [ ] Python 3.7+ est installé
- [ ] Les dépendances sont installées (`pip install -r requirements.txt`)
- [ ] Le serveur démarre sans erreur
- [ ] Le dossier `apps/` existe
- [ ] Le fichier `modern-theme.css` existe
- [ ] Le cache du navigateur est vidé
- [ ] Vous avez redémarré le serveur après les modifications

---

## 🚀 Redémarrage Complet

Si rien ne fonctionne, essayez un redémarrage complet:

```bash
# 1. Arrêter le serveur
# Ctrl+C

# 2. Réinstaller les dépendances
pip uninstall flask requests -y
pip install -r requirements.txt

# 3. Tester l'installation
python test_installation.py

# 4. Redémarrer
python start.py

# 5. Vider le cache du navigateur
# Ctrl+Shift+Delete

# 6. Ouvrir dans un nouvel onglet
# http://localhost:5001/
```

---

<div align="center">
  <strong>Besoin d'Aide Supplémentaire?</strong>
  <br><br>
  <p>Consultez la documentation complète ou ouvrez une issue sur GitHub</p>
  <br>
  <a href="INDEX.md">📚 Documentation Complète</a>
</div>

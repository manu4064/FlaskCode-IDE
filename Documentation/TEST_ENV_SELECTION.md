# 🧪 Test - Sélection d'Environnements Python

## 🎯 Test Rapide (5 minutes)

### Préparation

```bash
# 1. Démarrer FlaskCode
python start.py

# 2. Aller sur http://localhost:5001/
# 3. Se connecter : admin / admin
```

---

## Test 1 : Créer un Environnement ✅

```
1. Cliquer "Python" (navbar)
2. Cliquer "Nouvel Environnement"
3. Nom : "test_requests"
4. Python : "python3"
5. Cliquer "Créer"
✅ Environnement créé

6. Cliquer "Gérer les Packages"
7. Installer "requests"
✅ Package installé
```

---

## Test 2 : Script avec Environnement ✅

```
1. Cliquer "Scripts" (navbar)
2. Cliquer "Nouveau"
3. Nom : "test_env_script"
4. Description : "Test environnement virtuel"
5. Cliquer "Créer"

6. Dans l'éditeur, écrire :
```python
import requests
print("requests version:", requests.__version__)
print("✅ Environnement virtuel fonctionne!")
```

7. Sélectionner "test_requests" dans la liste déroulante
8. Cliquer "Sauvegarder"
9. Cliquer "Exécuter"

✅ Doit afficher :
   requests version: 2.31.0
   ✅ Environnement virtuel fonctionne!
```

---

## Test 3 : Script avec Python Système ✅

```
1. Créer un nouveau script "test_system"
2. Écrire :
```python
import sys
print("Python:", sys.executable)
print("Version:", sys.version)
```

3. Laisser "Python système" sélectionné
4. Sauvegarder et Exécuter

✅ Doit afficher le Python système
```

---

## Test 4 : Configuration Application ✅

```
1. Créer une nouvelle application "test_app"
2. Ouvrir l'application
3. Onglet "Configuration"

4. Vérifier que la liste "Environnement Python" contient :
   - Python système (par défaut)
   - test_requests

5. Sélectionner "test_requests"
6. Fichier d'exécution : "app.py"
7. Cliquer "Sauvegarder la Configuration"

✅ Configuration sauvegardée

8. Cliquer "Recharger"
✅ Les valeurs sont conservées
```

---

## Test 5 : Changement d'Environnement ✅

```
1. Créer un 2ème environnement "test_flask"
2. Installer "flask" dedans

3. Retourner au script "test_env_script"
4. Changer le code :
```python
import flask
print("Flask version:", flask.__version__)
print("✅ Nouvel environnement!")
```

5. Sélectionner "test_flask"
6. Sauvegarder et Exécuter

✅ Doit afficher :
   Flask version: 3.0.0
   ✅ Nouvel environnement!
```

---

## Test 6 : Vérification Isolation ✅

```
1. Script avec "test_requests" :
```python
try:
    import flask
    print("❌ Flask trouvé (ne devrait pas)")
except ImportError:
    print("✅ Flask non trouvé (isolation OK)")

import requests
print("✅ Requests trouvé")
```

2. Exécuter
✅ Doit afficher :
   ✅ Flask non trouvé (isolation OK)
   ✅ Requests trouvé
```

---

## Test 7 : Logs de Débogage ✅

```
1. Regarder la console Python où FlaskCode tourne
2. Exécuter un script avec environnement virtuel

✅ Doit voir :
   Exécution du script test_env_script avec: 
   D:\...\python_envs\test_requests\Scripts\python.exe ...
```

---

## ✅ Checklist de Validation

### Environnements Python
- [ ] Créer un environnement
- [ ] Installer des packages
- [ ] Voir l'environnement dans les listes déroulantes

### Scripts
- [ ] Sélectionner un environnement
- [ ] Sauvegarder la sélection
- [ ] Exécuter avec l'environnement
- [ ] Changer d'environnement
- [ ] Utiliser Python système

### Applications
- [ ] Sélectionner un environnement
- [ ] Entrer un fichier d'exécution
- [ ] Sauvegarder la configuration
- [ ] Recharger et vérifier

### Isolation
- [ ] Packages isolés par environnement
- [ ] Pas de conflit entre environnements
- [ ] Python système toujours disponible

---

## 🎯 Résultats Attendus

### Tous les Tests Passent ✅

```
✅ Environnements créés
✅ Packages installés
✅ Scripts exécutés avec environnements
✅ Configuration applications sauvegardée
✅ Isolation fonctionnelle
✅ Changement d'environnement OK
✅ Python système disponible
✅ Logs détaillés
```

---

## 🚨 Problèmes Possibles

### Environnement Non Trouvé
```
Erreur : "Python non trouvé dans l'environnement virtuel"
Solution : Recréer l'environnement
```

### Package Manquant
```
Erreur : "ModuleNotFoundError: No module named 'requests'"
Solution : Vérifier que le bon environnement est sélectionné
```

### Liste Vide
```
Problème : Aucun environnement dans la liste
Solution : Créer au moins un environnement dans "Python"
```

---

## 💡 Cas d'Usage Réels

### Data Science
```
Environnement : data_science
Packages : pandas, numpy, matplotlib, scikit-learn
Scripts : analyse_data.py, visualisation.py
```

### Web Development
```
Environnement : web_dev
Packages : flask, requests, beautifulsoup4
Application : mon_site
Fichier : app.py
```

### Automation
```
Environnement : automation
Packages : selenium, pytest, black
Scripts : test_runner.py, formatter.py
```

---

## 🎉 Validation Finale

Si tous les tests passent :

```
🎉 FÉLICITATIONS !

La sélection d'environnements Python fonctionne parfaitement !

Vous pouvez maintenant :
✅ Créer des environnements dédiés
✅ Isoler les dépendances
✅ Exécuter des scripts avec l'environnement choisi
✅ Configurer des applications avec des environnements
✅ Gérer plusieurs projets sans conflit

FlaskCode Manager est prêt pour le développement professionnel !
```

---

*Dernière mise à jour : 19 novembre 2025*
*Durée du test : 5-10 minutes*

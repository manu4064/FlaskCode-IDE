# 🧪 Guide de Test - Installation Packages Pip

## 🎯 Tests Rapides (5 minutes)

### Test 1 : Créer un Environnement
```
1. Démarrer FlaskCode : python start.py
2. Aller sur http://localhost:5001/
3. Se connecter : admin / admin
4. Cliquer sur "Python" dans la navbar
5. Cliquer sur "Test Python"
   ✅ Doit afficher : "Test Python réussi!"
6. Cliquer sur "Nouvel Environnement"
7. Nom : "test_env"
8. Python : "python3"
9. Cliquer "Créer"
   ✅ Doit créer l'environnement en quelques secondes
```

### Test 2 : Installer un Package
```
1. Cliquer sur "Gérer les Packages" de test_env
2. Dans le champ, entrer : "requests"
3. Cliquer "Installer"
   ✅ Doit afficher : "requests installé avec succès"
4. Voir "requests" dans la liste avec sa version
   ✅ Exemple : requests | 2.31.0
```

### Test 3 : Installer Plusieurs Packages
```
1. Installer "flask"
   ✅ Doit installer Flask et ses dépendances
2. Installer "numpy"
   ✅ Doit installer NumPy
3. Voir tous les packages dans la liste
   ✅ Doit afficher : flask, requests, numpy, click, werkzeug, etc.
```

### Test 4 : Mettre à Jour Pip
```
1. Dans la gestion des packages
2. Cliquer sur "Mettre à jour pip"
   ✅ Doit afficher : "Pip mis à jour avec succès"
```

### Test 5 : Désinstaller un Package
```
1. Trouver "numpy" dans la liste
2. Cliquer sur l'icône poubelle (rouge)
3. Confirmer la désinstallation
   ✅ numpy doit disparaître de la liste
```

---

## 🔍 Tests Avancés (10 minutes)

### Test 6 : Installation avec Version Spécifique
```
Package : flask==2.3.0
✅ Doit installer Flask version 2.3.0 exactement
```

### Test 7 : Installation de Packages Complexes
```
1. pandas
   ✅ Doit installer pandas et toutes ses dépendances
2. matplotlib
   ✅ Doit installer matplotlib
3. scikit-learn
   ✅ Doit installer scikit-learn (peut prendre 2-3 minutes)
```

### Test 8 : Gestion d'Erreurs
```
1. Essayer d'installer : "package_qui_nexiste_pas_xyz123"
   ✅ Doit afficher : "Erreur installation: No matching distribution found"
2. Essayer d'installer : ""
   ✅ Doit afficher : "Nom du package requis"
```

### Test 9 : Environnements Multiples
```
1. Créer "env_flask" avec python3
2. Installer "flask" dans env_flask
3. Créer "env_django" avec python3
4. Installer "django" dans env_django
5. Vérifier que chaque environnement a ses propres packages
   ✅ env_flask : flask uniquement
   ✅ env_django : django uniquement
```

### Test 10 : Suppression d'Environnement
```
1. Créer "env_temp"
2. Installer quelques packages
3. Cliquer "Supprimer" sur env_temp
4. Confirmer
   ✅ L'environnement doit disparaître
   ✅ Le dossier doit être supprimé
```

---

## 🐛 Tests de Débogage

### Vérifier les Logs
```
1. Ouvrir la console Python où FlaskCode tourne
2. Installer un package
3. Voir les logs :
   Installation de requests avec: C:\...\python.exe -m pip install requests
   ✅ La commande doit être affichée
```

### Vérifier les Chemins
```
1. Créer un environnement
2. Noter le chemin affiché
3. Vérifier que le dossier existe :
   Windows : python_envs\test_env\Scripts\python.exe
   Linux : python_envs/test_env/bin/python
   ✅ Les fichiers doivent exister
```

### Tester Manuellement
```
1. Ouvrir un terminal
2. Activer l'environnement :
   Windows : python_envs\test_env\Scripts\activate
   Linux : source python_envs/test_env/bin/activate
3. Vérifier pip :
   pip list
   ✅ Doit afficher les packages installés
4. Tester Python :
   python -c "import requests; print(requests.__version__)"
   ✅ Doit afficher la version de requests
```

---

## ✅ Checklist de Validation

### Installation
- [ ] Créer un environnement
- [ ] Installer requests
- [ ] Installer flask
- [ ] Installer numpy
- [ ] Installer pandas
- [ ] Installer avec version spécifique (flask==2.3.0)

### Désinstallation
- [ ] Désinstaller un package
- [ ] Confirmer la suppression de la liste
- [ ] Vérifier avec pip list manuellement

### Mise à Jour
- [ ] Mettre à jour pip
- [ ] Vérifier le message de succès

### Gestion d'Erreurs
- [ ] Package inexistant
- [ ] Nom vide
- [ ] Timeout (package très lourd)

### Interface
- [ ] Bouton "Test Python" fonctionne
- [ ] Liste des packages s'affiche
- [ ] Boutons de désinstallation visibles
- [ ] Bouton "Mettre à jour pip" visible
- [ ] Messages de succès/erreur clairs

### Multi-Environnements
- [ ] Créer plusieurs environnements
- [ ] Installer différents packages dans chacun
- [ ] Vérifier l'isolation des packages
- [ ] Supprimer un environnement

---

## 🎯 Résultats Attendus

### Tous les Tests Passent ✅
```
✅ Création d'environnements : OK
✅ Installation de packages : OK
✅ Désinstallation de packages : OK
✅ Mise à jour de pip : OK
✅ Test Python : OK
✅ Gestion d'erreurs : OK
✅ Interface : OK
✅ Multi-environnements : OK
```

### Performance
```
⚡ Création environnement : 5-10 secondes
⚡ Installation requests : 5-10 secondes
⚡ Installation flask : 10-15 secondes
⚡ Installation numpy : 30-60 secondes
⚡ Installation pandas : 1-2 minutes
⚡ Désinstallation : 2-5 secondes
⚡ Mise à jour pip : 10-20 secondes
```

---

## 🚨 Problèmes Possibles

### Python Non Trouvé
```
Erreur : "Python non trouvé"
Solution : Installer Python 3.9+ et l'ajouter au PATH
```

### Timeout
```
Erreur : "Timeout après 5 minutes"
Solution : Package trop lourd, augmenter le timeout ou installer manuellement
```

### Permission Denied
```
Erreur : "Permission denied"
Solution : Exécuter FlaskCode avec les droits appropriés
```

### Package Non Trouvé
```
Erreur : "No matching distribution found"
Solution : Vérifier le nom du package sur PyPI
```

---

## 📝 Notes

### Packages Recommandés pour Tests
```
✅ Légers (< 10 secondes)
- requests
- click
- colorama
- python-dotenv

✅ Moyens (10-30 secondes)
- flask
- django
- fastapi
- pytest

✅ Lourds (30-120 secondes)
- numpy
- pandas
- matplotlib
- scikit-learn
```

### Commandes Utiles
```bash
# Lister les environnements
ls python_envs/

# Activer un environnement (Windows)
python_envs\test_env\Scripts\activate

# Activer un environnement (Linux/Mac)
source python_envs/test_env/bin/activate

# Lister les packages
pip list

# Vérifier un package
pip show requests

# Désinstaller manuellement
pip uninstall requests -y
```

---

## 🎉 Validation Finale

### Si Tous les Tests Passent
```
🎉 FÉLICITATIONS !

L'installation de packages pip fonctionne parfaitement !

✅ Environnements Python : OK
✅ Installation packages : OK
✅ Désinstallation packages : OK
✅ Mise à jour pip : OK
✅ Interface complète : OK
✅ Gestion d'erreurs : OK

FlaskCode Manager est prêt pour le développement Python professionnel !
```

---

**🚀 Bon Test !** ✅

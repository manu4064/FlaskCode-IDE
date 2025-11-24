# 🧪 Test de l'Analyseur de Sécurité

## 🎯 Application de Test Créée

J'ai créé une application Flask avec **28+ vulnérabilités intentionnelles** pour tester l'analyseur de sécurité.

**Emplacement** : `apps/security_test_app/`

---

## 📁 Fichiers Créés

### 1. app.py (11 vulnérabilités)
- Clé secrète faible
- Mots de passe en dur
- Injection SQL
- Injection de commande
- eval(), exec(), compile()
- XSS
- Fichier temporaire non sécurisé
- Désérialisation pickle
- input() sans validation
- Mode debug en production

### 2. utils.py (17 vulnérabilités)
- Secrets AWS, JWT, API keys
- Mots de passe en dur
- Injection SQL
- shell=True
- eval(), exec(), compile()
- pickle.loads()
- Fichiers /tmp
- Tokens GitHub, Stripe, SendGrid

### 3. README.md
- Documentation complète
- Liste des vulnérabilités
- Corrections recommandées

---

## 🧪 Test Rapide (2 minutes)

### Étape 1 : Ouvrir l'application

```
1. Démarrer FlaskCode : python start.py
2. Aller sur http://localhost:5001/
3. Se connecter : admin / admin
4. Cliquer sur "security_test_app" dans la liste
5. Cliquer "Éditer"
```

### Étape 2 : Analyser app.py

```
1. Dans l'arborescence, cliquer sur "app.py"
2. Le fichier s'ouvre dans l'éditeur
3. Cliquer sur "🛡️ Sécurité" dans la barre d'outils
4. Le panneau de sécurité s'affiche
5. Cliquer sur "🔍 Analyser"
```

### Étape 3 : Vérifier les résultats

**Résultats attendus :**

```
Résumé :
🔴 Critique : 4-5
🟠 Élevé : 4-5
🟡 Moyen : 2-3
✅ Total : 11 problèmes
```

**Problèmes détectés :**

1. ✅ Ligne 18 : Clé secrète faible
2. ✅ Ligne 21 : Mot de passe en dur (DATABASE_PASSWORD)
3. ✅ Ligne 22 : Secret en dur (API_KEY)
4. ✅ Ligne 44 : Injection SQL
5. ✅ Ligne 56 : Injection de commande (shell=True)
6. ✅ Ligne 66 : eval()
7. ✅ Ligne 77 : XSS (concaténation template)
8. ✅ Ligne 89 : Fichier /tmp non sécurisé
9. ✅ Ligne 105 : pickle.loads()
10. ✅ Ligne 118 : compile()
11. ✅ Ligne 147 : debug=True

### Étape 4 : Analyser utils.py

```
1. Cliquer sur "utils.py" dans l'arborescence
2. Cliquer sur "🛡️ Sécurité"
3. Cliquer sur "🔍 Analyser"
```

**Résultats attendus :**

```
Résumé :
🔴 Critique : 6-7
🟠 Élevé : 8-9
🟡 Moyen : 2-3
✅ Total : 17 problèmes
```

### Étape 5 : Consulter les conseils

```
1. Cliquer sur "💡 Conseils"
2. Lire les bonnes pratiques
3. Voir les outils recommandés
```

---

## 📊 Détections Attendues

### Par Type de Vulnérabilité

| Type | Nombre | Sévérité |
|------|--------|----------|
| eval() / exec() | 6-8 | 🔴 CRITIQUE |
| Secrets en dur | 10-12 | 🟠 ÉLEVÉ |
| Injection SQL | 2-3 | 🔴 CRITIQUE |
| shell=True | 2-3 | 🔴 CRITIQUE |
| pickle | 3-4 | 🟠 ÉLEVÉ |
| Fichiers /tmp | 2-3 | 🟡 MOYEN |
| input() | 2-3 | 🟡 MOYEN |
| debug=True | 1 | 🟠 ÉLEVÉ |
| XSS | 1 | 🟠 ÉLEVÉ |

### Par Fichier

| Fichier | Critique | Élevé | Moyen | Total |
|---------|----------|-------|-------|-------|
| app.py | 4-5 | 4-5 | 2-3 | 11 |
| utils.py | 6-7 | 8-9 | 2-3 | 17 |
| **TOTAL** | **10-12** | **12-14** | **4-6** | **28** |

---

## 🔍 Exemples de Détection

### Exemple 1 : eval()

**Code (app.py, ligne 66)**
```python
result = eval(code)
```

**Détection attendue**
```
🔴 CRITIQUE | Ligne 66
Utilisation de eval() - Risque d'injection de code

💡 Recommandation:
Utilisez ast.literal_eval() ou json.loads() à la place

Catégorie: code_injection
Code: EVAL_USAGE
```

### Exemple 2 : Injection SQL

**Code (app.py, ligne 44)**
```python
sql = "SELECT * FROM users WHERE name = '%s'" % query
cursor.execute(sql)
```

**Détection attendue**
```
🔴 CRITIQUE | Ligne 44
Possible injection SQL - Concaténation de chaînes dans une requête

💡 Recommandation:
Utilisez des requêtes paramétrées avec ? ou des ORM

Catégorie: sql_injection
Code: SQL_INJECTION
```

### Exemple 3 : Secrets en dur

**Code (app.py, ligne 22)**
```python
API_KEY = "sk-1234567890abcdef"
```

**Détection attendue**
```
🟠 ÉLEVÉ | Ligne 22
Mot de passe ou secret en dur: API_KEY

💡 Recommandation:
Utilisez des variables d'environnement ou un gestionnaire de secrets

Catégorie: hardcoded_secrets
Code: HARDCODED_SECRET
```

### Exemple 4 : shell=True

**Code (app.py, ligne 56)**
```python
result = subprocess.run(command, shell=True, ...)
```

**Détection attendue**
```
🔴 CRITIQUE | Ligne 56
subprocess avec shell=True - Risque d'injection de commande

💡 Recommandation:
Utilisez shell=False et passez les arguments en liste

Catégorie: command_injection
Code: SHELL_INJECTION
```

---

## ✅ Validation

### Checklist

- [ ] Application créée dans apps/security_test_app/
- [ ] app.py avec 11 vulnérabilités
- [ ] utils.py avec 17 vulnérabilités
- [ ] README.md avec documentation
- [ ] Ouvrir app.py dans l'éditeur
- [ ] Cliquer sur "Sécurité"
- [ ] Cliquer sur "Analyser"
- [ ] Voir le résumé (Critique, Élevé, Moyen, Total)
- [ ] Voir la liste des problèmes
- [ ] Chaque problème a :
  - [ ] Badge de sévérité coloré
  - [ ] Message clair
  - [ ] Numéro de ligne
  - [ ] Catégorie
  - [ ] Code d'erreur
  - [ ] Recommandation
- [ ] Cliquer sur "Conseils"
- [ ] Voir les bonnes pratiques
- [ ] Tester avec utils.py
- [ ] Vérifier que tous les problèmes sont détectés

---

## 🎓 Apprentissage

### Ce que vous apprendrez

1. **Identifier** les vulnérabilités courantes
2. **Comprendre** pourquoi elles sont dangereuses
3. **Corriger** avec les bonnes pratiques
4. **Prévenir** dans vos futurs projets

### Vulnérabilités Couvertes

- ✅ Injection de code (eval, exec, compile)
- ✅ Injection SQL
- ✅ Injection de commande
- ✅ XSS (Cross-Site Scripting)
- ✅ Secrets en dur
- ✅ Désérialisation non sûre
- ✅ Fichiers temporaires non sécurisés
- ✅ Entrées non validées
- ✅ Mode debug en production
- ✅ Clés secrètes faibles

---

## 🔒 Sécurité

**⚠️ IMPORTANT**

Cette application est **UNIQUEMENT** pour les tests !

**Ne JAMAIS** :
- ❌ Déployer en production
- ❌ Exposer sur Internet
- ❌ Utiliser avec des données réelles
- ❌ Copier ce code dans d'autres projets

**Toujours** :
- ✅ Utiliser dans un environnement de test
- ✅ Apprendre des erreurs
- ✅ Appliquer les corrections
- ✅ Écrire du code sûr

---

## 🎉 Conclusion

**L'analyseur de sécurité détecte automatiquement 28+ vulnérabilités !**

Utilisez cette application pour :
- ✅ Tester l'analyseur
- ✅ Apprendre la sécurité
- ✅ Comprendre les vulnérabilités
- ✅ Améliorer vos compétences

**Développez en toute sécurité avec FlaskCode Manager !** 🛡️

---

*Guide de test créé le 19 novembre 2025*
*Application de test : apps/security_test_app/*

# Guide de l'Analyseur de Code

## Vue d'ensemble

L'analyseur de code FlaskCode est un outil puissant qui détecte automatiquement les erreurs, les avertissements et les problèmes de sécurité dans votre code Python.

## Fonctionnalités

### 1. Analyse des Erreurs

L'analyseur détecte :
- **Erreurs de syntaxe** : Parenthèses manquantes, indentation incorrecte, etc.
- **Erreurs de logique** : Variables non définies, fonctions vides, etc.
- **Mauvaises pratiques** : Arguments mutables par défaut, imports dans les fonctions, etc.

### 2. Analyse de Sécurité

L'analyseur identifie :
- **Vulnérabilités critiques** : `eval()`, `exec()`, injection de commandes
- **Secrets en dur** : Mots de passe, clés API dans le code
- **Problèmes d'injection** : SQL injection, command injection
- **Mauvaises pratiques de sécurité** : `shell=True`, imports dangereux

### 3. Analyse de Projet

Analysez tous les fichiers Python de votre projet en un clic :
- Statistiques globales
- Groupement par fichier
- Filtrage par sévérité
- Export des résultats

## Utilisation

### Dans l'Éditeur

1. Ouvrez un fichier Python dans l'éditeur
2. Les panneaux d'analyse apparaissent automatiquement à droite
3. Cliquez sur **"Analyser Tout"** pour scanner le projet complet
4. Cliquez sur **"Analyser"** dans le panneau Sécurité pour une analyse de sécurité

### Page Analyseur Dédiée

1. Accédez à **Analyseur** dans le menu principal
2. Collez votre code Python dans la zone de texte
3. Choisissez le type d'analyse :
   - **Analyser les Erreurs** : Détecte les erreurs de syntaxe et de logique
   - **Analyser la Sécurité** : Identifie les vulnérabilités
   - **Analyse Complète** : Combine les deux analyses

### Filtres et Navigation

- **Filtres par sévérité** : Erreurs, Avertissements, Critique, Élevé, Moyen, Faible
- **Groupement par fichier** : Cliquez pour déplier/replier
- **Tout Déplier/Replier** : Boutons pour gérer tous les groupes

## Interprétation des Résultats

### Niveaux de Sévérité

#### Erreurs
- 🔴 **Erreur** : Empêche l'exécution du code
- 🟡 **Avertissement** : Peut causer des problèmes
- 🔵 **Info** : Suggestion d'amélioration

#### Sécurité
- 🔴 **Critique** : Vulnérabilité majeure, correction immédiate requise
- 🟠 **Élevé** : Problème de sécurité sérieux
- 🟡 **Moyen** : Risque modéré
- ⚪ **Faible** : Amélioration recommandée

### Recommandations

Chaque problème de sécurité inclut :
- **Description** : Explication du problème
- **Ligne de code** : Localisation précise
- **Recommandation** : Solution proposée
- **Références** : CWE, OWASP (si applicable)

## Bonnes Pratiques

### 1. Validation des Entrées
```python
# ❌ Mauvais
user_input = input("Entrez une valeur: ")
result = eval(user_input)  # Dangereux !

# ✅ Bon
import ast
user_input = input("Entrez une valeur: ")
try:
    result = ast.literal_eval(user_input)  # Sécurisé
except ValueError:
    print("Entrée invalide")
```

### 2. Gestion des Secrets
```python
# ❌ Mauvais
API_KEY = "sk-1234567890abcdef"  # Secret en dur

# ✅ Bon
import os
API_KEY = os.environ.get('API_KEY')  # Variable d'environnement
```

### 3. Exécution de Commandes
```python
# ❌ Mauvais
import subprocess
subprocess.run(user_input, shell=True)  # Injection possible

# ✅ Bon
import subprocess
subprocess.run(['ls', '-la'], shell=False)  # Sécurisé
```

### 4. Requêtes SQL
```python
# ❌ Mauvais
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")  # SQL injection

# ✅ Bon
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))  # Paramétré
```

## Outils Complémentaires

### Bandit
Analyseur de sécurité Python professionnel
```bash
pip install bandit
bandit -r votre_projet/
```

### Safety
Vérification des vulnérabilités des dépendances
```bash
pip install safety
safety check
```

### Pylint
Analyseur de qualité de code
```bash
pip install pylint
pylint votre_fichier.py
```

### Black
Formateur de code automatique
```bash
pip install black
black votre_fichier.py
```

## Configuration

### Règles de Sécurité

Les règles de sécurité sont définies dans `flaskcode/security_rules.json`. Vous pouvez :
- Ajouter de nouvelles règles
- Modifier les sévérités
- Désactiver certaines vérifications

### Personnalisation

Modifiez les fichiers suivants pour personnaliser l'analyseur :
- `flaskcode/error_analyzer.py` : Logique d'analyse des erreurs
- `flaskcode/security_analyzer.py` : Logique d'analyse de sécurité
- `flaskcode/security_rules.json` : Règles de sécurité

## API

### Analyser du Code

```python
from flaskcode.error_analyzer import ErrorAnalyzer
from flaskcode.security_analyzer import SecurityAnalyzer

# Analyse des erreurs
error_analyzer = ErrorAnalyzer()
result = error_analyzer.analyze_code(code, filename='test.py')

# Analyse de sécurité
security_analyzer = SecurityAnalyzer()
result = security_analyzer.analyze_code(code, filename='test.py')
```

### Analyser un Projet

```python
from flaskcode.project_analyzer import analyze_project_path

result = analyze_project_path('/path/to/project')
print(f"Erreurs: {result['total_errors']}")
print(f"Sécurité: {result['total_security_issues']}")
```

## Routes API

### POST /python/errors/analyze
Analyse le code pour détecter les erreurs
```bash
curl -X POST http://localhost:5000/python/errors/analyze \
  -d "code=import os\nprint('hello')" \
  -d "filename=test.py"
```

### POST /security/analyze
Analyse le code pour détecter les problèmes de sécurité
```bash
curl -X POST http://localhost:5000/security/analyze \
  -d "code=password='secret123'" \
  -d "filename=test.py"
```

### POST /<app_name>/analyze-project
Analyse complète d'un projet
```bash
curl -X POST http://localhost:5000/myapp/analyze-project
```

## Dépannage

### L'analyse ne démarre pas
- Vérifiez que le fichier est bien un fichier Python (.py)
- Assurez-vous que le serveur est démarré
- Consultez les logs du serveur

### Faux positifs
- Certaines détections peuvent être des faux positifs
- Utilisez les filtres pour masquer les avertissements non pertinents
- Modifiez les règles dans `security_rules.json`

### Performance
- L'analyse de gros projets peut prendre du temps
- Utilisez les filtres pour limiter l'affichage
- Analysez des fichiers individuels plutôt que le projet complet

## Références

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [CWE - Common Weakness Enumeration](https://cwe.mitre.org/)
- [Python Security Best Practices](https://python.readthedocs.io/en/stable/library/security_warnings.html)
- [Bandit Documentation](https://bandit.readthedocs.io/)

## Support

Pour toute question ou problème :
1. Consultez la documentation complète
2. Vérifiez les logs du serveur
3. Consultez les exemples dans le code source

---

**Version** : 1.0.0  
**Dernière mise à jour** : 2024

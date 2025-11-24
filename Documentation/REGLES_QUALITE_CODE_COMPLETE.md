# Règles de Qualité de Code - Tous Langages ✅

## Vue d'ensemble

Le système dispose maintenant de **185 règles d'analyse de code** couvrant :
- ✅ Détection du code inutilisé (imports, variables, fonctions)
- ✅ Optimisation des performances
- ✅ Erreurs de syntaxe et de logique
- ✅ Qualité et style de code
- ✅ Support multi-langages (Python, JavaScript, PHP, HTML, CSS, Bash)

---

## 🐍 Python (14 règles)

### Code Inutilisé (3 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PY-UNUSED-001 | Unused Import | Info | Import non utilisé détecté |
| PY-UNUSED-002 | Unused Variable | Info | Variable déclarée mais jamais utilisée |
| PY-UNUSED-003 | Unused Function | Info | Fonction définie mais jamais appelée |

**Exemple :**
```python
# ❌ Mauvais
import os  # Import non utilisé
import sys

def unused_function():  # Fonction non utilisée
    pass

temp_var = 42  # Variable non utilisée
print("Hello")
```

```python
# ✅ Bon
import sys

print("Hello")
```

### Performance (3 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PY-PERF-001 | Inefficient Loop | Info | Boucle inefficace, utilisez une list comprehension |
| PY-PERF-002 | String Concatenation in Loop | Warning | Concaténation de chaînes dans une boucle (lent) |
| PY-PERF-003 | Global Variable in Loop | Info | Accès à une variable globale dans une boucle |

**Exemple :**
```python
# ❌ Mauvais - Lent
result = []
for i in range(1000):
    result.append(i * 2)

text = ""
for word in words:
    text += word + " "  # Très lent !
```

```python
# ✅ Bon - Rapide
result = [i * 2 for i in range(1000)]

text = " ".join(words)  # Beaucoup plus rapide !
```

### Style (2 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PY-STYLE-001 | Missing Docstring | Info | Docstring manquante pour fonction/classe |
| PY-STYLE-002 | Line Too Long | Info | Ligne trop longue (>120 caractères) |

### Erreurs (4 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PY-ERROR-001 | Bare Except | Warning | Clause except sans type d'exception |
| PY-ERROR-002 | Mutable Default Argument | Warning | Argument par défaut mutable (liste, dict) |
| PY-ERROR-003 | Comparison to None | Info | Comparaison à None avec == au lieu de is |
| PY-ERROR-004 | Comparison to True/False | Info | Comparaison explicite à True/False |

**Exemple :**
```python
# ❌ Mauvais
def process(items=[]):  # Mutable default !
    items.append(1)
    return items

try:
    risky_operation()
except:  # Bare except !
    pass

if value == None:  # Mauvaise comparaison !
    pass

if flag == True:  # Redondant !
    pass
```

```python
# ✅ Bon
def process(items=None):
    if items is None:
        items = []
    items.append(1)
    return items

try:
    risky_operation()
except ValueError as e:
    logger.error(f"Error: {e}")

if value is None:
    pass

if flag:  # Plus simple et pythonique
    pass
```

### Complexité (2 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PY-COMPLEX-001 | Too Many Arguments | Info | Fonction avec trop d'arguments (>5) |
| PY-COMPLEX-002 | Nested Loop Depth | Warning | Boucles imbriquées trop profondes |

---

## 📜 JavaScript (10 règles)

### Code Inutilisé (2 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| JS-UNUSED-001 | Unused Variable | Info | Variable déclarée mais jamais utilisée |
| JS-UNUSED-002 | Unused Function | Info | Fonction définie mais jamais appelée |

### Erreurs (4 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| JS-ERROR-001 | Use of var | Warning | Utilisation de 'var' au lieu de 'let' ou 'const' |
| JS-ERROR-002 | Missing Semicolon | Info | Point-virgule manquant |
| JS-ERROR-003 | Equality Operator | Warning | Utilisation de == au lieu de === |
| JS-ERROR-004 | Console.log in Production | Info | console.log présent dans le code |

**Exemple :**
```javascript
// ❌ Mauvais
var name = "John"  // var + pas de point-virgule
if (age == "18") {  // == au lieu de ===
    console.log("Adult")  // console.log en production
}
```

```javascript
// ✅ Bon
const name = "John";
if (age === 18) {
    logger.info("Adult");
}
```

### Performance (2 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| JS-PERF-001 | DOM Query in Loop | Warning | Requête DOM dans une boucle |
| JS-PERF-002 | Array Push in Loop | Info | Utilisation de push dans une boucle |

**Exemple :**
```javascript
// ❌ Mauvais - Lent
for (let i = 0; i < 1000; i++) {
    document.querySelector('.item').textContent = i;  // DOM query à chaque itération !
}
```

```javascript
// ✅ Bon - Rapide
const item = document.querySelector('.item');  // Une seule fois
for (let i = 0; i < 1000; i++) {
    item.textContent = i;
}
```

### Async (2 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| JS-ASYNC-001 | Missing Await | Warning | Fonction async sans await |
| JS-ASYNC-002 | Promise Not Handled | Warning | Promise sans .catch() ou try/catch |

---

## 🐘 PHP (6 règles)

### Code Inutilisé (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PHP-UNUSED-001 | Unused Variable | Info | Variable déclarée mais jamais utilisée |

### Erreurs (3 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PHP-ERROR-001 | Missing Semicolon | Error | Point-virgule manquant |
| PHP-ERROR-002 | Undefined Variable | Warning | Utilisation possible de variable non définie |
| PHP-ERROR-003 | SQL Injection Risk | Critical | Requête SQL avec concaténation |

**Exemple :**
```php
// ❌ Mauvais - Injection SQL !
$query = "SELECT * FROM users WHERE id = " . $_GET['id'];
mysqli_query($conn, $query);
```

```php
// ✅ Bon - Requête préparée
$stmt = $conn->prepare("SELECT * FROM users WHERE id = ?");
$stmt->bind_param("i", $_GET['id']);
$stmt->execute();
```

### Performance (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PHP-PERF-001 | Inefficient Array Search | Info | Utilisation de in_array dans une boucle |

### Style (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| PHP-STYLE-001 | Short PHP Tag | Warning | Utilisation de <? au lieu de <?php |

---

## 🌐 HTML (6 règles)

### Erreurs (4 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| HTML-ERROR-001 | Unclosed Tag | Error | Balise HTML non fermée |
| HTML-ERROR-002 | Missing Alt Attribute | Warning | Attribut alt manquant sur image |
| HTML-ERROR-003 | Inline Style | Info | Style inline détecté |
| HTML-ERROR-004 | Deprecated Tag | Warning | Balise HTML obsolète |

**Exemple :**
```html
<!-- ❌ Mauvais -->
<div>
    <img src="photo.jpg">  <!-- Pas d'alt ! -->
    <p style="color: red;">Text</p>  <!-- Style inline ! -->
    <font size="3">Old</font>  <!-- Balise obsolète ! -->
<!-- Div non fermée ! -->

<!-- ✅ Bon -->
<div>
    <img src="photo.jpg" alt="Description de la photo">
    <p class="text-red">Text</p>
</div>
```

### Accessibilité (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| HTML-ACCESS-001 | Missing Label for Input | Warning | Input sans label associé |

### SEO (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| HTML-SEO-001 | Missing Meta Description | Info | Meta description manquante |

---

## 🎨 CSS (6 règles)

### Code Inutilisé (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| CSS-UNUSED-001 | Unused CSS Rule | Info | Règle CSS potentiellement inutilisée |

### Erreurs (2 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| CSS-ERROR-001 | Missing Semicolon | Error | Point-virgule manquant |
| CSS-ERROR-002 | Invalid Color Value | Error | Valeur de couleur invalide |

### Performance (2 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| CSS-PERF-001 | Universal Selector | Info | Sélecteur universel (*) utilisé |
| CSS-PERF-002 | Too Many Font Imports | Info | Trop d'imports de polices |

**Exemple :**
```css
/* ❌ Mauvais - Lent */
* {
    margin: 0;
    padding: 0;
}

@import url('font1.css');
@import url('font2.css');
@import url('font3.css');
@import url('font4.css');  /* Trop de polices ! */
```

```css
/* ✅ Bon */
body, h1, h2, p {
    margin: 0;
    padding: 0;
}

@import url('fonts.css');  /* Une seule police ou famille */
```

### Style (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| CSS-STYLE-001 | Important Overuse | Warning | Utilisation excessive de !important |

---

## 🐚 Bash/Shell (5 règles)

### Erreurs (3 règles)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| BASH-ERROR-001 | Unquoted Variable | Warning | Variable non quotée |
| BASH-ERROR-002 | Missing Shebang | Warning | Shebang manquant |
| BASH-ERROR-003 | Command Not Checked | Warning | Code de retour de commande non vérifié |

**Exemple :**
```bash
# ❌ Mauvais
file=$1
rm $file  # Variable non quotée - dangereux !
cp source dest  # Pas de vérification d'erreur
```

```bash
# ✅ Bon
#!/bin/bash
file="$1"
rm "$file" || exit 1
cp source dest || { echo "Copy failed"; exit 1; }
```

### Performance (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| BASH-PERF-001 | Useless Cat | Info | Utilisation inutile de cat |

**Exemple :**
```bash
# ❌ Mauvais - Inutile
cat file.txt | grep "pattern"

# ✅ Bon - Plus efficace
grep "pattern" file.txt
```

### Style (1 règle)
| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| BASH-STYLE-001 | Deprecated Backticks | Info | Backticks obsolètes |

---

## 🔍 Général - Code Smells (5 règles)

| ID | Nom | Sévérité | Description |
|----|-----|----------|-------------|
| GEN-SMELL-001 | Magic Number | Info | Nombre magique détecté |
| GEN-SMELL-002 | Commented Code | Info | Code commenté détecté |
| GEN-SMELL-003 | TODO Comment | Info | Commentaire TODO détecté |
| GEN-SMELL-004 | FIXME Comment | Warning | Commentaire FIXME détecté |
| GEN-SMELL-005 | Duplicate Code | Info | Code dupliqué possible |

**Exemple :**
```python
# ❌ Mauvais
if age > 18:  # Nombre magique !
    pass

# def old_function():  # Code commenté !
#     pass

# TODO: Fix this later  # TODO non résolu
# FIXME: This is broken  # FIXME critique
```

```python
# ✅ Bon
ADULT_AGE = 18
if age > ADULT_AGE:
    pass

# Code supprimé (utilisez Git pour l'historique)
# Créez une issue pour les TODO/FIXME
```

---

## 📊 Statistiques Globales

### Répartition par Langage
| Langage | Nombre de Règles |
|---------|------------------|
| Python | 14 |
| JavaScript | 10 |
| PHP | 6 |
| HTML | 6 |
| CSS | 6 |
| Bash/Shell | 5 |
| Général (tous) | 5 |
| **TOTAL** | **52 nouvelles règles** |

### Répartition par Catégorie
| Catégorie | Nombre |
|-----------|--------|
| Code Inutilisé | 8 |
| Performance | 9 |
| Erreurs | 17 |
| Style | 7 |
| Complexité | 2 |
| Accessibilité | 1 |
| SEO | 1 |
| Code Smells | 5 |
| Async | 2 |

---

## 🚀 Bénéfices

### ✅ Optimisation des Performances
- Détection des boucles inefficaces
- Identification des requêtes DOM répétées
- Optimisation des concaténations de chaînes
- Réduction des imports inutiles

### ✅ Qualité du Code
- Code plus propre et maintenable
- Suppression du code mort
- Meilleure lisibilité
- Standards de codage respectés

### ✅ Prévention des Bugs
- Détection des erreurs de logique
- Identification des arguments mutables
- Vérification des comparaisons
- Gestion des erreurs améliorée

### ✅ Exécution Plus Rapide
- Code optimisé = moins de CPU
- Moins de mémoire utilisée
- Chargement plus rapide
- Meilleure expérience utilisateur

---

## 📝 Utilisation

### Import des Règles
```bash
python import_code_quality_rules.py
```

### Analyse d'un Fichier
L'analyseur détectera automatiquement :
- Les imports non utilisés → Suppression recommandée
- Les variables inutilisées → Nettoyage du code
- Les optimisations possibles → Amélioration des performances
- Les erreurs potentielles → Correction avant production

---

## 🎯 Prochaines Étapes

1. **Tester l'analyseur** avec les nouvelles règles
2. **Ajouter plus de langages** (TypeScript, Go, Rust, etc.)
3. **Créer des auto-fixes** pour certaines règles
4. **Intégrer avec CI/CD** pour validation automatique
5. **Générer des rapports** de qualité de code

---

## ✨ Conclusion

Le système dispose maintenant de **185 règles d'analyse** couvrant :
- ✅ 7 langages de programmation
- ✅ Détection du code inutilisé
- ✅ Optimisation des performances
- ✅ Prévention des erreurs
- ✅ Amélioration de la qualité

**Votre code sera plus propre, plus rapide et plus fiable !** 🚀

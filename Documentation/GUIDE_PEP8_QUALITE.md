# 🎯 Guide Complet - PEP8, Conventions et Qualité de Code

## ✅ Import Réussi!

**103 patterns d'analyse** dont **35 nouvelles règles** de conventions et qualité

## 📊 Règles Importées

### PEP 8 - Style Guide for Python Code (17 règles)

#### Naming Conventions (5 règles)
- **PEP8-N001**: Class Names (CapWords) - `class MyClass` ✅
- **PEP8-N002**: Function Names (snake_case) - `def my_function` ✅
- **PEP8-N003**: Constant Names (UPPER_CASE) - `MAX_SIZE = 100` ✅
- **PEP8-N004**: Module Names (lowercase) - `import mymodule` ✅
- **PEP8-N005**: Private Names (_leading_underscore) - `_private_method` ✅

#### Code Layout (4 règles)
- **PEP8-L001**: Line Too Long (79 chars max)
- **PEP8-L002**: Multiple Statements on One Line
- **PEP8-L003**: Trailing Whitespace
- **PEP8-L004**: Missing Blank Lines

#### Imports (3 règles)
- **PEP8-I001**: Multiple Imports on One Line
- **PEP8-I002**: Wildcard Import (`from module import *`)
- **PEP8-I003**: Import Order (stdlib, third-party, local)

#### Comments (2 règles)
- **PEP8-C001**: Inline Comment Spacing
- **PEP8-C002**: Block Comment Format

#### Whitespace (3 règles)
- **PEP8-W001**: Whitespace Before Punctuation
- **PEP8-W002**: Missing Whitespace After Comma
- **PEP8-W003**: Whitespace Around Operators

### PEP 257 - Docstring Conventions (3 règles)

- **PEP257-D001**: Missing Docstring
- **PEP257-D002**: One-line Docstring Format
- **PEP257-D003**: Multi-line Docstring Format

### Code Quality (12 règles)

#### Complexity (3 règles)
- **QUALITY-C001**: Too Many Arguments (>5)
- **QUALITY-C002**: Deep Nesting (>4 levels)
- **QUALITY-C003**: Long Function (>50 lines)

#### Readability (3 règles)
- **QUALITY-R001**: Magic Numbers
- **QUALITY-R002**: Single Letter Variable
- **QUALITY-R003**: Unclear Variable Name (tmp, temp, data)

#### Best Practices (4 règles)
- **QUALITY-B001**: Mutable Default Argument ⚠️ HIGH
- **QUALITY-B002**: Bare Except
- **QUALITY-B003**: Assert in Production
- **QUALITY-B004**: Global Statement

#### Performance (2 règles)
- **QUALITY-P001**: String Concatenation in Loop
- **QUALITY-P002**: List Comprehension vs Loop

### Google Python Style Guide (3 règles)

- **GOOGLE-001**: Line Length (80 chars)
- **GOOGLE-002**: TODO Format - `# TODO(username): description`
- **GOOGLE-003**: Type Hints Required

## 🎯 Filtres de Qualité

Les règles sont catégorisées par **qualité** et **précision**:

### Par Qualité

| Qualité | Description | Règles |
|---------|-------------|--------|
| **style** | Style de code (PEP8) | 20 |
| **documentation** | Docstrings et commentaires | 6 |
| **maintainability** | Maintenabilité du code | 8 |
| **correctness** | Correction du code | 3 |
| **performance** | Performance | 2 |

### Par Sévérité

| Sévérité | Description | Règles |
|----------|-------------|--------|
| **high** | Problèmes importants | 1 |
| **medium** | Problèmes modérés | 6 |
| **low** | Améliorations recommandées | 28 |

### Par Standard

| Standard | Description | Règles |
|----------|-------------|--------|
| **PEP8** | Python Enhancement Proposal 8 | 17 |
| **PEP257** | Docstring Conventions | 3 |
| **Google Style Guide** | Google Python Style Guide | 3 |
| **Best Practices** | Bonnes pratiques Python | 12 |

## 🎯 Exemples de Détection

### Naming Conventions (PEP8)

```python
# ❌ DÉTECTÉ - PEP8-N001
class my_class:  # Devrait être MyClass
    pass

# ✅ CORRECT
class MyClass:
    pass

# ❌ DÉTECTÉ - PEP8-N002
def MyFunction():  # Devrait être my_function
    pass

# ✅ CORRECT
def my_function():
    pass

# ❌ DÉTECTÉ - PEP8-N003
max_size = 100  # Constante devrait être MAX_SIZE

# ✅ CORRECT
MAX_SIZE = 100
```

### Code Layout (PEP8)

```python
# ❌ DÉTECTÉ - PEP8-L001
very_long_variable_name = some_function_with_many_parameters(param1, param2, param3, param4, param5)  # >79 chars

# ✅ CORRECT
very_long_variable_name = some_function_with_many_parameters(
    param1, param2, param3, param4, param5
)

# ❌ DÉTECTÉ - PEP8-L002
x = 1; y = 2; z = 3  # Plusieurs instructions sur une ligne

# ✅ CORRECT
x = 1
y = 2
z = 3
```

### Imports (PEP8)

```python
# ❌ DÉTECTÉ - PEP8-I001
import os, sys  # Imports multiples

# ✅ CORRECT
import os
import sys

# ❌ DÉTECTÉ - PEP8-I002
from module import *  # Wildcard import

# ✅ CORRECT
from module import specific_function, SpecificClass
```

### Docstrings (PEP257)

```python
# ❌ DÉTECTÉ - PEP257-D001
def my_function(x, y):  # Pas de docstring
    return x + y

# ✅ CORRECT
def my_function(x, y):
    """Additionne deux nombres."""
    return x + y

# ✅ CORRECT (multi-lignes)
def complex_function(x, y):
    """
    Effectue une opération complexe.
    
    Args:
        x: Premier paramètre
        y: Deuxième paramètre
        
    Returns:
        Le résultat de l'opération
    """
    return x + y
```

### Quality - Complexity

```python
# ❌ DÉTECTÉ - QUALITY-C001
def function_with_many_args(a, b, c, d, e, f, g):  # >5 arguments
    pass

# ✅ CORRECT
def function_with_config(config):
    # Utilise un objet de configuration
    pass

# ❌ DÉTECTÉ - QUALITY-C002
if condition1:
    if condition2:
        if condition3:
            if condition4:
                if condition5:  # Trop d'imbrication
                    do_something()

# ✅ CORRECT
if not condition1:
    return
if not condition2:
    return
# ... early returns pour réduire l'imbrication
```

### Quality - Readability

```python
# ❌ DÉTECTÉ - QUALITY-R001
if age > 18:  # 18 est un nombre magique
    pass

# ✅ CORRECT
LEGAL_AGE = 18
if age > LEGAL_AGE:
    pass

# ❌ DÉTECTÉ - QUALITY-R002
x = 10  # Variable d'une lettre

# ✅ CORRECT
user_count = 10

# ❌ DÉTECTÉ - QUALITY-R003
tmp = get_data()  # Nom peu clair

# ✅ CORRECT
user_data = get_data()
```

### Quality - Best Practices

```python
# ❌ DÉTECTÉ - QUALITY-B001 (HIGH)
def append_to_list(item, my_list=[]):  # Mutable default!
    my_list.append(item)
    return my_list

# ✅ CORRECT
def append_to_list(item, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list

# ❌ DÉTECTÉ - QUALITY-B002
try:
    risky_operation()
except:  # Bare except
    pass

# ✅ CORRECT
try:
    risky_operation()
except ValueError as e:
    handle_error(e)

# ❌ DÉTECTÉ - QUALITY-B004
global counter  # Variable globale
counter += 1

# ✅ CORRECT
class Counter:
    def __init__(self):
        self.value = 0
    
    def increment(self):
        self.value += 1
```

### Quality - Performance

```python
# ❌ DÉTECTÉ - QUALITY-P001
result = ""
for item in items:
    result += str(item)  # Concaténation dans une boucle

# ✅ CORRECT
result = "".join(str(item) for item in items)

# ❌ DÉTECTÉ - QUALITY-P002
result = []
for item in items:
    result.append(item * 2)

# ✅ CORRECT
result = [item * 2 for item in items]
```

### Google Style Guide

```python
# ❌ DÉTECTÉ - GOOGLE-002
# TODO: Fix this  # Format incorrect

# ✅ CORRECT
# TODO(username): Fix this bug by implementing proper validation

# ❌ DÉTECTÉ - GOOGLE-003
def calculate(x, y):  # Pas de type hints
    return x + y

# ✅ CORRECT
def calculate(x: int, y: int) -> int:
    return x + y
```

## 🔍 Utilisation des Filtres

### Filtrer par Qualité

```python
# Dans l'interface ou l'API
filters = {
    "quality": "style"  # style, documentation, maintainability, correctness, performance
}
```

### Filtrer par Standard

```python
filters = {
    "standard": "PEP8"  # PEP8, PEP257, Google Style Guide, Best Practices
}
```

### Filtrer par Sévérité

```python
filters = {
    "severity": "high"  # high, medium, low
}
```

### Filtrer par Catégorie

```python
filters = {
    "category": "naming"  # naming, layout, imports, comments, whitespace, etc.
}
```

## 📊 Statistiques

### Total: 103 patterns d'analyse

| Catégorie | Patterns |
|-----------|----------|
| Naming | 5 |
| Layout | 4 |
| Imports | 3 |
| Comments | 2 |
| Whitespace | 3 |
| Documentation | 3 |
| Complexity | 3 |
| Readability | 3 |
| Best Practices | 4 |
| Performance | 2 |
| Typing | 1 |
| **Autres** | 70 |

## 🚀 Utilisation

### Interface Web

1. Ouvrez un fichier Python
2. L'analyse détecte automatiquement les problèmes
3. Filtrez par qualité, standard ou sévérité
4. Corrigez selon les recommandations

### Script CLI

```bash
# Analyser avec filtres
python security_checker.py --quality style mon_fichier.py
python security_checker.py --standard PEP8 ./src
```

## 🎉 Résultat

Vous disposez maintenant de:

✅ **103 patterns d'analyse** (68 + 35 nouveaux)
✅ **17 règles PEP8** (conventions Python officielles)
✅ **3 règles PEP257** (docstrings)
✅ **12 règles de qualité** (complexité, lisibilité, performance)
✅ **3 règles Google** (style guide Google)
✅ **Filtres de qualité** (style, documentation, maintainability, etc.)
✅ **Filtres de précision** (high, medium, low)

Votre code respecte maintenant les standards Python! 🐍

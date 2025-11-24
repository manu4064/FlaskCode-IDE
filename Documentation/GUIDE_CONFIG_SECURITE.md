# ⚙️ Guide - Configuration de Sécurité Liée aux Éditeurs

## ✅ Système de Configuration Créé

Les paramètres de sécurité globaux sont maintenant liés aux analyses de code dans les éditeurs!

## 🎯 Fonctionnalités

### Configuration Globale
- ✅ Niveau de sécurité (Bas, Moyen, Élevé, Paranoïaque)
- ✅ Fréquence d'analyse (Manuel, Sauvegarde, Horaire, Quotidien)
- ✅ Notifications par sévérité
- ✅ Blocage de sauvegarde sur vulnérabilités
- ✅ Filtres par catégorie
- ✅ Filtres par standard
- ✅ Filtres par qualité

### Intégration Éditeurs
- ✅ Analyse automatique selon la fréquence
- ✅ Affichage filtré selon la configuration
- ✅ Blocage de sauvegarde si configuré
- ✅ Notifications selon les préférences

## ⚙️ Paramètres Disponibles

### Niveau de Sécurité

| Niveau | Description | Règles Actives |
|--------|-------------|----------------|
| **Bas** | Avertissements uniquement | Critiques seulement |
| **Moyen** | Recommandé | Critiques + Élevées |
| **Élevé** | Strict | Critiques + Élevées + Moyennes |
| **Paranoïaque** | Maximum | Toutes les règles |

### Fréquence d'Analyse

| Fréquence | Description | Utilisation |
|-----------|-------------|-------------|
| **Manuel** | Sur demande uniquement | Développement rapide |
| **Sauvegarde** | À chaque sauvegarde | Recommandé |
| **Horaire** | Toutes les heures | Projets longs |
| **Quotidien** | Une fois par jour | Maintenance |

### Filtres de Sévérité

```json
{
  "severity_filters": {
    "critical": {
      "show_in_editor": true,
      "show_in_analysis": true,
      "block_save": true
    },
    "high": {
      "show_in_editor": true,
      "show_in_analysis": true,
      "block_save": false
    },
    "medium": {
      "show_in_editor": true,
      "show_in_analysis": true,
      "block_save": false
    },
    "low": {
      "show_in_editor": false,
      "show_in_analysis": true,
      "block_save": false
    }
  }
}
```

### Filtres de Catégories

Activez/désactivez par catégorie:
- `injection` - SQL, XSS, Command Injection
- `authentication` - Mots de passe, sessions
- `cryptography` - Chiffrement, hashing
- `data_protection` - Données sensibles, PCI DSS
- `authorization` - Contrôle d'accès
- `import` - Imports manquants, modules inexistants
- `type` - Erreurs de type, None operations
- `syntax` - Erreurs de syntaxe
- `variable` - Variables non définies
- `function` - Erreurs de fonction
- `loop` - Boucles infinies

### Filtres de Standards

Activez/désactivez par standard:
- `PEP8` - Style Guide Python
- `PEP257` - Docstring Conventions
- `Google Style Guide` - Google Python Style
- `OWASP` - OWASP Top 10
- `CWE` - Common Weakness Enumeration
- `CERT` - CERT Secure Coding
- `PCI DSS` - Payment Card Industry
- `SANS` - SANS Top 25

### Filtres de Qualité

Activez/désactivez par type de qualité:
- `style` - Style de code
- `documentation` - Docstrings et commentaires
- `maintainability` - Maintenabilité
- `correctness` - Correction du code
- `performance` - Performance
- `security` - Sécurité

## 🚀 Utilisation

### Interface Web

1. **Accéder à la Configuration**
   - Ouvrez: `http://localhost:5001`
   - Menu: "Gestionnaire de Sécurité"
   - Onglet: "Configuration Sécurité"

2. **Configurer les Paramètres**
   - Choisissez le niveau de sécurité
   - Configurez la fréquence d'analyse
   - Activez/désactivez les notifications
   - Configurez le blocage de sauvegarde
   - Cliquez sur "Sauvegarder"

3. **Effet Immédiat**
   - Les éditeurs utilisent la nouvelle configuration
   - Les analyses sont filtrées automatiquement
   - Les notifications suivent les préférences

### Configuration Manuelle

Éditez `flaskcode/security_config.json`:

```json
{
  "security_level": "high",
  "scan_frequency": "on_save",
  "notify_critical": true,
  "notify_high": true,
  "notify_medium": false,
  "block_on_critical": true,
  "block_on_high": false,
  "enabled_categories": [
    "injection",
    "authentication",
    "cryptography",
    "import",
    "type"
  ],
  "standards": {
    "OWASP": true,
    "CWE": true,
    "PCI DSS": true,
    "PEP8": false
  }
}
```

## 🎯 Scénarios d'Utilisation

### Scénario 1: Développement Rapide

**Configuration:**
- Niveau: Bas
- Fréquence: Manuel
- Afficher: Critiques seulement
- Bloquer: Non

**Résultat:**
- Analyse sur demande uniquement
- Seules les vulnérabilités critiques sont affichées
- Pas de blocage de sauvegarde
- Développement rapide sans interruption

### Scénario 2: Production (Recommandé)

**Configuration:**
- Niveau: Élevé
- Fréquence: Sauvegarde
- Afficher: Critiques + Élevées + Moyennes
- Bloquer: Critiques

**Résultat:**
- Analyse à chaque sauvegarde
- Toutes les vulnérabilités importantes affichées
- Blocage si vulnérabilités critiques
- Code sécurisé garanti

### Scénario 3: Conformité PCI DSS

**Configuration:**
- Niveau: Paranoïaque
- Fréquence: Sauvegarde
- Standards: PCI DSS uniquement
- Bloquer: Critiques + Élevées

**Résultat:**
- Analyse stricte PCI DSS
- Toutes les règles PCI DSS actives
- Blocage sur critiques et élevées
- Conformité garantie

### Scénario 4: Qualité de Code

**Configuration:**
- Niveau: Moyen
- Standards: PEP8 + PEP257
- Qualité: Style + Documentation
- Bloquer: Non

**Résultat:**
- Focus sur la qualité et les conventions
- Pas de blocage
- Code propre et bien documenté

## 📊 Comportement par Niveau

### Niveau Bas
```
Règles actives: 18 (critiques seulement)
Affichage: Critiques
Blocage: Non
Notifications: Critiques
```

### Niveau Moyen (Recommandé)
```
Règles actives: 53 (critiques + élevées)
Affichage: Critiques + Élevées
Blocage: Critiques
Notifications: Critiques + Élevées
```

### Niveau Élevé
```
Règles actives: 93 (critiques + élevées + moyennes)
Affichage: Critiques + Élevées + Moyennes
Blocage: Critiques
Notifications: Critiques + Élevées + Moyennes
```

### Niveau Paranoïaque
```
Règles actives: 133 (toutes)
Affichage: Toutes
Blocage: Critiques + Élevées
Notifications: Toutes
```

## 🔒 Blocage de Sauvegarde

### Quand le Blocage est Activé

Si `block_on_critical: true` et des vulnérabilités critiques sont détectées:

```
⚠️ SAUVEGARDE BLOQUÉE

Vulnérabilités critiques détectées:
  🔴 SQL Injection (Ligne 15)
  🔴 Hardcoded Password (Ligne 5)

Corrigez ces vulnérabilités avant de sauvegarder.

[Annuler] [Forcer la Sauvegarde]
```

### Configuration du Blocage

```json
{
  "block_on_critical": true,  // Bloquer sur critiques
  "block_on_high": false      // Ne pas bloquer sur élevées
}
```

## 🎨 Affichage dans l'Éditeur

### Selon la Configuration

**Configuration: Afficher Critiques + Élevées**
```python
# Ligne 5
password = "admin123"  # 🟠 ÉLEVÉ - Affiché

# Ligne 10
cursor.execute("SELECT * FROM users WHERE id = " + user_id)  # 🔴 CRITIQUE - Affiché

# Ligne 15
x = 1; y = 2  # 🟢 BAS - Masqué (selon config)
```

## 📈 Statistiques Filtrées

L'API retourne les statistiques filtrées:

```json
{
  "success": true,
  "issues": [...],
  "stats": {
    "critical": 2,
    "high": 3,
    "medium": 0,
    "low": 0,
    "total": 5
  },
  "config": {
    "security_level": "medium",
    "block_save": true,
    "block_reason": "Vulnérabilités critiques détectées",
    "rules_checked": 53,
    "rules_total": 133
  }
}
```

## 🎉 Résultat

**Les paramètres de sécurité sont maintenant liés aux éditeurs!**

✅ **Configuration centralisée**
- Un seul endroit pour configurer
- S'applique à tous les éditeurs

✅ **Filtrage intelligent**
- Par sévérité, catégorie, standard, qualité
- Affichage adapté au niveau de sécurité

✅ **Blocage configurable**
- Empêche la sauvegarde si vulnérabilités critiques
- Protège le code en production

✅ **Notifications personnalisées**
- Selon les préférences
- Évite le bruit inutile

✅ **Flexibilité**
- Adapté au contexte (dev rapide vs production)
- Changement de configuration en temps réel

Votre environnement de développement est maintenant intelligent et adaptatif! 🛡️

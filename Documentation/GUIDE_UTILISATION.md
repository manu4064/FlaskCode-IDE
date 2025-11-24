# 📖 Guide d'Utilisation - Preview & Contrôles d'Application

## 🎯 Vue d'Ensemble

L'éditeur dispose maintenant d'un système complet de contrôle et de visualisation d'application intégré.

---

## 🚀 Démarrage Rapide

### Étape 1 : Démarrer l'Application

1. Ouvrez votre projet dans l'éditeur
2. Cliquez sur le bouton **[▶️ Run]** dans le header
3. Attendez le message "Démarrage..."

**Résultat :**
- ✅ L'application démarre sur un port disponible
- ✅ Le lien apparaît dans le header : `🔗 http://localhost:5000`
- ✅ Le bouton **[⏹️ Stop]** remplace **[▶️ Run]**
- ✅ Le bouton **[👁️ Preview]** devient visible
- ✅ Le panneau Preview s'ouvre automatiquement

---

### Étape 2 : Visualiser l'Application

**Option A : Dans l'Éditeur (Preview)**
- Le panneau Preview s'ouvre automatiquement à droite
- Vous voyez votre application dans une iframe
- Largeur : 50% de l'écran

**Option B : Nouvel Onglet**
- Cliquez sur le lien dans le header : `🔗 http://localhost:5000`
- Ou cliquez sur **[Ouvrir]** dans le panneau Preview
- L'application s'ouvre dans un nouvel onglet du navigateur

---

### Étape 3 : Travailler avec Preview et Terminal

#### Basculer entre Preview et Terminal :

**Pour ouvrir le Terminal :**
```
Cliquez sur [💻 Terminal] → Le panneau s'ouvre avec l'onglet Terminal actif
```

**Pour ouvrir le Preview :**
```
Cliquez sur [👁️ Preview] → Le panneau s'ouvre avec l'onglet Preview actif
```

**Pour basculer entre les deux :**
```
Cliquez sur les onglets [Terminal] ou [Preview] en haut du panneau
```

#### Actions disponibles :

**Dans Terminal :**
- 🧹 **Clear** : Effacer l'historique
- ❌ **Fermer** : Fermer le panneau

**Dans Preview :**
- 🔄 **Refresh** : Recharger l'application
- 🔗 **Ouvrir** : Ouvrir dans nouvel onglet
- ❌ **Fermer** : Fermer le panneau

---

### Étape 4 : Modifier et Tester

1. **Modifiez votre code** dans l'éditeur
2. **Sauvegardez** avec **[💾 Save]**
3. **Rafraîchissez** le Preview avec le bouton **[🔄 Refresh]**
4. **Voyez les changements** immédiatement dans l'iframe

**Workflow Rapide :**
```
Modifier → Sauvegarder → Rafraîchir → Voir le résultat
   ↓          ↓            ↓              ↓
 Éditeur    [Save]     [Refresh]      Preview
```

---

### Étape 5 : Arrêter l'Application

1. Cliquez sur **[⏹️ Stop]** dans le header
2. Attendez le message "Arrêt..."

**Résultat :**
- ✅ L'application s'arrête
- ✅ Le lien disparaît du header
- ✅ Le bouton **[▶️ Run]** réapparaît
- ✅ Le bouton **[👁️ Preview]** se cache
- ✅ Le panneau Preview se ferme automatiquement

---

## 🎨 Interface Détaillée

### Header de l'Éditeur

```
┌─────────────────────────────────────────────────────────────────────┐
│ [fichier.py] 🔗 http://localhost:5000                               │
│                                                                      │
│ [💾 Save] [🔄 Reload] [▶️ Run] [⬇️ Export] [🗺️ Map]                │
│ [💻 Terminal] [👁️ Preview] [⚠️ Erreurs] [🛡️ Sécurité]              │
└─────────────────────────────────────────────────────────────────────┘
```

### Panneau Latéral (50% de l'écran)

```
┌─────────────────────────────────────────┐
│ [Terminal] [Preview]          [🔄][🔗][❌] │
├─────────────────────────────────────────┤
│                                         │
│                                         │
│         Contenu de l'onglet actif       │
│                                         │
│                                         │
└─────────────────────────────────────────┘
```

---

## 🔧 Fonctionnalités Avancées

### 1. Toggle Minimap

**Utilisation :**
```
Cliquez sur [🗺️ Map] → Active/désactive la minimap de Monaco Editor
```

**États :**
- ✅ Activée : Minimap visible à droite de l'éditeur
- ❌ Désactivée : Plus de minimap, plus d'espace pour le code

**Notification :**
```
"Minimap activée" ou "Minimap désactivée"
```

---

### 2. Export d'Application

**Utilisation :**
```
Cliquez sur [⬇️ Export] → Télécharge l'application en ZIP
```

**Contenu du ZIP :**
- Tous les fichiers du projet
- Configuration
- Dépendances (requirements.txt)

---

### 3. Notifications

Les notifications apparaissent en haut à droite :

**Types :**
- 🟢 **Succès** : Vert (Application démarrée, etc.)
- 🔴 **Erreur** : Rouge (Échec du démarrage, etc.)
- 🔵 **Info** : Bleu (Export en cours, etc.)
- 🟡 **Warning** : Jaune (Avertissements)

**Durée :**
- Succès/Info : 3 secondes
- Erreur : 5 secondes

---

## 💡 Astuces & Conseils

### 1. Développement Rapide
```
1. Ouvrez Preview et Terminal côte à côte
2. Modifiez le code
3. Sauvegardez
4. Rafraîchissez le Preview
5. Vérifiez les logs dans Terminal
```

### 2. Débogage
```
1. Ouvrez le Terminal
2. Lancez l'application avec [Run]
3. Basculez sur l'onglet Terminal
4. Voyez les logs en temps réel
5. Basculez sur Preview pour tester
```

### 3. Test Multi-Écrans
```
1. Ouvrez Preview dans l'éditeur
2. Cliquez sur [Ouvrir] pour nouvel onglet
3. Testez sur deux écrans simultanément
```

### 4. Workflow Optimal
```
Écran Principal : Éditeur (50%) + Preview (50%)
Écran Secondaire : Documentation, navigateur, etc.
```

---

## 🎯 Raccourcis Visuels

### État : Application Arrêtée
```
Header : [▶️ Run] [⬇️ Export] [🗺️ Map] [💻 Terminal] [⚠️ Erreurs]
Lien   : ❌ Pas de lien
Preview: ❌ Bouton caché
```

### État : Application en Cours
```
Header : [⏹️ Stop] [⬇️ Export] [🗺️ Map] [💻 Terminal] [👁️ Preview]
Lien   : ✅ 🔗 http://localhost:5000
Preview: ✅ Bouton visible + Panneau ouvert
```

---

## ❓ FAQ

**Q : Le Preview ne se charge pas ?**
```
R : Vérifiez que l'application est bien démarrée (lien visible dans header)
   Cliquez sur [Refresh] pour recharger
```

**Q : Comment fermer le panneau ?**
```
R : Cliquez sur le bouton [❌] en haut à droite du panneau
   Ou cliquez à nouveau sur [Terminal] ou [Preview]
```

**Q : La minimap ne s'affiche pas ?**
```
R : Cliquez sur [Map] pour l'activer
   Vérifiez qu'un fichier est ouvert dans l'éditeur
```

**Q : Comment voir les logs de l'application ?**
```
R : Ouvrez le Terminal avec [💻 Terminal]
   Les logs s'affichent en temps réel
```

---

## 🎊 Profitez de votre Nouvel Éditeur !

Vous avez maintenant un environnement de développement complet et intégré.

**Bon codage ! 🚀**

# ✅ Test de la Simplification - 3 Minutes

## 🧪 Tests à Effectuer

### 1. Test du Terminal
```
1. Cliquer sur [💻 Terminal]
   ✅ Le terminal s'ouvre à droite (40%)
   ✅ Fond noir avec bordure verte
   ✅ L'éditeur se redimensionne

2. Cliquer à nouveau sur [💻 Terminal]
   ✅ Le terminal se ferme
   ✅ L'éditeur reprend toute la largeur
```

---

### 2. Test du Preview
```
1. Démarrer l'application avec [Run]
2. Cliquer sur [👁️ Preview]
   ✅ Le preview s'ouvre à droite (50%)
   ✅ Header blanc avec bordure bleue
   ✅ URL visible : http://localhost:5000
   ✅ Loading indicator apparaît
   ✅ Application se charge dans l'iframe
   ✅ Loading disparaît après chargement

3. Cliquer à nouveau sur [👁️ Preview]
   ✅ Le preview se ferme
   ✅ L'éditeur reprend toute la largeur
```

---

### 3. Test du Basculement
```
1. Ouvrir le Terminal
   ✅ Terminal visible

2. Cliquer sur [Preview]
   ✅ Terminal se ferme automatiquement
   ✅ Preview s'ouvre

3. Cliquer sur [Terminal]
   ✅ Preview se ferme automatiquement
   ✅ Terminal s'ouvre

Résultat : Un seul panneau à la fois ✅
```

---

### 4. Test des Boutons du Preview
```
1. Ouvrir le Preview
2. Modifier du code et sauvegarder
3. Cliquer sur [🔄 Refresh]
   ✅ Loading apparaît
   ✅ Preview se recharge
   ✅ Changements visibles

4. Cliquer sur [↗ Ouvrir]
   ✅ Application s'ouvre dans nouvel onglet

5. Cliquer sur [X]
   ✅ Preview se ferme
```

---

### 5. Test Visuel du Preview
```
Vérifier :
✅ Header blanc avec fond propre
✅ URL affichée en gris dans une box
✅ Bordure bleue (#3b82f6) à gauche
✅ Ombre portée visible
✅ Boutons colorés (bleu et cyan)
✅ Loading centré avec spinner
✅ Iframe prend toute la hauteur
```

---

### 6. Test du Redimensionnement
```
1. Ouvrir le Terminal
   ✅ Éditeur : 60%, Terminal : 40%
   ✅ Monaco Editor se redimensionne correctement

2. Ouvrir le Preview
   ✅ Éditeur : 50%, Preview : 50%
   ✅ Monaco Editor se redimensionne correctement

3. Fermer le panneau
   ✅ Éditeur : 100%
   ✅ Monaco Editor se redimensionne correctement
```

---

## 📊 Checklist Complète

- [ ] Terminal s'ouvre/ferme correctement
- [ ] Preview s'ouvre/ferme correctement
- [ ] Un seul panneau à la fois
- [ ] URL visible dans le preview
- [ ] Loading indicator fonctionne
- [ ] Boutons Refresh/Ouvrir fonctionnent
- [ ] Design moderne et propre
- [ ] Redimensionnement fluide
- [ ] Pas d'onglets visibles
- [ ] Couleurs distinctives (vert/bleu)

---

## 🎯 Résultat Attendu

### Interface Simplifiée
```
✅ Pas d'onglets
✅ Deux boutons clairs : [Terminal] [Preview]
✅ Un panneau à la fois
✅ Comportement prévisible
```

### Preview Amélioré
```
✅ URL visible
✅ Loading élégant
✅ Design moderne
✅ Boutons colorés
```

---

## 🐛 Si Problème

### Preview ne s'ouvre pas
```
1. Vérifier que l'application est démarrée
2. Vérifier la console (F12)
3. Vider le cache (Ctrl + Shift + R)
```

### URL non visible
```
1. Vérifier que appUrl est défini
2. Vérifier l'élément #preview-url-display
3. Recharger la page
```

### Loading ne disparaît pas
```
1. Vérifier que l'iframe charge correctement
2. Vérifier l'événement 'load' de l'iframe
3. Rafraîchir le preview
```

---

## ✨ Validation Finale

Si tous les tests passent :
```
🟢 SIMPLIFICATION RÉUSSIE !

Interface plus simple ✅
Preview amélioré ✅
Workflow fluide ✅
Design moderne ✅
```

**Prêt à coder ! 🚀**

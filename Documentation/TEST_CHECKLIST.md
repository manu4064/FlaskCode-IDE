# ✅ Checklist de Test - Preview & Contrôles

## 🧪 Tests à Effectuer

### 1. Test du Lien d'Application

- [ ] Ouvrir l'éditeur
- [ ] Vérifier que le lien n'est PAS visible au départ
- [ ] Cliquer sur [Run]
- [ ] ✅ Le lien apparaît : `🔗 http://localhost:XXXX`
- [ ] Cliquer sur le lien
- [ ] ✅ L'application s'ouvre dans un nouvel onglet
- [ ] Cliquer sur [Stop]
- [ ] ✅ Le lien disparaît

**Résultat attendu :** Le lien apparaît/disparaît correctement

---

### 2. Test du Bouton Preview

- [ ] Application arrêtée
- [ ] ✅ Bouton [Preview] est caché
- [ ] Cliquer sur [Run]
- [ ] ✅ Bouton [Preview] devient visible
- [ ] Cliquer sur [Preview]
- [ ] ✅ Le panneau s'ouvre avec l'onglet Preview actif
- [ ] ✅ L'iframe affiche l'application
- [ ] Cliquer sur [Stop]
- [ ] ✅ Bouton [Preview] se cache
- [ ] ✅ Le panneau se ferme

**Résultat attendu :** Le bouton et le panneau se comportent correctement

---

### 3. Test du Panneau Latéral

- [ ] Cliquer sur [Terminal]
- [ ] ✅ Le panneau s'ouvre à droite (50% de largeur)
- [ ] ✅ L'onglet Terminal est actif
- [ ] ✅ L'éditeur se redimensionne automatiquement
- [ ] Démarrer l'application avec [Run]
- [ ] Cliquer sur [Preview]
- [ ] ✅ Le panneau bascule sur l'onglet Preview
- [ ] ✅ L'iframe charge l'application
- [ ] Cliquer sur l'onglet [Terminal]
- [ ] ✅ Bascule vers Terminal sans fermer le panneau
- [ ] Cliquer sur [❌] (fermer)
- [ ] ✅ Le panneau se ferme
- [ ] ✅ L'éditeur reprend toute la largeur

**Résultat attendu :** Le panneau s'ouvre/ferme et bascule correctement

---

### 4. Test du Toggle Minimap

- [ ] Ouvrir un fichier dans l'éditeur
- [ ] Vérifier que la minimap n'est PAS visible
- [ ] Cliquer sur [Map]
- [ ] ✅ Notification : "Minimap activée"
- [ ] ✅ La minimap apparaît à droite de l'éditeur
- [ ] Cliquer à nouveau sur [Map]
- [ ] ✅ Notification : "Minimap désactivée"
- [ ] ✅ La minimap disparaît

**Résultat attendu :** La minimap s'active/désactive correctement

---

### 5. Test des Boutons Run/Stop

- [ ] Cliquer sur [Run]
- [ ] ✅ Bouton affiche "Démarrage..."
- [ ] ✅ Notification : "Application démarrée sur http://..."
- [ ] ✅ Bouton [Run] se cache
- [ ] ✅ Bouton [Stop] apparaît
- [ ] ✅ Le panneau Preview s'ouvre automatiquement
- [ ] Cliquer sur [Stop]
- [ ] ✅ Bouton affiche "Arrêt..."
- [ ] ✅ Notification : "Application arrêtée"
- [ ] ✅ Bouton [Stop] se cache
- [ ] ✅ Bouton [Run] réapparaît

**Résultat attendu :** Les boutons basculent correctement

---

### 6. Test du Bouton Export

- [ ] Cliquer sur [Export]
- [ ] ✅ Bouton affiche "Export..."
- [ ] ✅ Notification : "Export en cours de téléchargement..."
- [ ] ✅ Le fichier ZIP se télécharge
- [ ] ✅ Le bouton revient à "Export"

**Résultat attendu :** L'export fonctionne correctement

---

### 7. Test du Preview - Boutons de Contrôle

- [ ] Démarrer l'application
- [ ] Ouvrir le panneau Preview
- [ ] Modifier le code de l'application
- [ ] Sauvegarder avec [Save]
- [ ] Cliquer sur [🔄 Refresh] dans le Preview
- [ ] ✅ L'iframe se recharge
- [ ] ✅ Les modifications sont visibles
- [ ] Cliquer sur [🔗 Ouvrir]
- [ ] ✅ L'application s'ouvre dans un nouvel onglet
- [ ] Cliquer sur [❌ Fermer]
- [ ] ✅ Le panneau se ferme

**Résultat attendu :** Tous les boutons du Preview fonctionnent

---

### 8. Test des Notifications

- [ ] Effectuer différentes actions
- [ ] ✅ Notifications apparaissent en haut à droite
- [ ] ✅ Couleurs correctes :
  - Vert pour succès
  - Rouge pour erreur
  - Bleu pour info
- [ ] ✅ Icônes appropriées
- [ ] ✅ Disparition automatique après 3-5 secondes
- [ ] ✅ Animation slideInRight

**Résultat attendu :** Les notifications s'affichent correctement

---

### 9. Test du Redimensionnement

- [ ] Ouvrir un fichier
- [ ] Vérifier que l'éditeur prend toute la largeur
- [ ] Ouvrir le panneau Terminal
- [ ] ✅ Éditeur : 50%, Panneau : 50%
- [ ] ✅ L'éditeur Monaco se redimensionne correctement
- [ ] ✅ Pas de scrollbar horizontale
- [ ] Fermer le panneau
- [ ] ✅ L'éditeur reprend 100% de la largeur
- [ ] ✅ Redimensionnement fluide (0.3s)

**Résultat attendu :** Le redimensionnement est fluide et correct

---

### 10. Test du Workflow Complet

- [ ] Ouvrir un fichier Python
- [ ] Cliquer sur [Run]
- [ ] ✅ Application démarre
- [ ] ✅ Lien apparaît
- [ ] ✅ Preview s'ouvre automatiquement
- [ ] ✅ Application visible dans iframe
- [ ] Basculer sur [Terminal]
- [ ] ✅ Voir les logs de l'application
- [ ] Modifier le code
- [ ] Sauvegarder
- [ ] Basculer sur [Preview]
- [ ] Cliquer sur [Refresh]
- [ ] ✅ Voir les modifications
- [ ] Cliquer sur [Stop]
- [ ] ✅ Tout se ferme proprement

**Résultat attendu :** Le workflow complet fonctionne parfaitement

---

## 📊 Résumé des Tests

```
Total de tests : 10 catégories
Points de contrôle : ~50 vérifications
Temps estimé : 10-15 minutes
```

---

## ✅ Validation Finale

Une fois tous les tests passés :

- [ ] ✅ Lien d'application fonctionne
- [ ] ✅ Bouton Preview fonctionne
- [ ] ✅ Panneau latéral fonctionne
- [ ] ✅ Toggle Minimap fonctionne
- [ ] ✅ Boutons Run/Stop fonctionnent
- [ ] ✅ Bouton Export fonctionne
- [ ] ✅ Contrôles Preview fonctionnent
- [ ] ✅ Notifications fonctionnent
- [ ] ✅ Redimensionnement fonctionne
- [ ] ✅ Workflow complet fonctionne

---

## 🎯 Critères de Réussite

**PASS** si :
- Tous les tests passent
- Aucune erreur JavaScript dans la console
- Interface fluide et responsive
- Pas de bugs visuels

**FAIL** si :
- Un test échoue
- Erreurs JavaScript
- Interface cassée
- Bugs de redimensionnement

---

## 🐛 En Cas de Problème

### Erreur : "appName is not defined"
```
Solution : Vérifier que flaskcode.config.set('appName', '{{ app_name }}') est bien exécuté
```

### Erreur : "Cannot read property 'editor' of undefined"
```
Solution : Vérifier que flaskcode.editorWidget est initialisé avant d'utiliser la minimap
```

### Preview ne se charge pas
```
Solution : Vérifier que l'URL de l'application est correcte et accessible
```

### Panneau ne se redimensionne pas
```
Solution : Vérifier les styles CSS et les transitions
```

---

## 📝 Notes de Test

Espace pour noter les observations :

```
Date : _______________
Testeur : _______________

Observations :
_________________________________
_________________________________
_________________________________

Bugs trouvés :
_________________________________
_________________________________
_________________________________

Améliorations suggérées :
_________________________________
_________________________________
_________________________________
```

---

## ✨ Bon Test ! 🧪

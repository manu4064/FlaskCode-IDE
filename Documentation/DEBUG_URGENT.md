# 🔧 Debug Urgent - Terminal & Preview

## 🐛 Problèmes Identifiés

### 1. Preview : "Pas d'URL d'application disponible"
**Cause :** Le serveur ne retourne pas `resp.url`

### 2. Terminal : Ne s'affiche pas correctement
**Cause :** Problème d'affichage CSS ou structure HTML

---

## 🔍 Diagnostic Immédiat

### Ouvrir la Console (F12)

1. **Cliquer sur [Run]**
2. **Chercher dans les logs :**

```javascript
📥 Réponse du serveur: {...}
📥 Type de réponse: object
📥 Clés disponibles: ["success", "message", "port", ...]
📊 Détails: {url: undefined, port: 5000, ...}
```

3. **Noter les clés disponibles** dans la réponse

---

## ✅ Solutions Rapides

### Solution 1 : URL de l'Application

Le code essaie maintenant plusieurs champs :
- `resp.url`
- `resp.app_url`
- `resp.address`
- `resp.link`
- Construit depuis `resp.port` → `http://localhost:PORT`
- Construit depuis `resp.host` + `resp.port`

**Si ça ne marche toujours pas :**

Dites-moi ce que vous voyez dans :
```
📥 Clés disponibles: [...]
```

Et je corrigerai le code pour utiliser le bon champ.

---

### Solution 2 : Terminal

**Test rapide :**

1. Ouvrir la console (F12)
2. Taper :
```javascript
$('#terminal-panel').css('display', 'block')
$('#terminal-panel').css('width', '40%')
$('#terminal-panel').css('height', '100%')
```

3. Le terminal apparaît-il ?

**Si oui :** Problème dans toggleTerminal()  
**Si non :** Problème CSS ou HTML

---

## 🎯 Actions Immédiates

### Pour le Preview :

1. Cliquer sur [Run]
2. Copier les logs de la console
3. Me donner :
   - Les "Clés disponibles"
   - La valeur de "port" si elle existe
   - La valeur de "host" si elle existe

### Pour le Terminal :

1. Cliquer sur [Terminal]
2. Ouvrir la console
3. Chercher :
```
💻 Toggle Terminal
Terminal actuellement: fermé
Ouverture du terminal
✅ Terminal ouvert
```

4. Le terminal apparaît-il ?

---

## 📋 Informations Nécessaires

**Copiez-collez les logs de la console ici :**

```
[Collez les logs ici]
```

**Le terminal s'affiche-t-il (même partiellement) ?**
- [ ] Oui
- [ ] Non
- [ ] Partiellement (décrivez)

**L'URL de l'application s'affiche-t-elle dans le header ?**
- [ ] Oui
- [ ] Non

---

## 🚀 Prochaine Étape

Une fois que j'aurai ces informations, je pourrai :
1. Corriger le champ URL exact à utiliser
2. Corriger l'affichage du terminal
3. Tout faire fonctionner correctement

**Donnez-moi les logs de la console ! 📊**

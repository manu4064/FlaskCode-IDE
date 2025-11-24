# 🔍 Diagnostic Preview - Iframe ne s'affiche pas

## 🐛 Problème

L'iframe du preview ne charge pas l'application correctement.

## 🔎 Causes Possibles

### 1. **Problème CORS (Cross-Origin Resource Sharing)**
L'application Flask peut bloquer le chargement dans une iframe.

**Solution :** Ajouter les headers CORS dans l'application Flask

### 2. **X-Frame-Options**
L'application peut avoir un header `X-Frame-Options: DENY` qui empêche l'affichage dans une iframe.

**Solution :** Configurer les headers de l'application

### 3. **URL Incorrecte**
L'URL retournée par le serveur n'est pas correcte.

**Solution :** Vérifier les logs de la console

### 4. **Application Non Démarrée**
L'application n'est pas réellement démarrée.

**Solution :** Vérifier les logs du serveur

---

## 🧪 Tests de Diagnostic

### Test 1 : Vérifier l'URL
```javascript
// Ouvrir la console (F12)
// Après avoir cliqué sur [Run], vérifier :

1. Chercher : "✅ Application démarrée sur: http://..."
2. Copier l'URL
3. Ouvrir l'URL dans un nouvel onglet
4. Vérifier que l'application s'affiche
```

**Si l'application s'affiche dans un nouvel onglet mais pas dans l'iframe :**
→ Problème de CORS ou X-Frame-Options

**Si l'application ne s'affiche nulle part :**
→ Problème de démarrage de l'application

---

### Test 2 : Vérifier les Logs Console
```javascript
// Console (F12) → Chercher :

✅ Logs attendus :
- "🚀 Démarrage de l'application: appli1"
- "📥 Réponse du serveur: {success: true, url: '...'}"
- "✅ Application démarrée sur: http://..."
- "🔄 Ouverture automatique du preview"
- "🔍 Chargement du preview: http://..."
- "✅ Preview chargé avec succès"

❌ Erreurs possibles :
- "❌ Erreur: ..."
- "❌ Échec de la requête: ..."
- "❌ Erreur de chargement du preview"
- "❌ Pas d'URL d'application disponible"
```

---

### Test 3 : Vérifier l'Iframe
```javascript
// Console (F12) → Taper :

$('#preview-frame').attr('src')
// Doit retourner : "http://localhost:XXXX"

$('#preview-frame')[0].contentWindow
// Si null ou erreur → Problème de chargement
```

---

### Test 4 : Vérifier les Headers
```javascript
// Console (F12) → Network → Chercher la requête vers l'application
// Vérifier les Response Headers :

❌ Problématiques :
- X-Frame-Options: DENY
- X-Frame-Options: SAMEORIGIN (si domaines différents)
- Content-Security-Policy: frame-ancestors 'none'

✅ OK :
- Pas de X-Frame-Options
- X-Frame-Options: ALLOWALL
- Content-Security-Policy: frame-ancestors *
```

---

## 🔧 Solutions

### Solution 1 : Configurer Flask pour Autoriser les Iframes

**Fichier Backend (Flask) :**
```python
from flask import Flask, make_response

@app.after_request
def add_header(response):
    # Autoriser l'affichage dans une iframe
    response.headers['X-Frame-Options'] = 'ALLOWALL'
    # Ou supprimer complètement le header
    response.headers.pop('X-Frame-Options', None)
    
    # Autoriser CORS
    response.headers['Access-Control-Allow-Origin'] = '*'
    
    return response
```

---

### Solution 2 : Utiliser un Proxy

Si l'application ne peut pas être modifiée, créer un proxy :

```python
@app.route('/preview/<app_name>')
def preview_proxy(app_name):
    # Récupérer le contenu de l'application
    import requests
    app_url = get_app_url(app_name)
    content = requests.get(app_url).text
    
    # Retourner sans restrictions
    response = make_response(content)
    response.headers.pop('X-Frame-Options', None)
    return response
```

Puis charger `/preview/appli1` au lieu de l'URL directe.

---

### Solution 3 : Ouvrir dans un Nouvel Onglet par Défaut

Si l'iframe ne peut pas fonctionner, ouvrir automatiquement dans un nouvel onglet :

```javascript
// Dans app-controls.js, fonction runApp :
// Remplacer :
setTimeout(function() {
    togglePreview();
}, 500);

// Par :
setTimeout(function() {
    window.open(appUrl, '_blank');
    showNotification('info', 'Application ouverte dans un nouvel onglet');
}, 500);
```

---

### Solution 4 : Utiliser un Object au lieu d'Iframe

```html
<!-- Remplacer l'iframe par : -->
<object id="preview-frame" type="text/html" data="" style="width: 100%; height: 100%; border: none;"></object>
```

```javascript
// Dans loadPreview :
$('#preview-frame').attr('data', appUrl);
```

---

## 📋 Checklist de Débogage

1. [ ] Ouvrir la console (F12)
2. [ ] Cliquer sur [Run]
3. [ ] Vérifier les logs :
   - [ ] "✅ Application démarrée sur: ..."
   - [ ] "🔍 Chargement du preview: ..."
4. [ ] Copier l'URL de l'application
5. [ ] Ouvrir l'URL dans un nouvel onglet
6. [ ] Vérifier si l'application s'affiche
7. [ ] Si oui → Problème CORS/X-Frame-Options
8. [ ] Si non → Problème de démarrage

---

## 🎯 Actions Immédiates

### Pour Tester Maintenant :

1. **Ouvrir la console** (F12)
2. **Cliquer sur [Run]**
3. **Noter les logs** qui apparaissent
4. **Copier l'URL** affichée
5. **Ouvrir l'URL** dans un nouvel onglet
6. **Vérifier** si l'application s'affiche

### Ensuite :

**Si l'application s'affiche dans le nouvel onglet :**
→ Ajouter les headers CORS dans Flask (Solution 1)

**Si l'application ne s'affiche pas :**
→ Vérifier que l'application démarre correctement

---

## 📝 Informations à Fournir

Pour un diagnostic plus précis, fournir :

1. **Logs de la console** (F12)
2. **URL de l'application** (affichée dans les logs)
3. **L'application s'affiche-t-elle dans un nouvel onglet ?** (Oui/Non)
4. **Erreurs dans la console** (s'il y en a)
5. **Headers de la réponse** (Network → Headers)

---

## ✨ Prochaines Étapes

Une fois le diagnostic fait, je pourrai :
- Corriger les headers Flask
- Créer un proxy si nécessaire
- Adapter l'interface si l'iframe ne peut pas fonctionner

**Commençons par le diagnostic ! 🔍**

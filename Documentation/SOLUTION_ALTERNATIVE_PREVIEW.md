# 🔄 Solution Alternative - Preview sans Iframe

Si l'iframe ne fonctionne pas à cause de restrictions CORS/X-Frame-Options, voici une solution alternative.

## 💡 Approche : Proxy Interne

Au lieu de charger l'application directement dans une iframe, créer un proxy qui :
1. Récupère le contenu de l'application
2. Le sert sans restrictions
3. Réécrit les URLs pour que tout fonctionne

---

## 🔧 Implémentation Backend (Flask)

### Ajouter une Route Proxy

```python
# Dans votre fichier Flask principal (ex: flaskcode/views.py)

from flask import request, Response
import requests
from urllib.parse import urljoin, urlparse

@app.route('/apps/<app_name>/proxy')
@app.route('/apps/<app_name>/proxy/<path:path>')
def app_proxy(app_name, path=''):
    """Proxy pour afficher l'application dans une iframe sans restrictions"""
    
    # Récupérer l'URL de l'application
    app_url = get_running_app_url(app_name)  # Votre fonction existante
    
    if not app_url:
        return jsonify({'error': 'Application non démarrée'}), 404
    
    # Construire l'URL complète
    target_url = urljoin(app_url, path)
    
    # Transférer les query parameters
    if request.query_string:
        target_url += '?' + request.query_string.decode()
    
    try:
        # Faire la requête vers l'application
        resp = requests.request(
            method=request.method,
            url=target_url,
            headers={key: value for key, value in request.headers if key != 'Host'},
            data=request.get_data(),
            cookies=request.cookies,
            allow_redirects=False,
            timeout=30
        )
        
        # Créer la réponse
        excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
        headers = [(name, value) for name, value in resp.raw.headers.items()
                   if name.lower() not in excluded_headers]
        
        # Supprimer les headers qui bloquent l'iframe
        headers = [(name, value) for name, value in headers 
                   if name.lower() not in ['x-frame-options', 'content-security-policy']]
        
        # Ajouter les headers CORS
        headers.append(('Access-Control-Allow-Origin', '*'))
        
        response = Response(resp.content, resp.status_code, headers)
        return response
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


def get_running_app_url(app_name):
    """Récupérer l'URL d'une application en cours d'exécution"""
    # Votre logique existante pour récupérer l'URL
    # Exemple :
    from flaskcode.utils import get_app_port
    port = get_app_port(app_name)
    if port:
        return f'http://localhost:{port}'
    return None
```

---

## 🔧 Modification Frontend (JavaScript)

### Mettre à Jour app-controls.js

```javascript
// Dans la fonction loadPreview(), remplacer :
$frame.attr('src', appUrl);

// Par :
var proxyUrl = '/apps/' + appName + '/proxy';
console.log('🔍 Chargement via proxy:', proxyUrl);
$frame.attr('src', proxyUrl);
```

**Modification complète de loadPreview :**

```javascript
function loadPreview() {
    if (appUrl) {
        console.log('🔍 Chargement du preview:', appUrl);
        
        // Afficher l'URL originale dans le header
        $('#preview-url-display').text(appUrl);
        
        // Afficher le loading
        $('#preview-loading').show();
        
        // Charger l'iframe via le proxy
        var $frame = $('#preview-frame');
        var proxyUrl = '/apps/' + appName + '/proxy';
        
        console.log('🔄 Utilisation du proxy:', proxyUrl);
        
        // Supprimer les anciens event listeners
        $frame.off('load error');
        
        // Gérer le chargement réussi
        $frame.on('load', function() {
            console.log('✅ Preview chargé avec succès via proxy');
            $('#preview-loading').fadeOut(300);
        });
        
        // Gérer les erreurs
        $frame.on('error', function() {
            console.error('❌ Erreur de chargement du preview');
            $('#preview-loading').html(
                '<i class="fa fa-exclamation-triangle fa-3x" style="color: #ef4444;"></i>' +
                '<p style="margin-top: 15px; color: #ef4444;">Erreur de chargement</p>' +
                '<p style="font-size: 12px; color: #6b7280;">Essayez d\'ouvrir dans un nouvel onglet</p>' +
                '<button class="btn btn-primary" onclick="window.open(\'' + appUrl + '\', \'_blank\')">Ouvrir dans un nouvel onglet</button>'
            );
        });
        
        // Charger via le proxy
        $frame.attr('src', proxyUrl);
        
        // Timeout de sécurité
        setTimeout(function() {
            if ($('#preview-loading').is(':visible')) {
                console.warn('⚠️ Timeout du chargement');
                $('#preview-loading').fadeOut(300);
            }
        }, 10000);
    }
}
```

---

## 🎯 Avantages du Proxy

✅ **Contourne les restrictions CORS**  
✅ **Supprime X-Frame-Options**  
✅ **Fonctionne avec toutes les applications**  
✅ **Transparent pour l'utilisateur**  
✅ **Pas besoin de modifier les applications**  

---

## 🔄 Solution Alternative : Popup Window

Si même le proxy ne fonctionne pas, utiliser une fenêtre popup :

```javascript
// Dans app-controls.js

var previewWindow = null;

function togglePreview() {
    if (previewWindow && !previewWindow.closed) {
        // Fermer la fenêtre existante
        previewWindow.close();
        previewWindow = null;
        showNotification('info', 'Preview fermé');
    } else {
        // Ouvrir une nouvelle fenêtre
        var width = 800;
        var height = 600;
        var left = (screen.width - width) / 2;
        var top = (screen.height - height) / 2;
        
        previewWindow = window.open(
            appUrl,
            'preview_' + appName,
            'width=' + width + ',height=' + height + ',left=' + left + ',top=' + top + ',resizable=yes,scrollbars=yes'
        );
        
        if (previewWindow) {
            showNotification('success', 'Preview ouvert dans une fenêtre séparée');
        } else {
            showNotification('error', 'Impossible d\'ouvrir le preview (popup bloqué?)');
        }
    }
}
```

---

## 📋 Checklist d'Implémentation

### Option 1 : Proxy (Recommandé)

1. [ ] Ajouter la route `/apps/<app_name>/proxy` dans Flask
2. [ ] Installer `requests` si nécessaire : `pip install requests`
3. [ ] Modifier `loadPreview()` pour utiliser le proxy
4. [ ] Tester le chargement

### Option 2 : Popup Window

1. [ ] Modifier `togglePreview()` pour ouvrir une popup
2. [ ] Gérer la fermeture de la popup
3. [ ] Tester

---

## 🧪 Test du Proxy

```bash
# Tester manuellement le proxy
curl http://localhost:5001/apps/appli1/proxy

# Devrait retourner le HTML de l'application
```

---

## ✨ Résultat Attendu

Avec le proxy :
```
✅ L'application s'affiche dans l'iframe
✅ Pas de restrictions CORS
✅ Pas de X-Frame-Options
✅ Tout fonctionne comme prévu
```

---

## 🎯 Prochaine Étape

**Choisir une solution :**

1. **Proxy** (meilleure option) → Implémenter la route Flask
2. **Popup** (solution de secours) → Modifier le JavaScript

**Quelle solution préférez-vous ?**

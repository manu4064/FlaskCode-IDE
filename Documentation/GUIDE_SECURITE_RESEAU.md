# 🌐 Guide de Sécurité Réseau

## 🎯 Objectif

Détection des vulnérabilités réseau et des appels à des librairies corrompues :
- URLs HTTP non sécurisées
- CDN sans vérification d'intégrité (SRI)
- Librairies JavaScript corrompues
- Injection d'URL et SSRF
- Configuration réseau non sécurisée

---

## 📊 Règles Ajoutées

**Total : 20 nouvelles règles**

| Sévérité | Nombre | Description |
|----------|--------|-------------|
| 🔴 Critical | 5 | URLs HTTP, CDN non sécurisés, injections |
| 🟠 High | 9 | SSL désactivé, WebSocket, données sensibles |
| 🟡 Medium | 4 | Configuration, timeout, DNS |
| 🟢 Low | 2 | CORS, User-Agent |

---

## 🔴 CRITICAL - Vulnérabilités Critiques

### NET-001: HTTP URL in Code
**Détecte :** URLs HTTP non sécurisées
```python
# ❌ Vulnérable
api_url = "http://api.example.com/data"

# ✅ Sécurisé
api_url = "https://api.example.com/data"
```

### NET-002: Insecure CDN URL
**Détecte :** Scripts chargés via HTTP
```html
<!-- ❌ Vulnérable -->
<script src="http://cdn.example.com/lib.js"></script>

<!-- ✅ Sécurisé -->
<script src="https://cdn.example.com/lib.js" 
        integrity="sha384-..." 
        crossorigin="anonymous"></script>
```

### NET-008: Eval with Network Data
**Détecte :** eval() avec données réseau
```javascript
// ❌ Vulnérable
eval(await fetch('/api/code').then(r => r.text()));

// ✅ Sécurisé
const data = await fetch('/api/data').then(r => r.json());
```

### NET-014: URL Injection
**Détecte :** Construction d'URL par concaténation
```python
# ❌ Vulnérable
url = "https://api.com/" + user_input
response = requests.get(url)

# ✅ Sécurisé
from urllib.parse import urljoin
url = urljoin("https://api.com/", user_input)
response = requests.get(url)
```

### NET-015: SSRF Vulnerability
**Détecte :** Server-Side Request Forgery
```python
# ❌ Vulnérable
target = request.form.get('url')
response = requests.get(target)

# ✅ Sécurisé
ALLOWED_HOSTS = ['api.example.com', 'cdn.example.com']
target = request.form.get('url')
parsed = urlparse(target)
if parsed.hostname in ALLOWED_HOSTS:
    response = requests.get(target)
```

---

## 🟠 HIGH - Vulnérabilités Élevées

### NET-003: Missing SRI Integrity
**Détecte :** CDN sans Subresource Integrity
```html
<!-- ❌ Vulnérable -->
<script src="https://cdn.jsdelivr.net/npm/jquery@3.6.0/dist/jquery.min.js"></script>

<!-- ✅ Sécurisé -->
<script src="https://cdn.jsdelivr.net/npm/jquery@3.6.0/dist/jquery.min.js"
        integrity="sha384-vtXRMe3mGCbOeY7l30aIg8H9p3GdeSe4IFlP6G8JMa7o7lXvnz3GFKzPxzJdPfGK"
        crossorigin="anonymous"></script>
```

### NET-004: Insecure requests Library
**Détecte :** SSL désactivé
```python
# ❌ Vulnérable
response = requests.get("https://api.com", verify=False)

# ✅ Sécurisé
response = requests.get("https://api.com", verify=True)
```

### NET-006: Untrusted CDN Source
**Détecte :** CDN non fiable
```html
<!-- ❌ Vulnérable -->
<script src="https://random-cdn.com/lib.js"></script>

<!-- ✅ Sécurisé - CDN réputés -->
<script src="https://cdnjs.cloudflare.com/..."></script>
<script src="https://cdn.jsdelivr.net/..."></script>
<script src="https://unpkg.com/..."></script>
```

### NET-011: Insecure WebSocket
**Détecte :** WebSocket non sécurisé
```javascript
// ❌ Vulnérable
const ws = new WebSocket('ws://example.com/socket');

// ✅ Sécurisé
const ws = new WebSocket('wss://example.com/socket');
```

### NET-016: Sensitive Data in URL
**Détecte :** Données sensibles en GET
```python
# ❌ Vulnérable
url = "https://api.com/login?password=secret123&token=abc"

# ✅ Sécurisé
response = requests.post("https://api.com/login", 
                        data={'password': password, 'token': token})
```

### NET-020: Insecure FTP
**Détecte :** FTP non sécurisé
```python
# ❌ Vulnérable
from ftplib import FTP
ftp = FTP('ftp.example.com')

# ✅ Sécurisé
from ftplib import FTP_TLS
ftp = FTP_TLS('ftp.example.com')
```

---

## 🟡 MEDIUM - Problèmes Moyens

### NET-009: Hardcoded API Endpoint
**Détecte :** URL en dur
```python
# ❌ Vulnérable
api_url = "https://api.example.com/v1"

# ✅ Sécurisé
import os
api_url = os.getenv('API_URL', 'https://api.example.com/v1')
```

### NET-010: Missing Timeout
**Détecte :** Requête sans timeout
```python
# ❌ Vulnérable
response = requests.get("https://api.com")

# ✅ Sécurisé
response = requests.get("https://api.com", timeout=10)
```

---

## 🟢 LOW - Bonnes Pratiques

### NET-012: Missing CORS Configuration
**Détecte :** CORS trop permissif
```python
# ❌ Vulnérable
@app.after_request
def after_request(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    return response

# ✅ Sécurisé
ALLOWED_ORIGINS = ['https://app.example.com']
@app.after_request
def after_request(response):
    origin = request.headers.get('Origin')
    if origin in ALLOWED_ORIGINS:
        response.headers['Access-Control-Allow-Origin'] = origin
    return response
```

### NET-013: Missing User-Agent
**Détecte :** Requête sans User-Agent
```python
# ❌ Vulnérable
response = requests.get("https://api.com")

# ✅ Sécurisé
headers = {'User-Agent': 'MyApp/1.0'}
response = requests.get("https://api.com", headers=headers)
```

---

## 🧪 Tests

### Exécuter les Tests

```bash
python test_network_security_rules.py
```

### Résultats Attendus

```
✅ TESTS RÉUSSIS - Règles réseau fonctionnelles

📊 STATISTIQUES:
   🔴 Critical: 4
   🟠 High:     5
   🟡 Medium:   13
   🟢 Low:      4
   📈 Total:    26

🌐 PROBLÈMES RÉSEAU DÉTECTÉS: 26
```

---

## 📋 CDN Réputés et Fiables

### CDN Approuvés

- ✅ **cdnjs.cloudflare.com** - Cloudflare CDN
- ✅ **cdn.jsdelivr.net** - jsDelivr
- ✅ **unpkg.com** - unpkg
- ✅ **code.jquery.com** - jQuery CDN
- ✅ **stackpath.bootstrapcdn.com** - Bootstrap CDN
- ✅ **ajax.googleapis.com** - Google CDN
- ✅ **cdn.datatables.net** - DataTables CDN

### Utilisation Sécurisée

```html
<!-- Toujours avec HTTPS + SRI + crossorigin -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.6.0/jquery.min.js"
        integrity="sha384-..."
        crossorigin="anonymous"></script>
```

---

## 🛡️ Bonnes Pratiques

### 1. Toujours HTTPS

```python
# ✅ Bon
urls = [
    "https://api.example.com",
    "https://cdn.example.com",
    "wss://socket.example.com"
]
```

### 2. Vérifier l'Intégrité (SRI)

```html
<!-- Générer le hash SRI -->
<!-- https://www.srihash.org/ -->
<script src="https://cdn.example.com/lib.js"
        integrity="sha384-HASH_HERE"
        crossorigin="anonymous"></script>
```

### 3. Valider les URLs

```python
from urllib.parse import urlparse

def is_safe_url(url):
    parsed = urlparse(url)
    return (
        parsed.scheme in ['https', 'wss'] and
        parsed.hostname in ALLOWED_HOSTS
    )
```

### 4. Utiliser des Timeouts

```python
# Toujours définir un timeout
response = requests.get(url, timeout=10)
```

### 5. Variables d'Environnement

```python
import os

API_URL = os.getenv('API_URL')
API_KEY = os.getenv('API_KEY')
```

---

## 📊 Statistiques

### Règles par Catégorie

```
🌐 Network Security: 20 règles
   🔴 Critical: 5
   🟠 High: 9
   🟡 Medium: 4
   🟢 Low: 2
```

### Total Règles de Sécurité

```
📊 Total: 133 règles
   🔴 Critical: 47 (35%)
   🟠 High: 61 (46%)
   🟡 Medium: 19 (14%)
   🟢 Low: 6 (5%)
```

---

## 🚀 Utilisation

### Analyser un Projet

```python
from flaskcode.security_analyzer import SecurityAnalyzer

analyzer = SecurityAnalyzer(config_file='flaskcode/security_config.json')
result = analyzer.analyze_code(code, 'myfile.py')

# Filtrer les problèmes réseau
network_issues = [i for i in result['issues'] 
                  if i['rule_id'].startswith('NET-')]

print(f"Problèmes réseau: {len(network_issues)}")
```

### Via l'API

```bash
POST /<app_name>/analyze-project

# Retourne tous les problèmes incluant réseau
{
  "success": true,
  "security_issues": [...],
  "stats": {
    "critical": 4,
    "high": 5,
    "medium": 13,
    "low": 4
  }
}
```

---

## 📁 Fichiers

- ✅ `import_network_security_rules.py` - Script d'import
- ✅ `test_network_security_rules.py` - Tests
- ✅ `flaskcode/security_rules.json` - Règles (133 total)
- ✅ `GUIDE_SECURITE_RESEAU.md` - Ce guide

---

## 🎯 Résumé

✅ **20 règles réseau** ajoutées  
✅ **5 Critical** - URLs HTTP, CDN, injections  
✅ **9 High** - SSL, WebSocket, données sensibles  
✅ **4 Medium** - Configuration, timeout  
✅ **2 Low** - CORS, User-Agent  
✅ **Tests validés** - Toutes les règles fonctionnent  
✅ **CDN réputés** - Liste blanche intégrée  

Votre analyseur détecte maintenant les appels réseau non sécurisés et les librairies corrompues ! 🌐🔒

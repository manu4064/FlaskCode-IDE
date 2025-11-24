# API Simplifiée pour l'Exécution de Scripts

## 🔐 Authentification Obligatoire

**Toutes les routes nécessitent une authentification**. Vous devez d'abord vous connecter pour obtenir une session.

### Connexion
```bash
# Se connecter
curl -X POST http://localhost:5000/login \
  -d "username=admin&password=admin" \
  -c cookies.txt

# Les cookies de session sont sauvegardés dans cookies.txt
```

---

## 📋 Lister les Scripts

```bash
GET /api/scripts/list
```

**Exemple** :
```bash
curl -X GET http://localhost:5000/api/scripts/list \
  -b cookies.txt
```

**Réponse** :
```json
{
  "success": true,
  "scripts": [
    {
      "id": 1,
      "script_name": "backup",
      "script_path": "/path/to/scripts/backup.py",
      "description": "Script de backup",
      "python_version": "python3"
    }
  ]
}
```

---

## ▶️ Exécuter un Script

### Par Nom
```bash
POST /api/scripts/execute/<script_name>
```

**Exemple sans arguments** :
```bash
curl -X POST http://localhost:5000/api/scripts/execute/backup \
  -b cookies.txt
```

**Exemple avec arguments** :
```bash
curl -X POST http://localhost:5000/api/scripts/execute/backup \
  -b cookies.txt \
  -H "Content-Type: application/json" \
  -d '{"args": ["--full", "--compress"]}'
```

### Par ID
```bash
POST /api/scripts/execute/<script_id>
```

**Exemple** :
```bash
curl -X POST http://localhost:5000/api/scripts/execute/1 \
  -b cookies.txt
```

**Réponse** :
```json
{
  "success": true,
  "execution_id": 123,
  "exit_code": 0,
  "stdout": "Backup completed successfully\n",
  "stderr": "",
  "duration": 2.5
}
```

---

## 📊 Statut d'un Script

```bash
GET /api/scripts/status/<script_id>
```

**Exemple** :
```bash
curl -X GET http://localhost:5000/api/scripts/status/1 \
  -b cookies.txt
```

**Réponse** :
```json
{
  "success": true,
  "script": {
    "id": 1,
    "script_name": "backup",
    "python_version": "python3"
  },
  "recent_executions": [
    {
      "id": 123,
      "status": "success",
      "started_at": "2024-01-15 10:30:00",
      "duration_seconds": 2.5
    }
  ],
  "schedules": [
    {
      "schedule_type": "daily",
      "schedule_value": "02:00",
      "next_run": "2024-01-16 02:00:00"
    }
  ]
}
```

---

## 🔑 Exemples Complets

### Python
```python
import requests

# Connexion
session = requests.Session()
session.post('http://localhost:5000/login', data={
    'username': 'admin',
    'password': 'admin'
})

# Lister les scripts
response = session.get('http://localhost:5000/api/scripts/list')
scripts = response.json()['scripts']

# Exécuter un script
response = session.post('http://localhost:5000/api/scripts/execute/backup')
result = response.json()

if result['success']:
    print(f"✓ Exécution réussie en {result['duration']}s")
    print(result['stdout'])
else:
    print(f"✗ Erreur: {result['message']}")
```

### JavaScript (Node.js)
```javascript
const axios = require('axios');

const client = axios.create({
    baseURL: 'http://localhost:5000',
    withCredentials: true
});

// Connexion
await client.post('/login', new URLSearchParams({
    username: 'admin',
    password: 'admin'
}));

// Exécuter un script
const response = await client.post('/api/scripts/execute/backup', {
    args: ['--full']
});

console.log(response.data);
```

### cURL avec Authentification
```bash
#!/bin/bash

# Connexion et sauvegarde des cookies
curl -X POST http://localhost:5000/login \
  -d "username=admin&password=admin" \
  -c cookies.txt

# Exécuter un script
curl -X POST http://localhost:5000/api/scripts/execute/backup \
  -b cookies.txt \
  -H "Content-Type: application/json" \
  -d '{"args": ["--full"]}'

# Nettoyer
rm cookies.txt
```

---

## 🎯 Cas d'Usage

### 1. Backup Automatique depuis Cron
```bash
#!/bin/bash
# backup.sh

# Connexion
curl -s -X POST http://localhost:5000/login \
  -d "username=admin&password=admin" \
  -c /tmp/cookies.txt

# Exécuter le backup
curl -s -X POST http://localhost:5000/api/scripts/execute/backup \
  -b /tmp/cookies.txt

# Nettoyer
rm /tmp/cookies.txt
```

### 2. Webhook depuis GitHub Actions
```yaml
name: Run Script
on: [push]
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - name: Execute Script
        run: |
          # Login
          curl -X POST ${{ secrets.FLASKCODE_URL }}/login \
            -d "username=${{ secrets.USERNAME }}&password=${{ secrets.PASSWORD }}" \
            -c cookies.txt
          
          # Execute
          curl -X POST ${{ secrets.FLASKCODE_URL }}/api/scripts/execute/deploy \
            -b cookies.txt
```

### 3. Intégration avec Zapier/Make
```
1. Trigger: Webhook reçu
2. Action: HTTP Request
   - URL: http://localhost:5000/api/scripts/execute/process_data
   - Method: POST
   - Headers: Cookie (session)
   - Body: {"args": ["{{data}}"]}
```

---

## 🔒 Sécurité

### Bonnes Pratiques

1. **Toujours utiliser HTTPS en production**
2. **Ne jamais exposer les credentials dans le code**
3. **Utiliser des variables d'environnement**
4. **Limiter les permissions des utilisateurs**
5. **Monitorer les exécutions**

### Variables d'Environnement
```bash
export FLASKCODE_URL="https://flaskcode.example.com"
export FLASKCODE_USER="admin"
export FLASKCODE_PASS="secure_password"
```

---

## 📝 Notes

- Les sessions expirent après inactivité
- Les exécutions sont limitées à 5 minutes
- Les résultats sont stockés dans la base de données
- Les planifications continuent même après redémarrage

# Système de Scripts Python - Version Finale

## ✅ Fonctionnalités Implémentées

### 1. 📝 Écriture avec Monaco Editor
- ✅ Éditeur Monaco dédié pour les scripts
- ✅ Coloration syntaxique Python
- ✅ Auto-complétion
- ✅ Sauvegarde directe depuis l'éditeur
- ✅ Scripts séparés des applications (dossier `scripts/`)

### 2. 🔐 Authentification Obligatoire
- ✅ Toutes les routes protégées par `@login_required`
- ✅ Connexion requise avant toute action
- ✅ Sessions Flask sécurisées
- ✅ Page de login dédiée

### 3. 📅 Visualisation des Futures Exécutions
- ✅ Panneau "Prochaines Exécutions Planifiées"
- ✅ Affichage en temps réel
- ✅ Auto-refresh toutes les 30 secondes
- ✅ Détails : script, type, valeur, prochaine exécution

### 4. 🔌 API Simplifiée
- ✅ `/api/scripts/execute/<script_name>` - Par nom
- ✅ `/api/scripts/execute/<script_id>` - Par ID
- ✅ `/api/scripts/list` - Liste tous les scripts
- ✅ `/api/scripts/status/<script_id>` - Statut complet
- ✅ Support JSON et Form data
- ✅ Arguments optionnels

---

## 🎯 Interface Utilisateur

### Page Gestionnaire de Scripts (`/scripts-manager`)

**Colonne Gauche (25%)** :
- Liste des scripts
- Bouton "Nouveau Script"
- Clic pour sélectionner

**Colonne Droite (75%)** :
- **Éditeur Monaco** : Édition du code Python
- **Barre d'outils** :
  - 💾 Sauvegarder
  - ▶️ Exécuter
  - 🕐 Planifier
- **Sélection Version Python** : python3, python3.9, etc.
- **Résultats d'exécution** : stdout, stderr, durée
- **Prochaines Exécutions** : Liste des planifications actives

---

## 📂 Structure des Fichiers

```
scripts/                    # Dossier séparé pour les scripts
├── backup.py
├── cleanup.py
└── process_data.py

flaskcode_scripts.db        # Base de données des scripts
├── scripts                 # Scripts enregistrés
├── script_executions       # Historique
└── script_schedules        # Planifications
```

---

## 🚀 Utilisation

### Créer un Script

1. Aller sur `/scripts-manager`
2. Cliquer sur "Nouveau Script"
3. Entrer le nom et la description
4. Le fichier est créé avec un template
5. Éditer le code dans Monaco
6. Sauvegarder

### Exécuter un Script

**Via l'Interface** :
1. Sélectionner le script
2. Cliquer sur "Exécuter"
3. Voir les résultats en temps réel

**Via l'API** :
```bash
# Connexion
curl -X POST http://localhost:5000/login \
  -d "username=admin&password=admin" \
  -c cookies.txt

# Exécution
curl -X POST http://localhost:5000/api/scripts/execute/backup \
  -b cookies.txt
```

### Planifier un Script

1. Sélectionner le script
2. Cliquer sur "Planifier"
3. Choisir le type :
   - **Intervalle** : 30 (toutes les 30 min)
   - **Quotidien** : 14:30 (tous les jours à 14h30)
   - **Hebdomadaire** : 1:09:00 (mardi à 9h)
4. Valider
5. Voir la planification dans "Prochaines Exécutions"

---

## 🔌 API Complète

### Authentification
```bash
POST /login
Body: username=admin&password=admin
```

### Lister les Scripts
```bash
GET /api/scripts/list
Headers: Cookie (session)
```

### Exécuter par Nom
```bash
POST /api/scripts/execute/<script_name>
Headers: Cookie (session)
Body (optionnel): {"args": ["arg1", "arg2"]}
```

### Exécuter par ID
```bash
POST /api/scripts/execute/<script_id>
Headers: Cookie (session)
Body (optionnel): {"args": ["arg1", "arg2"]}
```

### Statut d'un Script
```bash
GET /api/scripts/status/<script_id>
Headers: Cookie (session)
```

---

## 📊 Exemple Complet

### Script Python
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de backup automatique
"""
import os
import shutil
from datetime import datetime

def main():
    # Créer un backup
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f'backup_{timestamp}.tar.gz'
    
    # Compresser
    shutil.make_archive(f'backup_{timestamp}', 'gztar', 'data/')
    
    print(f'✓ Backup créé: {backup_file}')

if __name__ == "__main__":
    main()
```

### Exécution depuis Python
```python
import requests

# Connexion
session = requests.Session()
session.post('http://localhost:5000/login', data={
    'username': 'admin',
    'password': 'admin'
})

# Exécuter
response = session.post('http://localhost:5000/api/scripts/execute/backup')
result = response.json()

print(f"Statut: {result['success']}")
print(f"Durée: {result['duration']}s")
print(f"Sortie: {result['stdout']}")
```

### Planification
```
Type: daily
Valeur: 02:00
Résultat: Exécution tous les jours à 2h du matin
```

---

## 🎨 Captures d'Écran (Description)

### Page Gestionnaire
```
┌─────────────────────────────────────────────────────────┐
│ [Scripts]                    [Éditeur de Script]        │
│                                                          │
│ ┌─────────────┐  ┌────────────────────────────────────┐│
│ │ backup      │  │ Nom: backup                        ││
│ │ cleanup     │  │ Python: [python3 ▼]                ││
│ │ process     │  │                                     ││
│ │             │  │ ┌────────────────────────────────┐ ││
│ │ [+ Nouveau] │  │ │ #!/usr/bin/env python3         │ ││
│ └─────────────┘  │ │ # -*- coding: utf-8 -*-        │ ││
│                  │ │                                 │ ││
│                  │ │ def main():                     │ ││
│                  │ │     print("Hello")              │ ││
│                  │ └────────────────────────────────┘ ││
│                  │                                     ││
│                  │ [💾 Sauvegarder] [▶️ Exécuter]     ││
│                  │                                     ││
│                  │ Résultats:                          ││
│                  │ ✓ Exécution réussie (0.5s)          ││
│                  │ Hello                               ││
│                  └────────────────────────────────────┘│
│                                                          │
│ [Prochaines Exécutions Planifiées]                      │
│ ┌────────────────────────────────────────────────────┐ │
│ │ backup - Prochaine: 2024-01-16 02:00:00            │ │
│ │ Type: daily (02:00)                                 │ │
│ └────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

---

## 🔒 Sécurité

### Implémenté
- ✅ Authentification obligatoire sur toutes les routes
- ✅ Sessions Flask sécurisées
- ✅ Scripts isolés dans un dossier séparé
- ✅ Timeout de 5 minutes par exécution
- ✅ Validation des entrées
- ✅ Logs de toutes les exécutions

### Recommandations
- Utiliser HTTPS en production
- Changer le mot de passe admin par défaut
- Limiter les permissions des utilisateurs
- Monitorer les exécutions
- Sauvegarder régulièrement la base de données

---

## 📈 Avantages

1. **Séparation claire** : Scripts indépendants des applications
2. **Éditeur intégré** : Monaco Editor professionnel
3. **Authentification** : Sécurité avant tout
4. **Visualisation** : Voir facilement les futures exécutions
5. **API simple** : Exécution depuis n'importe où
6. **Planification** : 3 types de planification
7. **Historique** : Toutes les exécutions enregistrées
8. **Temps réel** : Résultats immédiats

---

## 🎯 Cas d'Usage

### 1. Backup Automatique
```
Script: backup.py
Planification: daily 02:00
Exécution: Automatique tous les jours
```

### 2. Traitement de Données
```
Script: process_data.py
Exécution: Via API depuis webhook
Arguments: Données reçues
```

### 3. Monitoring
```
Script: check_health.py
Planification: interval 5
Exécution: Toutes les 5 minutes
```

### 4. Nettoyage
```
Script: cleanup.py
Planification: weekly 0:03:00
Exécution: Lundi à 3h du matin
```

---

## 🏆 Résultat Final

Le système de scripts Python est maintenant **complet et production-ready** avec :

✅ **Éditeur Monaco** intégré pour écrire les scripts
✅ **Scripts séparés** des applications (dossier `scripts/`)
✅ **Authentification obligatoire** sur toutes les routes
✅ **Visualisation claire** des futures exécutions
✅ **API simplifiée** pour exécution depuis n'importe où
✅ **Planification automatique** (interval, daily, weekly)
✅ **Historique complet** de toutes les exécutions
✅ **Interface intuitive** avec Monaco Editor
✅ **Sécurité** : timeout, validation, logs

**Prêt pour la production !** 🚀

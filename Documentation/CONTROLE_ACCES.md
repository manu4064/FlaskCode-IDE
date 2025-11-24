# Système de Contrôle d'Accès

## 🔐 Vue d'ensemble

FlaskCode implémente un système complet de contrôle d'accès basé sur :
- **Sessions persistantes** (7 jours)
- **Rôles utilisateurs** (Admin, Developer, Viewer)
- **Permissions granulaires** par application

---

## 🎫 Sessions Persistantes

### Configuration

**Fichier** : `flaskcode/session_config.py`

```python
# Type de session
SESSION_TYPE = 'filesystem'

# Durée de vie
PERMANENT_SESSION_LIFETIME = 7 jours

# Stockage
SESSION_FILE_DIR = './flask_sessions'

# Cookie sécurisé
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
```

### Fonctionnement

1. **Connexion** : Session créée et marquée comme permanente
2. **Cookie** : Stocké dans le navigateur (7 jours)
3. **Fichier** : Session sauvegardée sur disque
4. **Reconnexion** : Automatique si cookie valide

### Avantages

- ✅ Pas besoin de se reconnecter à chaque visite
- ✅ Sessions persistantes même après redémarrage serveur
- ✅ Sécurisé avec HttpOnly et SameSite
- ✅ Durée configurable

---

## 👥 Rôles Utilisateurs

### Admin
- **Accès complet** à toutes les fonctionnalités
- **Gestion des utilisateurs** (créer, modifier, supprimer)
- **Gestion des permissions** pour tous
- **Toutes les applications** accessibles

### Developer
- **Accès selon permissions** définies par l'admin
- **Peut lire/écrire/exécuter** selon les droits
- **Applications assignées** uniquement

### Viewer
- **Lecture seule** par défaut
- **Pas de modification** sauf si autorisé
- **Consultation** des applications assignées

---

## 🔑 Permissions Granulaires

### Types de Permissions

| Permission | Description |
|------------|-------------|
| `can_read` | Voir le code, consulter les logs |
| `can_write` | Modifier le code, sauvegarder |
| `can_execute` | Démarrer/arrêter l'application |
| `can_delete` | Supprimer fichiers/application |

### Par Application

Chaque utilisateur peut avoir des permissions différentes sur chaque application :

```
Utilisateur: john
├── app1: read, write, execute
├── app2: read only
└── app3: no access
```

---

## 🛡️ Contrôle d'Accès

### Fichier : `flaskcode/access_control.py`

### Fonctions Principales

```python
# Vérifier une permission
can_read(app_name)      # True/False
can_write(app_name)     # True/False
can_execute(app_name)   # True/False
can_delete(app_name)    # True/False

# Obtenir toutes les permissions
get_user_permissions(app_name)
# Returns: {can_read, can_write, can_execute, can_delete}

# Filtrer les applications
filter_apps_by_permission(apps, 'read')
# Returns: Liste des apps accessibles
```

### Décorateurs

```python
from flaskcode.access_control import require_permission

@blueprint.route('/app/<app_name>/edit')
@require_permission(permission_type='write')
def edit_app(app_name):
    # Accessible uniquement si can_write = True
    pass
```

### Dans les Templates

```jinja2
{% if can_write(app_name) %}
    <button>Sauvegarder</button>
{% endif %}

{% if can_execute(app_name) %}
    <button>Démarrer</button>
{% endif %}

{% if is_admin %}
    <a href="/permissions">Gérer les permissions</a>
{% endif %}
```

---

## 📋 Gestion des Permissions (Admin)

### Page : `/permissions`

**Interface** :
- **Colonne gauche** : Liste des utilisateurs
- **Colonne droite** : Tableau des permissions

**Tableau** :
```
Application | Lecture | Écriture | Exécution | Suppression
app1        |   ✓     |    ✓     |     ✓     |      ✗
app2        |   ✓     |    ✗     |     ✗     |      ✗
```

### API

```bash
# Définir les permissions
POST /users/<user_id>/permissions
Body:
  app_name: app1
  can_read: true
  can_write: true
  can_execute: true
  can_delete: false
```

---

## 🔄 Flux d'Authentification

### 1. Connexion

```
User → /login
  ↓
Vérification credentials
  ↓
Session créée (permanent=True)
  ↓
Cookie envoyé (7 jours)
  ↓
Redirection → /
```

### 2. Requête Protégée

```
User → /apps/app1/
  ↓
Vérifier session
  ↓
Charger utilisateur (g.user)
  ↓
Vérifier permissions
  ↓
Autoriser ou 403
```

### 3. Déconnexion

```
User → /logout
  ↓
session.clear()
  ↓
Cookie supprimé
  ↓
Redirection → /login
```

---

## 🔧 Configuration

### Variables d'Environnement

```bash
# Clé secrète (OBLIGATOIRE en production)
export SECRET_KEY="votre-cle-secrete-tres-longue"

# Durée de session (optionnel)
export SESSION_LIFETIME_DAYS=7

# Mode HTTPS (production)
export SESSION_COOKIE_SECURE=True
```

### Fichier de Configuration

```python
# config.py
SECRET_KEY = os.environ.get('SECRET_KEY')
SESSION_TYPE = 'filesystem'
PERMANENT_SESSION_LIFETIME = timedelta(days=7)
```

---

## 📊 Base de Données

### Table users

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    password_hash TEXT,
    email TEXT,
    role TEXT,              -- admin, developer, viewer
    is_active BOOLEAN,
    created_at DATETIME,
    last_login DATETIME     -- Mis à jour à chaque connexion
);
```

### Table permissions

```sql
CREATE TABLE permissions (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    app_name TEXT,
    can_read BOOLEAN,
    can_write BOOLEAN,
    can_execute BOOLEAN,
    can_delete BOOLEAN,
    UNIQUE(user_id, app_name)
);
```

---

## 🎯 Exemples d'Utilisation

### Créer un Utilisateur Developer

```python
from flaskcode.auth import create_user, set_permission

# Créer l'utilisateur
create_user('john', 'password123', 'john@example.com', 'developer')

# Définir les permissions
set_permission(user_id=2, app_name='app1', 
               can_read=True, can_write=True, 
               can_execute=True, can_delete=False)
```

### Vérifier les Permissions dans le Code

```python
from flaskcode.access_control import can_write

@blueprint.route('/app/<app_name>/save', methods=['POST'])
@login_required
def save_app(app_name):
    if not can_write(app_name):
        abort(403, 'Permission refusée')
    
    # Sauvegarder...
    return jsonify({'success': True})
```

### Filtrer les Applications

```python
from flaskcode.access_control import filter_apps_by_permission

@blueprint.route('/')
@login_required
def control_panel():
    all_apps = _list_apps()
    
    # Filtrer selon les permissions
    accessible_apps = filter_apps_by_permission(all_apps, 'read')
    
    return render_template('control_panel.html', apps=accessible_apps)
```

---

## 🔒 Sécurité

### Bonnes Pratiques

1. **Changer SECRET_KEY** en production
2. **Activer HTTPS** (SESSION_COOKIE_SECURE=True)
3. **Limiter durée de session** selon besoins
4. **Auditer les accès** (logs)
5. **Principe du moindre privilège** (permissions minimales)

### Audit

```python
# Logger les accès
@blueprint.before_request
def log_access():
    if 'user_id' in session:
        log_app_event(
            'system',
            'access',
            f"User {session['username']} accessed {request.path}"
        )
```

---

## 🚀 Déploiement

### Production

```bash
# Générer une clé secrète
python -c "import secrets; print(secrets.token_hex(32))"

# Définir la variable
export SECRET_KEY="<clé générée>"

# Activer HTTPS
export SESSION_COOKIE_SECURE=True

# Lancer
python -m flaskcode
```

### Docker

```dockerfile
ENV SECRET_KEY="votre-cle-secrete"
ENV SESSION_COOKIE_SECURE=True
```

---

## 📝 Résumé

✅ **Sessions persistantes** : 7 jours, stockage filesystem
✅ **Rôles** : Admin, Developer, Viewer
✅ **Permissions** : read, write, execute, delete
✅ **Granularité** : Par application
✅ **Interface admin** : Gestion des permissions
✅ **API** : Contrôle d'accès sur toutes les routes
✅ **Templates** : Fonctions de vérification intégrées
✅ **Sécurité** : HttpOnly, SameSite, HTTPS ready

**Le système de contrôle d'accès est complet et prêt pour la production !** 🎉

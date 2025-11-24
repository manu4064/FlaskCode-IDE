# 🎯 Guide du Gestionnaire d'Import - Règles de Sécurité & Analyse

## ✅ Fonctionnalités Complètes

Vous pouvez maintenant **gérer complètement** vos règles de sécurité et d'analyse via l'interface web!

### 📥 Importer des Règles

**3 méthodes d'import disponibles:**

1. **Import depuis URL** (Onglet "Sources Web")
   - Entrez l'URL d'un fichier JSON
   - Choisissez le type (Sécurité ou Analyse)
   - Cliquez sur "Télécharger"

2. **Import depuis fichier local** (Bouton "Importer")
   - Cliquez sur "Importer" dans l'onglet Règles de Sécurité ou Analyse
   - Sélectionnez un fichier JSON local
   - Les règles sont automatiquement importées

3. **Import depuis sources configurées**
   - Configurez vos sources dans l'onglet "Sources Web"
   - Cliquez sur "Importer" pour chaque source activée

### 🌐 Gérer les Sources

**Dans l'onglet "Sources Web":**

#### Ajouter une Source
1. Cliquez sur "Ajouter une Source"
2. Remplissez:
   - **Nom**: Ex: "OWASP Top 10"
   - **Type**: Sécurité ou Analyse
   - **URL**: (optionnel) URL du fichier JSON
   - **Description**: Description de la source
   - **Activée**: Cochez pour activer
3. Cliquez sur "Sauvegarder"

#### Éditer une Source
1. Cliquez sur "Éditer" sur la source
2. Modifiez les informations
3. Cliquez sur "Sauvegarder"

#### Activer/Désactiver une Source
- Cliquez sur "Activer" ou "Désactiver"
- Les sources désactivées ne peuvent pas être importées

#### Supprimer une Source
- Cliquez sur "Supprimer"
- Confirmez la suppression

### 🗑️ Supprimer des Règles

**Suppression individuelle:**
1. Allez dans l'onglet "Règles de Sécurité" ou "Règles d'Analyse"
2. Cliquez sur "Supprimer" sur la règle à supprimer
3. Confirmez

**Suppression via API:**
```bash
# Supprimer une règle de sécurité
curl -X DELETE http://localhost:5001/api/security/rules/SEC-001

# Supprimer un pattern d'analyse
curl -X DELETE http://localhost:5001/api/analysis/patterns/ANA-001
```

### ➕ Ajouter des Règles Manuellement

**Ajouter une règle de sécurité:**
1. Cliquez sur "Ajouter une Règle"
2. Remplissez:
   - ID (ex: SEC-100)
   - Nom
   - Sévérité (Critique, Élevé, Moyen, Bas)
   - Pattern (regex)
   - Description
   - Recommandation
3. Cliquez sur "Sauvegarder"

**Ajouter un pattern d'analyse:**
1. Cliquez sur "Ajouter un Pattern"
2. Remplissez:
   - ID (ex: ANA-100)
   - Nom
   - Sévérité (Erreur, Avertissement, Info)
   - Pattern (regex)
   - Catégorie
3. Cliquez sur "Sauvegarder"

## 🌐 API REST Complète

### Sources

```bash
# Récupérer toutes les sources
GET /api/sources

# Ajouter une source
POST /api/sources
Content-Type: application/json
{
  "name": "Ma Source",
  "type": "security",
  "url": "https://example.com/rules.json",
  "description": "Description",
  "enabled": true
}

# Mettre à jour une source
PUT /api/sources/0
Content-Type: application/json
{
  "name": "Nouveau nom",
  "enabled": false
}

# Activer/Désactiver une source
POST /api/sources/0/toggle

# Supprimer une source
DELETE /api/sources/0
```

### Règles

```bash
# Supprimer une règle de sécurité
DELETE /api/security/rules/SEC-001

# Supprimer un pattern d'analyse
DELETE /api/analysis/patterns/ANA-001

# Import rapide depuis URL
POST /api/import/quick
Content-Type: application/json
{
  "type": "security",
  "url": "https://example.com/rules.json"
}
```

## 📊 État Actuel

Vous avez actuellement:
- ✅ **45 règles de sécurité**
- ✅ **68 patterns d'analyse**
- ✅ **5 sources configurées**

## 🚀 Utilisation Rapide

### Scénario 1: Importer depuis une URL

1. Allez dans "Gestionnaire de Sécurité"
2. Onglet "Sources Web"
3. Section "Mise à Jour Rapide depuis URL"
4. Entrez l'URL: `https://example.com/security-rules.json`
5. Choisissez le type: "Sécurité"
6. Cliquez sur "Télécharger"

### Scénario 2: Ajouter une source permanente

1. Onglet "Sources Web"
2. Cliquez sur "Ajouter une Source"
3. Remplissez les informations
4. Cliquez sur "Sauvegarder"
5. Cliquez sur "Importer" pour importer les règles

### Scénario 3: Supprimer des règles obsolètes

1. Onglet "Règles de Sécurité"
2. Trouvez la règle à supprimer
3. Cliquez sur "Supprimer"
4. Confirmez

### Scénario 4: Désactiver temporairement une source

1. Onglet "Sources Web"
2. Trouvez la source
3. Cliquez sur "Désactiver"
4. La source reste configurée mais ne peut plus être importée

## ✨ Avantages

✅ **Interface complète** - Tout gérable depuis le navigateur  
✅ **Import flexible** - URL, fichier local, ou sources configurées  
✅ **Gestion des sources** - Ajouter, éditer, activer/désactiver, supprimer  
✅ **Suppression ciblée** - Par ID ou via l'interface  
✅ **API REST** - Automatisation possible  
✅ **Validation automatique** - Les règles sont validées à l'import  
✅ **Pas de ligne de commande** - Tout dans l'interface web  

## 🎯 Résultat

**Vous pouvez maintenant:**
- ✅ Lancer des imports depuis l'interface web
- ✅ Modifier les sources de données
- ✅ Ajouter/enlever des sources
- ✅ Supprimer des imports spécifiques
- ✅ Activer/désactiver des sources
- ✅ Tout gérer sans ligne de commande

**Le gestionnaire est 100% opérationnel dans l'interface web!** 🎉

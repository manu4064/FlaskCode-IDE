# 🌐 Sources Web de Sécurité - Mise à Jour Automatique

## ✅ Corrections & Ajouts

### 1. **Chargement des Règles Corrigé** ✅
- Route GET `/security/rules` corrigée
- Extraction correcte des règles depuis le JSON
- Route POST mise à jour pour accepter du JSON

### 2. **Nouvel Onglet "Sources Web"** ✅
- Interface pour mettre à jour depuis une URL
- Gestion des sources configurées
- Téléchargement automatique des règles

---

## 🚀 Fonctionnalités

### Mise à Jour Rapide depuis URL

**Interface :**
```
┌─────────────────────────────────────────────────────────┐
│ URL du fichier JSON: [https://example.com/rules.json]  │
│ Type de règles: [Sécurité ▼]                           │
│ [Télécharger]                                           │
└─────────────────────────────────────────────────────────┘
```

**Utilisation :**
1. Entrer l'URL d'un fichier JSON de règles
2. Sélectionner le type (Sécurité ou Analyse)
3. Cliquer sur "Télécharger"
4. Les règles sont importées automatiquement

### Sources Configurées

**Sources par défaut :**
- **OWASP Top 10** : Règles basées sur OWASP
- **Python Security (Bandit)** : Règles de sécurité Python
- **Custom Rules** : URL personnalisée

**Actions :**
- Voir les sources disponibles
- Mettre à jour depuis une source
- Activer/Désactiver des sources

---

## 🔌 API Backend

### Routes Ajoutées

```
POST /security/update-from-url
  → Télécharge et importe des règles depuis une URL
  Body: { "url": "...", "type": "security|analysis" }

GET /security/sources
  → Récupère les sources configurées

POST /security/sources
  → Sauvegarde les sources configurées
```

---

## 📋 Format JSON Attendu

### Pour les Règles de Sécurité

```json
{
  "rules": [
    {
      "id": "RULE_ID",
      "name": "Nom de la règle",
      "severity": "critical|high|medium|low",
      "pattern": "regex_pattern",
      "description": "Description",
      "recommendation": "Recommandation"
    }
  ],
  "last_updated": "2025-01-01T00:00:00"
}
```

### Pour les Règles d'Analyse

```json
{
  "patterns": [
    {
      "id": "PATTERN_ID",
      "name": "Nom du pattern",
      "severity": "error|warning|info",
      "pattern": "regex_pattern",
      "category": "syntax|runtime|import|style|documentation|maintenance"
    }
  ],
  "last_updated": "2025-01-01T00:00:00"
}
```

---

## 🧪 Test

### 1. Accéder à l'Onglet Sources Web
```
Menu → Sécurité → Sources Web
```

### 2. Tester la Mise à Jour Rapide
```
1. Entrer une URL de test
2. Sélectionner "Sécurité"
3. Cliquer sur "Télécharger"
4. Vérifier le résultat
```

### 3. Vérifier les Règles Importées
```
1. Aller sur "Règles de Sécurité"
2. Vérifier que les nouvelles règles apparaissent
```

---

## 💡 Exemples d'URLs

### URLs de Test (Exemples)

```
# Règles OWASP (exemple)
https://raw.githubusercontent.com/OWASP/Top10/master/rules.json

# Règles Python Security (exemple)
https://raw.githubusercontent.com/PyCQA/bandit/master/rules.json

# Votre propre serveur
https://votre-serveur.com/security-rules.json
```

---

## 🔒 Sécurité

### Validation

- ✅ Vérification du format JSON
- ✅ Timeout de 30 secondes
- ✅ Gestion des erreurs de connexion
- ✅ Validation du type de règles

### Recommandations

1. **Utiliser HTTPS** pour les URLs
2. **Vérifier la source** avant d'importer
3. **Tester** sur un environnement de dev d'abord
4. **Sauvegarder** les règles actuelles avant mise à jour

---

## 📁 Fichiers Créés

```
flaskcode/security_sources.json  (créé automatiquement)
```

---

## ✨ Avantages

1. **Mise à Jour Facile**
   - Un clic pour importer
   - Pas besoin de modifier manuellement

2. **Sources Centralisées**
   - Règles maintenues par la communauté
   - Toujours à jour

3. **Flexibilité**
   - URL personnalisée
   - Plusieurs sources possibles

4. **Traçabilité**
   - Source URL sauvegardée
   - Date de mise à jour enregistrée

---

## 🎯 Workflow Recommandé

### Mise à Jour Quotidienne

```
1. Aller sur Sécurité → Sources Web
2. Cliquer sur "Mettre à jour" pour chaque source
3. Vérifier les nouvelles règles
4. Tester l'analyse sur votre code
```

### Ajout de Source Personnalisée

```
1. Créer un fichier JSON avec vos règles
2. Héberger sur un serveur accessible
3. Ajouter l'URL dans "Mise à Jour Rapide"
4. Télécharger les règles
```

---

## 🎊 C'est Prêt !

**Testez maintenant :**
1. Menu → Sécurité
2. Onglet "Sources Web"
3. Entrez une URL et téléchargez !

Les règles de sécurité se chargent maintenant correctement et vous pouvez les mettre à jour depuis le web ! 🚀

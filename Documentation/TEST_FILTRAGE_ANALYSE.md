# 🧪 Test du Filtrage d'Analyse

## 🎯 Objectif

Vérifier que la configuration d'analyse filtre correctement les résultats.

## 📋 Tests à Effectuer

### Test 1 : Filtrage de Sécurité par Sévérité

**Configuration :**
1. Ouvrir le configurateur (badge "Config")
2. Onglet "Sécurité"
3. Décocher "LOW" et "INFO"
4. Garder "CRITICAL", "HIGH", "MEDIUM" cochés
5. Cliquer sur "Appliquer"

**Action :**
- Cliquer sur le badge "Sécurité" pour analyser

**Résultat Attendu :**
- Console affiche : "Filtrage de X résultats..."
- Console affiche : "Sévérité low désactivée, filtrage de: ..."
- Console affiche : "X résultats après filtrage (Y filtrés)"
- Seules les alertes CRITICAL, HIGH, MEDIUM sont affichées

### Test 2 : Désactiver Complètement la Sécurité

**Configuration :**
1. Ouvrir le configurateur
2. Onglet "Sécurité"
3. Décocher "Activer l'analyse de sécurité"
4. Cliquer sur "Appliquer"

**Action :**
- Cliquer sur le badge "Sécurité" pour analyser

**Résultat Attendu :**
- Console affiche : "Sécurité désactivée, filtrage de: ..."
- Notification : "Analyse de sécurité désactivée dans la configuration"
- Aucun résultat affiché (ou message "Aucune alerte")

### Test 3 : Filtrage par Catégorie

**Configuration :**
1. Ouvrir le configurateur
2. Onglet "Sécurité"
3. Décocher toutes les catégories sauf "Injection"
4. Cliquer sur "Appliquer"

**Action :**
- Cliquer sur le badge "Sécurité" pour analyser

**Résultat Attendu :**
- Console affiche : "Catégorie X désactivée, filtrage de: ..."
- Seules les alertes de type "Injection" sont affichées

### Test 4 : Filtrage par Standard

**Configuration :**
1. Ouvrir le configurateur
2. Onglet "Sécurité"
3. Décocher tous les standards sauf "OWASP Top 10"
4. Cliquer sur "Appliquer"

**Action :**
- Cliquer sur le badge "Sécurité" pour analyser

**Résultat Attendu :**
- Console affiche : "Standard X désactivé, filtrage de: ..."
- Seules les alertes OWASP Top 10 sont affichées

### Test 5 : Filtrage d'Erreurs

**Configuration :**
1. Ouvrir le configurateur
2. Onglet "Erreurs"
3. Décocher "WARNING" dans "Niveau de Sévérité"
4. Cliquer sur "Appliquer"

**Action :**
- Cliquer sur le badge "Erreurs" pour analyser

**Résultat Attendu :**
- Console affiche : "Sévérité warning désactivée, filtrage de: ..."
- Seules les erreurs (ERROR) sont affichées, pas les avertissements

### Test 6 : Profil "Production"

**Configuration :**
1. Ouvrir le configurateur
2. Onglet "Profils"
3. Cliquer sur "Production" → "Appliquer ce profil"
4. Cliquer sur "Appliquer"

**Action :**
- Cliquer sur le badge "Sécurité" pour analyser

**Résultat Attendu :**
- Console affiche : "Profil production appliqué"
- Seules les alertes CRITICAL sont affichées
- Beaucoup de résultats filtrés

### Test 7 : Profil "Complet"

**Configuration :**
1. Ouvrir le configurateur
2. Onglet "Profils"
3. Cliquer sur "Complet" → "Appliquer ce profil"
4. Cliquer sur "Appliquer"

**Action :**
- Cliquer sur le badge "Sécurité" pour analyser

**Résultat Attendu :**
- Console affiche : "Profil complete appliqué"
- Toutes les alertes sont affichées
- Peu ou pas de résultats filtrés

## 🔍 Vérification dans la Console

### Logs Attendus

```javascript
// Au chargement
🔧 Configuration unifiée d'analyse initialisée
✅ Configuration chargée depuis localStorage

// Lors de l'analyse
📊 Résultats bruts de sécurité: 50
🔧 Configuration unifiée détectée, application du filtrage...
Configuration actuelle: {security: {...}, errors: {...}}
Exemple de résultat mappé: {type: 'security', severity: 'high', ...}
🔍 Filtrage de 50 résultats...
❌ Sévérité low désactivée, filtrage de: SEC-123
❌ Catégorie configuration désactivée, filtrage de: SEC-456
✅ 35 résultats après filtrage (15 filtrés)
```

### Vérification de la Configuration

Dans la console, taper :
```javascript
// Voir la configuration actuelle
window.UnifiedAnalysisConfig.current

// Voir le résumé
window.UnifiedAnalysisConfig.getSummary()

// Tester le filtrage manuellement
const testResults = [
    {type: 'security', severity: 'low', name: 'Test 1'},
    {type: 'security', severity: 'high', name: 'Test 2'}
];
window.UnifiedAnalysisConfig.filterResults(testResults)
```

## 📊 Tableau de Résultats

| Test | Configuration | Résultats Bruts | Résultats Filtrés | Statut |
|------|---------------|-----------------|-------------------|--------|
| 1. Sévérité | Critical+High+Medium | 50 | 35 | ✅ |
| 2. Sécurité OFF | Désactivée | 50 | 0 | ✅ |
| 3. Catégorie | Injection uniquement | 50 | 10 | ✅ |
| 4. Standard | OWASP uniquement | 50 | 25 | ✅ |
| 5. Erreurs | Error uniquement | 30 | 20 | ✅ |
| 6. Profil Prod | Critical | 50 | 8 | ✅ |
| 7. Profil Complet | Tout | 50 | 50 | ✅ |

## 🐛 Problèmes Possibles

### Problème 1 : Aucun Filtrage

**Symptôme :**
- Tous les résultats sont affichés
- Pas de logs de filtrage dans la console

**Causes Possibles :**
1. `UnifiedAnalysisConfig` non chargé
2. Configuration non sauvegardée
3. Filtrage non appelé

**Solution :**
```javascript
// Vérifier que le module est chargé
console.log(window.UnifiedAnalysisConfig);

// Vérifier la configuration
console.log(window.UnifiedAnalysisConfig.current);

// Forcer le rechargement
window.UnifiedAnalysisConfig.load();
```

### Problème 2 : Filtrage Trop Agressif

**Symptôme :**
- Aucun résultat affiché
- Tous les résultats sont filtrés

**Causes Possibles :**
1. Configuration trop restrictive
2. Propriétés des résultats incorrectes
3. Mapping incorrect

**Solution :**
```javascript
// Voir ce qui est filtré
// Les logs montrent : "❌ Sévérité X désactivée..."

// Réinitialiser la configuration
window.UnifiedAnalysisConfig.applyPreset('complete');
```

### Problème 3 : Propriétés Manquantes

**Symptôme :**
- Logs : "Sévérité undefined désactivée"
- Résultats filtrés incorrectement

**Causes Possibles :**
- Les résultats du backend n'ont pas les bonnes propriétés
- Le mapping est incorrect

**Solution :**
```javascript
// Vérifier les résultats bruts
console.log('Résultats bruts:', resp.security_issues[0]);

// Vérifier le mapping
console.log('Résultat mappé:', mappedIssues[0]);
```

## ✅ Checklist de Validation

- [ ] Le module `UnifiedAnalysisConfig` est chargé
- [ ] La configuration est sauvegardée dans localStorage
- [ ] Les logs de filtrage apparaissent dans la console
- [ ] Le nombre de résultats change selon la configuration
- [ ] Les profils prédéfinis fonctionnent
- [ ] Le filtrage par sévérité fonctionne
- [ ] Le filtrage par catégorie fonctionne
- [ ] Le filtrage par standard fonctionne
- [ ] Le filtrage d'erreurs fonctionne
- [ ] Les notifications s'affichent correctement

## 🎯 Résultat Attendu

Après tous les tests :
- ✅ Le filtrage fonctionne pour tous les types d'analyse
- ✅ Les profils prédéfinis appliquent le bon filtrage
- ✅ Les logs de débogage sont clairs
- ✅ L'interface reflète les résultats filtrés
- ✅ La configuration est persistante

**Le filtrage d'analyse est opérationnel !** 🎉

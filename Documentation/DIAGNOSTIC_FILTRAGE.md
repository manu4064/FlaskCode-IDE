# 🔍 Diagnostic du Filtrage

## Problème Constaté

D'après les captures d'écran :
- Configuration : CRITICAL et HIGH cochés, MEDIUM et LOW décochés
- Résultats affichés : Contiennent toujours des alertes MEDIUM et LOW
- **Le filtrage ne s'applique pas**

## 🧪 Tests de Diagnostic

### Test 1 : Vérifier que UnifiedAnalysisConfig est chargé

Ouvrir la console (F12) et taper :
```javascript
console.log('UnifiedAnalysisConfig:', window.UnifiedAnalysisConfig);
console.log('Configuration:', window.UnifiedAnalysisConfig.current);
```

**Résultat attendu :**
```javascript
UnifiedAnalysisConfig: {current: {...}, load: f, save: f, ...}
Configuration: {security: {enabled: true, severity: {...}}, ...}
```

**Si undefined :**
- Le script `unified-analysis-config.js` n'est pas chargé
- Vérifier que le script est bien inclus dans index.html

### Test 2 : Vérifier la configuration de sécurité

```javascript
console.log('Sécurité activée?', window.UnifiedAnalysisConfig.current.security.enabled);
console.log('Sévérités:', window.UnifiedAnalysisConfig.current.security.severity);
```

**Résultat attendu :**
```javascript
Sécurité activée? true
Sévérités: {critical: true, high: true, medium: false, low: false, info: false}
```

### Test 3 : Tester le filtrage manuellement

```javascript
// Créer des résultats de test
const testResults = [
    {id: 'TEST-1', severity: 'critical', name: 'Test Critical'},
    {id: 'TEST-2', severity: 'high', name: 'Test High'},
    {id: 'TEST-3', severity: 'medium', name: 'Test Medium'},
    {id: 'TEST-4', severity: 'low', name: 'Test Low'}
];

// Tester le filtrage
const filtered = window.UnifiedAnalysisConfig.filterResults(
    testResults.map(r => ({...r, type: 'security'}))
);

console.log('Résultats filtrés:', filtered);
console.log('Nombre:', filtered.length, '/', testResults.length);
```

**Résultat attendu :**
```javascript
Résultats filtrés: [
    {id: 'TEST-1', severity: 'critical', ...},
    {id: 'TEST-2', severity: 'high', ...}
]
Nombre: 2 / 4
```

### Test 4 : Vérifier les logs lors de l'analyse

1. Ouvrir la console
2. Cliquer sur le badge "Sécurité"
3. Observer les logs

**Logs attendus :**
```
🚀 Démarrage de l'analyse de sécurité...
UnifiedAnalysisConfig disponible? true
✅ Configuration chargée: {security: {...}}
📊 Résultats bruts de sécurité: 50
🔧 Configuration unifiée détectée, application du filtrage...
🔍 Filtrage de 50 résultats de sécurité...
Config sécurité: {enabled: true, severity: {...}}
❌ Filtrage SEC-123: sévérité medium désactivée
❌ Filtrage SEC-456: sévérité low désactivée
✅ Conservé SEC-001: sévérité critical
✅ Résultats après filtrage: 25/50
```

**Si les logs ne s'affichent pas :**
- Le code n'est pas exécuté
- Vérifier que le fichier est bien chargé

### Test 5 : Forcer le rechargement de la configuration

```javascript
// Forcer le rechargement
window.UnifiedAnalysisConfig.load();

// Vérifier
console.log('Config après rechargement:', window.UnifiedAnalysisConfig.current);
```

### Test 6 : Modifier la configuration manuellement

```javascript
// Désactiver MEDIUM et LOW
window.UnifiedAnalysisConfig.current.security.severity.medium = false;
window.UnifiedAnalysisConfig.current.security.severity.low = false;

// Sauvegarder
window.UnifiedAnalysisConfig.save();

// Vérifier
console.log('Config sauvegardée:', window.UnifiedAnalysisConfig.current.security.severity);

// Relancer l'analyse
// Cliquer sur le badge "Sécurité"
```

## 🐛 Problèmes Possibles

### Problème 1 : Script non chargé

**Symptôme :**
```javascript
window.UnifiedAnalysisConfig // undefined
```

**Solution :**
Vérifier dans index.html que le script est inclus :
```html
<script src="{{ url_for('flaskcode.static', filename='js/unified-analysis-config.js') }}"></script>
```

### Problème 2 : Configuration non sauvegardée

**Symptôme :**
- Le modal se ferme
- Mais la configuration ne change pas

**Solution :**
Dans le modal, cliquer sur "Sauvegarder" avant "Appliquer"

### Problème 3 : Filtrage non appelé

**Symptôme :**
- Pas de logs de filtrage
- Tous les résultats affichés

**Solution :**
Vérifier que `filterSecurityResults()` est bien appelée dans `analyzeSecurityProject()`

### Problème 4 : Propriétés incorrectes

**Symptôme :**
```
❌ Filtrage undefined: sévérité undefined désactivée
```

**Solution :**
Les résultats du backend n'ont pas la propriété `severity`
Vérifier le mapping dans `analyzeSecurityProject()`

### Problème 5 : Cache du navigateur

**Symptôme :**
- Modifications non prises en compte
- Ancien code exécuté

**Solution :**
```
Ctrl + Shift + R (Windows/Linux)
Cmd + Shift + R (Mac)
```

## 🔧 Solution de Contournement

Si le filtrage ne fonctionne toujours pas, utiliser cette solution temporaire :

```javascript
// Dans la console, après l'analyse
// Filtrer manuellement les résultats affichés
$('.security-issue').each(function() {
    const severity = $(this).data('severity');
    if (severity === 'medium' || severity === 'low') {
        $(this).hide();
    }
});
```

## ✅ Checklist de Vérification

- [ ] `window.UnifiedAnalysisConfig` est défini
- [ ] `window.UnifiedAnalysisConfig.current` contient la config
- [ ] `security.severity.medium` est `false`
- [ ] `security.severity.low` est `false`
- [ ] Les logs de filtrage s'affichent
- [ ] `filterSecurityResults()` est appelée
- [ ] Le nombre de résultats change
- [ ] Les alertes MEDIUM/LOW ne s'affichent plus

## 📝 Rapport de Bug

Si le problème persiste, fournir ces informations :

1. **Configuration actuelle :**
```javascript
JSON.stringify(window.UnifiedAnalysisConfig.current, null, 2)
```

2. **Exemple de résultat brut :**
```javascript
// Premier résultat de l'analyse
console.log(resp.security_issues[0])
```

3. **Logs de la console :**
Copier tous les logs depuis "🚀 Démarrage..." jusqu'à "✅ Résultats..."

4. **Version du navigateur :**
Chrome/Firefox/Edge + version

**Avec ces informations, je pourrai identifier le problème exact !**

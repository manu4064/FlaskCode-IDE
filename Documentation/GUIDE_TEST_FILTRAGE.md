# 🧪 Guide de Test du Filtrage

## 🎯 Objectif

Vérifier que le filtrage de la modale de configuration de sécurité est correctement appliqué dans l'éditeur d'application.

## 📋 Prérequis

1. Serveur Flask en cours d'exécution
2. Application de test chargée dans l'éditeur
3. Console du navigateur ouverte (F12)

## 🔧 Test 1 : Fichier de Test Autonome

### Étape 1 : Ouvrir le Fichier de Test
```
Ouvrir dans le navigateur : test_filtrage_integration.html
```

### Étape 2 : Lancer les Tests Automatiques
1. Cliquer sur **"Lancer Tous les Tests"**
2. Vérifier que tous les tests passent ✅

### Étape 3 : Test Manuel
1. Cliquer sur **"Générer des Résultats de Test"**
   - Devrait afficher : 2 Critical, 2 High, 2 Medium, 2 Low
   
2. Cliquer sur **"Appliquer le Filtrage"**
   - Devrait afficher : 2 Critical, 2 High, 0 Medium, 0 Low
   
3. Cocher **"MEDIUM"** et cliquer sur **"Appliquer la Configuration"**
   - Les compteurs devraient se mettre à jour automatiquement
   - Devrait afficher : 2 Critical, 2 High, 2 Medium, 0 Low

### Résultat Attendu
```
✅ Configuration UnifiedAnalysisConfig existe
✅ Génération de résultats de test
✅ Filtrage avec config par défaut (CRITICAL + HIGH)
✅ Changement de configuration
✅ Déclenchement d'événement

📊 Résultats: 5 réussis, 0 échoués
🎉 Tous les tests sont passés !
```

## 🔧 Test 2 : Dans l'Éditeur d'Application

### Étape 1 : Charger une Application
1. Ouvrir FlaskCode
2. Charger une application (ex: `apps/demo_app/app.py`)

### Étape 2 : Lancer l'Analyse de Sécurité
1. Cliquer sur le badge **"Sécurité"** dans l'éditeur
2. Attendre la fin de l'analyse
3. Observer les logs dans la console :

```javascript
📊 Résultats bruts: 89 alertes
🔧 Filtrage selon configuration: {critical: true, high: true, medium: false, low: false}
✅ Filtrage appliqué: 89/89 (0 filtrés)
📊 Compteurs après filtrage: Critical=40, High=49, Medium=0, Low=0, Total=89
```

### Étape 3 : Ouvrir la Modale de Configuration
1. Cliquer sur l'icône **⚙️** (Configuration)
2. Aller dans l'onglet **"Sécurité"**
3. Vérifier l'état actuel :
   - ✅ CRITICAL
   - ✅ HIGH
   - ❌ MEDIUM
   - ❌ LOW

### Étape 4 : Modifier la Configuration
1. **Cocher** "MEDIUM"
2. Cliquer sur **"Appliquer"**
3. Observer les logs :

```javascript
🔄 Déclenchement de l'événement analysisConfigChanged depuis la modale
🔄 Configuration changée dans code-analyzer, mise à jour des résultats...
🔄 Réapplication du filtrage aux résultats de sécurité existants
🔍 Filtrage de 89 résultats de sécurité...
✅ Résultats après filtrage: XX/89
📊 Compteurs après filtrage: Critical=40, High=49, Medium=XX, Low=0, Total=XX
```

### Étape 5 : Vérifier l'Affichage
1. Les compteurs doivent refléter la nouvelle configuration
2. Les alertes MEDIUM doivent maintenant être visibles
3. Les alertes LOW ne doivent toujours pas être visibles

### Résultat Attendu
- **Avant** : 89 alertes (40 Critical + 49 High)
- **Après** : Plus de 89 alertes (40 Critical + 49 High + X Medium)
- **Logs** : Événement déclenché et filtrage réappliqué

## 🔧 Test 3 : Persistance

### Étape 1 : Modifier la Configuration
1. Ouvrir la modale
2. Cocher **"LOW"**
3. Cliquer sur **"Appliquer"**

### Étape 2 : Recharger la Page
```
Ctrl + Shift + R
```

### Étape 3 : Relancer l'Analyse
1. Cliquer sur le badge **"Sécurité"**
2. Vérifier que les alertes LOW sont visibles

### Résultat Attendu
La configuration est conservée après rechargement.

## 🔧 Test 4 : Profils Prédéfinis

### Étape 1 : Appliquer le Profil "Production"
1. Ouvrir la modale
2. Cliquer sur le profil **"Production"**
3. Observer les logs

### Étape 2 : Vérifier la Configuration
- ✅ CRITICAL uniquement
- ❌ HIGH, MEDIUM, LOW désactivés

### Étape 3 : Vérifier l'Affichage
- Seulement les alertes CRITICAL doivent être visibles
- Compteurs : Critical=40, High=0, Medium=0, Low=0

## 🐛 Débogage

### Vérifier la Configuration
```javascript
// Dans la console
console.log('Config:', window.UnifiedAnalysisConfig.current.security.severity);
```

### Vérifier l'Écouteur
```javascript
// Dans la console
$._data(document, 'events').analysisConfigChanged;
// Doit retourner un tableau avec au moins 1 écouteur
```

### Forcer le Filtrage
```javascript
// Dans la console
$(document).trigger('analysisConfigChanged', [window.UnifiedAnalysisConfig.current]);
```

### Vérifier les Résultats
```javascript
// Dans la console (si accessible)
console.log('Résultats bruts:', currentAnalysisResults.security.length);
console.log('Résultats filtrés:', filterSecurityResults(currentAnalysisResults.security).length);
```

## ✅ Checklist de Validation

### Fonctionnalités de Base
- [ ] La configuration est chargée au démarrage
- [ ] Les checkboxes reflètent la configuration
- [ ] Modifier une checkbox met à jour la configuration
- [ ] Cliquer sur "Appliquer" déclenche l'événement

### Filtrage
- [ ] Les compteurs reflètent la configuration
- [ ] L'affichage ne montre que les alertes activées
- [ ] Aucune alerte désactivée n'est visible
- [ ] Le filtrage est appliqué sans relancer l'analyse

### Réactivité
- [ ] Changer la config met à jour l'affichage immédiatement
- [ ] Les logs montrent le déclenchement de l'événement
- [ ] Les compteurs sont recalculés automatiquement

### Persistance
- [ ] La configuration est sauvegardée dans localStorage
- [ ] Recharger la page conserve la configuration
- [ ] Les résultats sont filtrés selon la config sauvegardée

### Profils
- [ ] Les profils prédéfinis fonctionnent
- [ ] Appliquer un profil met à jour l'affichage
- [ ] Les profils déclenchent l'événement

## 🎯 Résultat Final

Si tous les tests passent, le filtrage est **complètement intégré** et **opérationnel** ! 🎉

### Ce qui fonctionne maintenant :
1. ✅ Filtrage immédiat lors de l'affichage
2. ✅ Filtrage des compteurs
3. ✅ Réactivité aux changements de configuration
4. ✅ Persistance de la configuration
5. ✅ Profils prédéfinis
6. ✅ Événements synchronisés entre composants

### Ce qui ne nécessite plus de relancer l'analyse :
- Changer la sévérité
- Changer les catégories
- Changer les standards
- Appliquer un profil

**Le filtrage est maintenant transparent et réactif !** 🚀

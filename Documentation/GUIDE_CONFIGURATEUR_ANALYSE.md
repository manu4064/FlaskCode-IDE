# 🔧 Guide du Configurateur d'Analyse de Sécurité

## Vue d'ensemble

Le **Configurateur d'Analyse de Sécurité** vous permet de personnaliser entièrement la façon dont vos applications sont analysées. Vous pouvez filtrer les alertes, choisir les règles actives, et adapter l'analyse à votre contexte.

## 🎯 Accès au Configurateur

1. Allez sur **http://localhost:5000/security-manager**
2. Cliquez sur l'onglet **"Configuration Sécurité"**
3. Cliquez sur le bouton **"Configurateur d'Analyse de Sécurité"**

## 📋 Les 4 Onglets du Configurateur

### 1. 🔍 Filtres d'Analyse

Personnalisez quelles alertes vous souhaitez détecter :

#### Filtres par Sévérité
- ☑️ **CRITICAL** - Alertes critiques (sécurité maximale)
- ☑️ **HIGH** - Alertes haute priorité
- ☑️ **MEDIUM** - Alertes moyenne priorité
- ☐ **LOW** - Alertes basse priorité
- ☐ **INFO** - Alertes informatives

#### Filtres par Catégorie
- ☑️ **Injection** - SQL, NoSQL, LDAP
- ☑️ **Authentification** - Problèmes d'auth
- ☑️ **Cryptographie** - Chiffrement faible
- ☑️ **XSS** - Cross-Site Scripting
- ☑️ **Contrôle d'Accès** - Permissions
- ☐ **Configuration** - Paramètres

#### Filtres par Standard
- ☑️ **OWASP Top 10** - Les 10 vulnérabilités les plus critiques
- ☑️ **OWASP Complete** - Toutes les règles OWASP
- ☑️ **SANS Top 25** - Les 25 erreurs les plus dangereuses
- ☐ **SANS Complete** - Toutes les règles SANS
- ☑️ **CERT Secure Coding** - Standards CERT
- ☐ **CERT Complete** - Toutes les règles CERT
- ☐ **PCI-DSS** - Conformité paiement
- ☐ **CWE Top 25** - Common Weakness Enumeration

### 2. 📝 Sélection des Règles

Choisissez manuellement les règles à activer :

- **Recherche** : Filtrez par nom, ID ou description
- **Tout sélectionner** : Active toutes les règles
- **Tout désélectionner** : Désactive toutes les règles
- **Sélection individuelle** : Cochez les règles une par une

Chaque règle affiche :
- Badge de sévérité (CRITICAL, HIGH, etc.)
- Nom de la règle
- ID et description

### 3. ⚙️ Options Avancées

#### Options d'Analyse

**Profondeur d'analyse**
- **Rapide** : Règles critiques uniquement (⚡ très rapide)
- **Standard** : Critical + High (🚀 recommandé)
- **Approfondie** : Toutes les règles (🐢 complet)
- **Personnalisée** : Selon vos filtres

**Types de fichiers**
- ☑️ Python (.py)
- ☑️ JavaScript (.js)
- ☐ HTML (.html)
- ☐ CSS (.css)

**Options supplémentaires**
- ☑️ Arrêter sur la première alerte critique
- ☑️ Inclure les recommandations de correction

#### Rapport d'Analyse

**Format de sortie**
- **HTML** : Interface web (par défaut)
- **JSON** : Pour API
- **CSV** : Pour export Excel
- **PDF** : Rapport imprimable

**Contenu du rapport**
- ☑️ Inclure les statistiques
- ☐ Inclure les extraits de code
- ☑️ Grouper par sévérité

### 4. 🎯 Profils Prédéfinis

Configurations prêtes à l'emploi pour différents contextes :

#### 🟢 Développement
- **Pour** : Développement quotidien
- **Inclut** : Critical + High
- **Standards** : OWASP Top 10, SANS Top 25
- **Vitesse** : ⚡ Rapide
- **Usage** : Vérifications pendant le développement

#### 🟠 Audit de Sécurité
- **Pour** : Audit complet
- **Inclut** : Toutes les sévérités
- **Standards** : Tous les standards
- **Vitesse** : 🐢 Approfondie
- **Usage** : Audit de sécurité complet avant release

#### 🔴 Production
- **Pour** : Déploiement production
- **Inclut** : Critical uniquement
- **Standards** : OWASP, PCI-DSS
- **Vitesse** : ⚡⚡ Très rapide
- **Usage** : Vérification rapide avant déploiement

#### 🔵 Conformité
- **Pour** : Conformité réglementaire
- **Inclut** : Critical + High + Medium
- **Standards** : PCI-DSS, CERT, CWE
- **Vitesse** : 🚀 Standard
- **Usage** : Vérification de conformité (banque, santé, etc.)

#### 🟣 Apprentissage
- **Pour** : Formation et apprentissage
- **Inclut** : Toutes les sévérités
- **Standards** : Tous avec explications
- **Vitesse** : 📚 Détaillée
- **Usage** : Formation des développeurs

#### ⚪ Personnalisé
- **Pour** : Configuration sur mesure
- **Inclut** : Selon vos choix
- **Standards** : Sélection manuelle
- **Vitesse** : ⚙️ Variable
- **Usage** : Besoins spécifiques

## 🚀 Utilisation

### Scénario 1 : Développement Quotidien

1. Ouvrir le configurateur
2. Aller dans **"Profils Prédéfinis"**
3. Cliquer sur **"Développement"** → **"Appliquer ce profil"**
4. Cliquer sur **"Lancer l'Analyse"**

**Résultat** : Analyse rapide des problèmes critiques et élevés

### Scénario 2 : Avant Déploiement Production

1. Ouvrir le configurateur
2. Aller dans **"Profils Prédéfinis"**
3. Cliquer sur **"Production"** → **"Appliquer ce profil"**
4. Cliquer sur **"Lancer l'Analyse"**

**Résultat** : Vérification ultra-rapide des vulnérabilités critiques

### Scénario 3 : Audit de Sécurité Complet

1. Ouvrir le configurateur
2. Aller dans **"Profils Prédéfinis"**
3. Cliquer sur **"Audit de Sécurité"** → **"Appliquer ce profil"**
4. Aller dans **"Options Avancées"**
5. Cocher **"Inclure les extraits de code"**
6. Cliquer sur **"Lancer l'Analyse"**

**Résultat** : Rapport détaillé avec toutes les vulnérabilités

### Scénario 4 : Configuration Personnalisée

1. Ouvrir le configurateur
2. Aller dans **"Filtres d'Analyse"**
3. Sélectionner les sévérités souhaitées
4. Sélectionner les standards souhaités
5. Aller dans **"Sélection des Règles"**
6. Rechercher et sélectionner des règles spécifiques
7. Aller dans **"Options Avancées"**
8. Configurer les options
9. Cliquer sur **"Sauvegarder Configuration"**
10. Cliquer sur **"Lancer l'Analyse"**

**Résultat** : Analyse sur mesure selon vos besoins

## 💾 Sauvegarde de Configuration

Votre configuration est automatiquement sauvegardée dans le navigateur (localStorage).

**Pour sauvegarder manuellement** :
1. Configurez vos paramètres
2. Cliquez sur **"Sauvegarder Configuration"**

**Pour réutiliser** :
- La configuration est automatiquement rechargée à l'ouverture du configurateur

## 👁️ Aperçu

Avant de lancer l'analyse, vous pouvez prévisualiser :

1. Cliquez sur **"Aperçu"**
2. Consultez :
   - Nombre de règles actives
   - Temps estimé
   - Sévérités incluses
   - Standards inclus

## 📊 Exemples de Filtrage

### Exemple 1 : Seulement les Injections SQL Critiques

**Filtres d'Analyse** :
- Sévérité : ☑️ CRITICAL
- Catégorie : ☑️ Injection
- Standard : ☑️ OWASP

**Résultat** : ~5-10 règles actives

### Exemple 2 : Conformité PCI-DSS

**Filtres d'Analyse** :
- Sévérité : ☑️ CRITICAL, ☑️ HIGH, ☑️ MEDIUM
- Standard : ☑️ PCI-DSS

**Résultat** : ~30-50 règles actives

### Exemple 3 : Tout sauf les Infos

**Filtres d'Analyse** :
- Sévérité : ☑️ CRITICAL, ☑️ HIGH, ☑️ MEDIUM, ☑️ LOW
- Tous les standards

**Résultat** : ~200-300 règles actives

## 🎓 Bonnes Pratiques

### En Développement
- Utilisez le profil **"Développement"**
- Activez **"Arrêter sur la première alerte critique"**
- Analysez à chaque commit

### Avant Release
- Utilisez le profil **"Audit de Sécurité"**
- Incluez les extraits de code
- Générez un rapport PDF

### En Production
- Utilisez le profil **"Production"**
- Analysez avant chaque déploiement
- Automatisez avec CI/CD

### Pour la Conformité
- Utilisez le profil **"Conformité"**
- Activez les standards requis (PCI-DSS, etc.)
- Conservez les rapports

## 🔧 Intégration avec l'Analyse

Le configurateur s'intègre avec :
- **Analyse de projet** : Applique les filtres à l'analyse complète
- **Analyse de fichier** : Applique les filtres à un fichier
- **Analyse en temps réel** : Applique les filtres pendant l'édition

## 📈 Statistiques

Le configurateur affiche en temps réel :
- Nombre de règles sélectionnées
- Nombre de sévérités actives
- Nombre de standards actifs
- Temps d'analyse estimé

## ❓ FAQ

**Q : Puis-je sauvegarder plusieurs configurations ?**
R : Actuellement, une seule configuration est sauvegardée. Utilisez les profils prédéfinis pour différents contextes.

**Q : Les filtres s'appliquent-ils à toutes les analyses ?**
R : Oui, une fois sauvegardée, la configuration s'applique à toutes les analyses futures.

**Q : Puis-je créer mes propres profils ?**
R : Configurez manuellement et sauvegardez. Les profils personnalisés seront ajoutés dans une future version.

**Q : Que se passe-t-il si je ne sélectionne aucune règle ?**
R : Toutes les règles correspondant aux filtres seront utilisées.

**Q : Comment réinitialiser la configuration ?**
R : Appliquez le profil "Standard" ou videz le localStorage du navigateur.

## 🎯 Résumé

Le Configurateur d'Analyse de Sécurité vous permet de :

✅ **Filtrer** les alertes par sévérité, catégorie et standard
✅ **Sélectionner** manuellement les règles actives
✅ **Configurer** les options d'analyse et de rapport
✅ **Utiliser** des profils prédéfinis pour différents contextes
✅ **Sauvegarder** votre configuration
✅ **Prévisualiser** avant de lancer l'analyse

**Résultat** : Analyses sur mesure adaptées à vos besoins !

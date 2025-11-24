# 🛡️ Guide Complet PCI DSS - Développement d'Applications Conformes

## ✅ Import Réussi!

**113 règles de sécurité** dont **37 règles spécifiques PCI DSS 4.0**

## 📊 Couverture PCI DSS

Votre analyseur de code couvre maintenant les 12 exigences PCI DSS:

### Requirement 1: Install and Maintain a Firewall Configuration
- **PCI-1.1**: Network Security Configuration
  - Détecte l'écoute sur toutes les interfaces (0.0.0.0)
  - Recommande de limiter aux interfaces nécessaires

### Requirement 2: Do Not Use Vendor-Supplied Defaults
- **PCI-2.1**: Default Credentials
  - Détecte les identifiants par défaut (admin, root)
  - Exige le changement de tous les credentials par défaut
  
- **PCI-2.2**: Secure Configuration Standards
  - Détecte le mode debug en production
  - Exige la désactivation du debug
  
- **PCI-2.3**: Encrypted Admin Access
  - Détecte les accès admin non chiffrés (telnet, FTP, HTTP)
  - Exige SSH, SFTP, HTTPS

### Requirement 3: Protect Stored Cardholder Data ⭐ CRITIQUE
- **PCI-3.1**: Cardholder Data Storage
  - Détecte le stockage de numéros de carte
  - Recommande la tokenisation
  
- **PCI-3.2**: No Sensitive Authentication Data ⭐ CRITIQUE
  - Détecte le stockage de CVV/CVC
  - **INTERDIT** de stocker le CVV après autorisation
  
- **PCI-3.3**: Mask PAN Display
  - Détecte l'affichage non masqué du PAN
  - Exige le masquage (4 derniers chiffres seulement)
  
- **PCI-3.4**: Encryption at Rest ⭐ CRITIQUE
  - Détecte l'écriture de données de paiement sans chiffrement
  - Exige AES-256 minimum
  
- **PCI-3.5**: Key Management ⭐ CRITIQUE
  - Détecte les clés de chiffrement en dur
  - Exige un HSM ou gestionnaire de clés

### Requirement 4: Encrypt Transmission of Cardholder Data ⭐ CRITIQUE
- **PCI-4.1**: Encryption in Transit
  - Détecte les transmissions HTTP de données de paiement
  - Exige HTTPS/TLS 1.2+
  
- **PCI-4.2**: No Unencrypted PAN
  - Détecte l'envoi de PAN par email/SMS/log
  - **INTERDIT** d'envoyer le PAN non chiffré
  
- **PCI-4.3**: Strong Cryptography TLS
  - Détecte SSL/TLS obsolètes (SSLv2, SSLv3, TLS 1.0/1.1)
  - Exige TLS 1.2 ou TLS 1.3

### Requirement 5: Protect All Systems Against Malware
- **PCI-5.1**: File Upload Validation
  - Détecte les uploads sans validation
  - Exige validation de type, taille et scan antivirus

### Requirement 6: Develop and Maintain Secure Systems
- **PCI-6.1**: Security Patches
  - Détecte les versions obsolètes avec vulnérabilités
  - Exige les mises à jour de sécurité
  
- **PCI-6.2**: SQL Injection Prevention ⭐ CRITIQUE
  - Détecte les vulnérabilités SQL Injection
  - Exige les requêtes paramétrées
  
- **PCI-6.3**: XSS Prevention
  - Détecte les vulnérabilités XSS
  - Exige l'échappement des entrées et CSP
  
- **PCI-6.4**: Secure Development
  - Détecte eval/exec avec entrées utilisateur
  - Interdit l'exécution de code non sécurisée
  
- **PCI-6.5**: CSRF Protection
  - Détecte l'absence de protection CSRF
  - Exige des tokens CSRF

### Requirement 7: Restrict Access to Cardholder Data ⭐ CRITIQUE
- **PCI-7.1**: Access Control
  - Détecte les accès non restreints aux données de paiement
  - Exige RBAC (Role-Based Access Control)
  
- **PCI-7.2**: Least Privilege
  - Détecte les permissions trop permissives
  - Exige le principe du moindre privilège

### Requirement 8: Identify and Authenticate Access
- **PCI-8.1**: Unique User IDs
  - Détecte les comptes partagés
  - Exige un ID unique par utilisateur
  
- **PCI-8.2**: Strong Authentication ⭐ CRITIQUE
  - Détecte les comparaisons de mots de passe en clair
  - Exige bcrypt, argon2 ou PBKDF2
  
- **PCI-8.3**: Multi-Factor Authentication ⭐ CRITIQUE
  - Détecte l'absence de MFA pour l'admin
  - Exige MFA pour tous les accès administratifs
  
- **PCI-8.4**: Password Complexity
  - Détecte les mots de passe trop courts
  - Exige 8 caractères minimum (12+ recommandé)
  
- **PCI-8.5**: Session Management
  - Détecte les sessions sans timeout
  - Exige un timeout de 15 minutes d'inactivité

### Requirement 9: Restrict Physical Access
- **PCI-9.1**: Sensitive Data in Logs ⭐ CRITIQUE
  - Détecte les données sensibles dans les logs
  - **INTERDIT** de logger PAN, CVV, mots de passe

### Requirement 10: Track and Monitor All Access
- **PCI-10.1**: Audit Logging
  - Détecte l'absence de logging pour les transactions
  - Exige le logging de tous les accès aux données de carte
  
- **PCI-10.2**: Audit Trail
  - Détecte les erreurs non loggées
  - Exige le logging de toutes les erreurs
  
- **PCI-10.3**: Secure Audit Logs
  - Détecte les logs sans protection d'intégrité
  - Exige la protection contre la modification

### Requirement 11: Test Security Systems Regularly
- **PCI-11.1**: Security Testing
  - Détecte l'absence de tests de sécurité
  - Exige des tests automatisés

### Requirement 12: Maintain Security Policy
- **PCI-12.1**: Security Headers
  - Détecte les headers de sécurité manquants
  - Exige CSP, HSTS, X-Frame-Options
  
- **PCI-12.2**: Error Handling
  - Détecte l'exposition de stack traces
  - Interdit l'exposition de détails techniques

### Règles Additionnelles PCI DSS
- **PCI-EXT-1**: Data Retention
  - Politique de rétention des données
  
- **PCI-EXT-2**: Tokenization
  - Utilisation de la tokenisation
  
- **PCI-EXT-3**: Secure Random
  - Génération cryptographique de nombres aléatoires
  
- **PCI-EXT-4**: Rate Limiting
  - Protection contre les attaques par force brute
  
- **PCI-EXT-5**: Input Validation
  - Validation de toutes les entrées utilisateur

## 🎯 Exemples de Code Conforme PCI DSS

### ❌ NON CONFORME vs ✅ CONFORME

#### Stockage de Données de Carte (Req. 3)

```python
# ❌ NON CONFORME - Stockage du PAN complet
card_number = "4532123456789012"
db.save(card_number)

# ❌ NON CONFORME - Stockage du CVV (INTERDIT!)
cvv = "123"
db.save(cvv)

# ✅ CONFORME - Tokenisation
token = payment_gateway.tokenize(card_number)
db.save(token)  # Stocke uniquement le token

# ✅ CONFORME - Masquage pour affichage
masked_pan = "**** **** **** " + card_number[-4:]
print(masked_pan)  # Affiche: **** **** **** 9012
```

#### Transmission de Données (Req. 4)

```python
# ❌ NON CONFORME - HTTP
response = requests.post('http://payment.com/api', data={'card': card_number})

# ✅ CONFORME - HTTPS avec TLS 1.2+
response = requests.post('https://payment.com/api', 
                        data={'token': token},
                        verify=True)
```

#### Authentification (Req. 8)

```python
# ❌ NON CONFORME - Mot de passe en clair
if password == stored_password:
    login()

# ✅ CONFORME - Hash bcrypt
import bcrypt
if bcrypt.checkpw(password.encode(), stored_hash):
    login()

# ✅ CONFORME - MFA pour admin
@app.route('/admin')
@login_required
@mfa_required
def admin_panel():
    return render_template('admin.html')
```

#### Logging (Req. 9, 10)

```python
# ❌ NON CONFORME - Données sensibles dans les logs
logger.info(f"Payment: card={card_number}, cvv={cvv}")

# ✅ CONFORME - Logging sécurisé
logger.info(f"Payment: token={token}, last4={card_number[-4:]}, "
           f"user={user_id}, timestamp={timestamp}")
```

#### Contrôle d'Accès (Req. 7)

```python
# ❌ NON CONFORME - Pas de contrôle d'accès
@app.route('/payment/process')
def process_payment():
    return handle_payment()

# ✅ CONFORME - RBAC
@app.route('/payment/process')
@login_required
@role_required('payment_processor')
@rate_limit(limit=10, per=60)
def process_payment():
    return handle_payment()
```

#### Validation des Entrées (Req. 6)

```python
# ❌ NON CONFORME - Pas de validation
amount = request.form.get('amount')
process_payment(amount)

# ✅ CONFORME - Validation stricte
from decimal import Decimal, InvalidOperation

amount_str = request.form.get('amount', '')
try:
    amount = Decimal(amount_str)
    if amount <= 0 or amount > 10000:
        raise ValueError("Montant invalide")
    process_payment(amount)
except (InvalidOperation, ValueError) as e:
    logger.warning(f"Invalid amount: {e}")
    return jsonify({'error': 'Montant invalide'}), 400
```

## 📋 Checklist de Conformité PCI DSS

### Données de Carte
- [ ] ❌ Ne JAMAIS stocker le CVV/CVC après autorisation
- [ ] ❌ Ne JAMAIS stocker le code PIN
- [ ] ❌ Ne JAMAIS stocker les données de piste magnétique
- [ ] ✅ Utiliser la tokenisation pour le PAN
- [ ] ✅ Chiffrer le PAN au repos (AES-256)
- [ ] ✅ Masquer le PAN à l'affichage (4 derniers chiffres)
- [ ] ✅ Supprimer les données dès qu'elles ne sont plus nécessaires

### Transmission
- [ ] ✅ Utiliser HTTPS/TLS 1.2+ pour toutes les transmissions
- [ ] ✅ Vérifier les certificats SSL
- [ ] ❌ Ne JAMAIS envoyer le PAN par email/SMS
- [ ] ✅ Utiliser des protocoles sécurisés (SSH, SFTP)

### Authentification
- [ ] ✅ Hasher tous les mots de passe (bcrypt, argon2)
- [ ] ✅ Implémenter MFA pour les accès administratifs
- [ ] ✅ Exiger des mots de passe forts (8+ caractères)
- [ ] ✅ Implémenter un timeout de session (15 min)
- [ ] ✅ Assigner un ID unique à chaque utilisateur
- [ ] ✅ Implémenter un rate limiting

### Contrôle d'Accès
- [ ] ✅ Implémenter RBAC (Role-Based Access Control)
- [ ] ✅ Appliquer le principe du moindre privilège
- [ ] ✅ Restreindre l'accès aux données de carte
- [ ] ✅ Protéger les routes sensibles

### Logging & Monitoring
- [ ] ✅ Logger tous les accès aux données de carte
- [ ] ✅ Logger toutes les erreurs et exceptions
- [ ] ❌ Ne JAMAIS logger de données sensibles (PAN, CVV, mots de passe)
- [ ] ✅ Protéger les logs contre la modification
- [ ] ✅ Conserver les logs pendant 1 an minimum

### Développement Sécurisé
- [ ] ✅ Utiliser des requêtes paramétrées (SQL Injection)
- [ ] ✅ Échapper toutes les entrées (XSS)
- [ ] ✅ Implémenter des tokens CSRF
- [ ] ✅ Valider toutes les entrées utilisateur
- [ ] ✅ Maintenir les dépendances à jour
- [ ] ✅ Implémenter des tests de sécurité

### Configuration
- [ ] ✅ Désactiver le mode debug en production
- [ ] ✅ Changer tous les credentials par défaut
- [ ] ✅ Implémenter les headers de sécurité (CSP, HSTS)
- [ ] ❌ Ne JAMAIS exposer les stack traces
- [ ] ✅ Limiter les interfaces réseau

## 🚀 Utilisation de l'Analyseur

### Interface Web
1. Ouvrez: `http://localhost:5001`
2. Menu: "Gestionnaire de Sécurité"
3. Onglet: "Règles de Sécurité"
4. Filtrez par "PCI" pour voir les règles PCI DSS

### Analyse de Code
1. Ouvrez un fichier Python
2. L'analyseur détecte automatiquement les violations PCI DSS
3. Les violations critiques sont marquées en rouge
4. Cliquez sur une violation pour voir la recommandation

### Import des Règles
```bash
# Import manuel
python import_pcidss_rules.py

# Via l'interface web
# Cliquez sur "Mettre à Jour les Règles"
```

## 📊 Statistiques

- **113 règles totales**
- **37 règles PCI DSS spécifiques**
- **12 exigences PCI DSS couvertes**
- **15 règles critiques**
- **22 règles élevées**

## 🎓 Ressources PCI DSS

### Documentation Officielle
- PCI DSS 4.0: https://www.pcisecuritystandards.org/
- Guide de développement sécurisé: https://www.pcisecuritystandards.org/document_library

### Standards Complémentaires
- PA-DSS (Payment Application DSS)
- P2PE (Point-to-Point Encryption)
- Tokenization Guidelines

## ⚠️ Points Critiques à Retenir

### INTERDICTIONS ABSOLUES
1. ❌ **JAMAIS** stocker le CVV/CVC après autorisation
2. ❌ **JAMAIS** stocker le code PIN
3. ❌ **JAMAIS** stocker les données de piste magnétique complètes
4. ❌ **JAMAIS** envoyer le PAN par email/SMS non chiffré
5. ❌ **JAMAIS** logger le PAN, CVV ou mots de passe

### OBLIGATIONS CRITIQUES
1. ✅ Chiffrer le PAN au repos (AES-256)
2. ✅ Utiliser TLS 1.2+ pour toutes les transmissions
3. ✅ Implémenter MFA pour les accès administratifs
4. ✅ Logger tous les accès aux données de carte
5. ✅ Utiliser la tokenisation

## 🎉 Résultat

Votre environnement de développement est maintenant équipé pour créer des applications **conformes PCI DSS 4.0**!

Les 37 règles PCI DSS couvrent:
- ✅ Protection des données de carte
- ✅ Chiffrement en transit et au repos
- ✅ Authentification forte
- ✅ Contrôle d'accès
- ✅ Logging et monitoring
- ✅ Développement sécurisé
- ✅ Configuration sécurisée

**Votre code sera analysé en temps réel pour garantir la conformité PCI DSS!** 🛡️

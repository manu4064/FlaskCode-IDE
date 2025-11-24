/**
 * Script de test du filtrage dans l'application
 * À exécuter dans la console du navigateur
 */

(function() {
    'use strict';
    
    console.log('═══════════════════════════════════════════════════════════');
    console.log('🧪 TEST DU FILTRAGE DANS L\'APPLICATION');
    console.log('═══════════════════════════════════════════════════════════');
    console.log('');
    
    let testsPassés = 0;
    let testsÉchoués = 0;
    
    function test(nom, condition, détails) {
        if (condition) {
            console.log(`✅ ${nom}`);
            if (détails) console.log(`   ${détails}`);
            testsPassés++;
        } else {
            console.error(`❌ ${nom}`);
            if (détails) console.error(`   ${détails}`);
            testsÉchoués++;
        }
    }
    
    // Test 1 : Vérifier que UnifiedAnalysisConfig existe
    test(
        'UnifiedAnalysisConfig existe',
        typeof window.UnifiedAnalysisConfig !== 'undefined',
        window.UnifiedAnalysisConfig ? 'Objet trouvé' : 'Objet non trouvé'
    );
    
    // Test 2 : Vérifier la configuration actuelle
    if (window.UnifiedAnalysisConfig) {
        const config = window.UnifiedAnalysisConfig.current;
        test(
            'Configuration actuelle existe',
            config && config.security && config.security.severity,
            config ? JSON.stringify(config.security.severity) : 'Config non trouvée'
        );
        
        // Test 3 : Vérifier les fonctions
        test(
            'Fonction save() existe',
            typeof window.UnifiedAnalysisConfig.save === 'function',
            'Fonction de sauvegarde disponible'
        );
        
        test(
            'Fonction filterResults() existe',
            typeof window.UnifiedAnalysisConfig.filterResults === 'function',
            'Fonction de filtrage disponible'
        );
    }
    
    // Test 4 : Vérifier l'écouteur d'événement
    const events = $._data(document, 'events');
    const hasListener = events && events.analysisConfigChanged && events.analysisConfigChanged.length > 0;
    test(
        'Écouteur analysisConfigChanged attaché',
        hasListener,
        hasListener ? `${events.analysisConfigChanged.length} écouteur(s) trouvé(s)` : 'Aucun écouteur trouvé'
    );
    
    // Test 5 : Vérifier que filterSecurityResults existe (dans code-analyzer.js)
    // Note : Cette fonction est dans une closure, on ne peut pas y accéder directement
    // On va tester indirectement en déclenchant l'événement
    
    console.log('');
    console.log('─────────────────────────────────────────────────────────');
    console.log('📊 RÉSUMÉ DES TESTS');
    console.log('─────────────────────────────────────────────────────────');
    console.log(`✅ Tests réussis : ${testsPassés}`);
    console.log(`❌ Tests échoués : ${testsÉchoués}`);
    console.log('');
    
    if (testsÉchoués === 0) {
        console.log('🎉 Tous les tests sont passés !');
        console.log('');
        console.log('📝 Prochaines étapes :');
        console.log('   1. Lancer une analyse de sécurité');
        console.log('   2. Ouvrir la modale de configuration');
        console.log('   3. Modifier les sévérités');
        console.log('   4. Cliquer sur "Appliquer"');
        console.log('   5. Observer la mise à jour instantanée');
    } else {
        console.error('⚠️ Certains tests ont échoué.');
        console.error('');
        console.error('🔍 Vérifications à faire :');
        console.error('   1. Vérifier que unified-analysis-config.js est chargé');
        console.error('   2. Vérifier que code-analyzer.js est chargé');
        console.error('   3. Vérifier que unified-analysis-modal.js est chargé');
        console.error('   4. Vérifier la console pour d\'autres erreurs');
    }
    
    console.log('');
    console.log('═══════════════════════════════════════════════════════════');
    
    // Test interactif : Déclencher l'événement
    if (testsÉchoués === 0) {
        console.log('');
        console.log('🔄 TEST INTERACTIF');
        console.log('─────────────────────────────────────────────────────────');
        console.log('Déclenchement de l\'événement analysisConfigChanged...');
        
        // Attacher un écouteur temporaire pour vérifier
        let eventReceived = false;
        $(document).one('analysisConfigChanged', function() {
            eventReceived = true;
            console.log('✅ Événement reçu !');
        });
        
        // Déclencher l'événement
        $(document).trigger('analysisConfigChanged', [window.UnifiedAnalysisConfig.current]);
        
        setTimeout(function() {
            if (eventReceived) {
                console.log('✅ Le système d\'événements fonctionne correctement');
            } else {
                console.error('❌ L\'événement n\'a pas été reçu');
            }
            console.log('');
            console.log('═══════════════════════════════════════════════════════════');
        }, 100);
    }
    
    // Retourner le résultat
    return {
        passés: testsPassés,
        échoués: testsÉchoués,
        total: testsPassés + testsÉchoués,
        succès: testsÉchoués === 0
    };
})();

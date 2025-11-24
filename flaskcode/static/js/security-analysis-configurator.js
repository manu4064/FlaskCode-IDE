/**
 * Configurateur d'Analyse de Sécurité
 * Permet de personnaliser les paramètres d'analyse pour toutes les applications
 */

(function() {
    'use strict';

    // Configuration par défaut
    let analysisConfig = {
        severity: {
            critical: true,
            high: true,
            medium: true,
            low: false,
            info: false
        },
        categories: {
            injection: true,
            authentication: true,
            cryptography: true,
            xss: true,
            'access-control': true,
            configuration: false
        },
        standards: {
            owasp: true,
            'owasp-complete': true,
            sans: true,
            'sans-complete': false,
            cert: true,
            'cert-complete': false,
            'pci-dss': false,
            cwe: false
        },
        fileTypes: {
            python: true,
            javascript: true,
            html: false,
            css: false
        },
        options: {
            depth: 'standard',
            stopOnCritical: true,
            includeRecommendations: true,
            includeStatistics: true,
            includeCodeSnippets: false,
            groupBySeverity: true
        },
        output: {
            format: 'html'
        },
        selectedRules: [] // IDs des règles sélectionnées
    };

    // Profils prédéfinis
    const presets = {
        development: {
            name: 'Développement',
            description: 'Configuration pour le développement quotidien',
            severity: { critical: true, high: true, medium: false, low: false, info: false },
            standards: { owasp: true, sans: true, cert: false, 'pci-dss': false, cwe: false, 'owasp-complete': false, 'sans-complete': false, 'cert-complete': false },
            options: { depth: 'fast', stopOnCritical: false }
        },
        'security-audit': {
            name: 'Audit de Sécurité',
            description: 'Analyse complète pour audit de sécurité',
            severity: { critical: true, high: true, medium: true, low: true, info: true },
            standards: { owasp: true, 'owasp-complete': true, sans: true, 'sans-complete': true, cert: true, 'cert-complete': true, 'pci-dss': true, cwe: true },
            options: { depth: 'thorough', stopOnCritical: false, includeCodeSnippets: true }
        },
        production: {
            name: 'Production',
            description: 'Vérification rapide avant déploiement',
            severity: { critical: true, high: false, medium: false, low: false, info: false },
            standards: { owasp: true, 'pci-dss': true, sans: false, cert: false, cwe: false, 'owasp-complete': false, 'sans-complete': false, 'cert-complete': false },
            options: { depth: 'fast', stopOnCritical: true }
        },
        compliance: {
            name: 'Conformité',
            description: 'Vérification de conformité réglementaire',
            severity: { critical: true, high: true, medium: true, low: false, info: false },
            standards: { 'pci-dss': true, cert: true, cwe: true, owasp: false, sans: false, 'owasp-complete': false, 'sans-complete': false, 'cert-complete': false },
            options: { depth: 'standard', includeStatistics: true }
        },
        learning: {
            name: 'Apprentissage',
            description: 'Configuration pédagogique avec détails',
            severity: { critical: true, high: true, medium: true, low: true, info: true },
            standards: { owasp: true, 'owasp-complete': true, sans: true, cert: true, cwe: false, 'sans-complete': false, 'cert-complete': false, 'pci-dss': false },
            options: { depth: 'thorough', includeRecommendations: true, includeCodeSnippets: true }
        }
    };

    let allRules = []; // Toutes les règles disponibles

    // Initialiser le configurateur
    function initSecurityConfigurator() {
        console.log('🔧 Initialisation du configurateur d\'analyse de sécurité');
        
        // Vérifier que les éléments existent
        console.log('🔍 Vérification des éléments:');
        console.log('  - Bouton:', $('#open-analysis-configurator-btn').length > 0 ? '✅' : '❌');
        console.log('  - Modal:', $('#analysisConfiguratorModal').length > 0 ? '✅' : '❌');
        
        // Charger la configuration sauvegardée
        loadSavedConfig();
        
        // Charger les règles disponibles
        loadAvailableRules();
        
        // Mettre à jour l'interface
        updateUIFromConfig();
        
        // Attacher les événements
        attachEventHandlers();
        
        console.log('✅ Configurateur initialisé');
    }

    // Charger la configuration sauvegardée
    function loadSavedConfig() {
        const saved = localStorage.getItem('securityAnalysisConfig');
        if (saved) {
            try {
                const config = JSON.parse(saved);
                analysisConfig = Object.assign(analysisConfig, config);
                console.log('✅ Configuration chargée depuis localStorage');
            } catch (e) {
                console.error('❌ Erreur lors du chargement de la configuration:', e);
            }
        }
    }

    // Sauvegarder la configuration
    function saveConfig() {
        localStorage.setItem('securityAnalysisConfig', JSON.stringify(analysisConfig));
        console.log('💾 Configuration sauvegardée');
        showNotification('Configuration sauvegardée avec succès', 'success');
    }

    // Charger les règles disponibles
    function loadAvailableRules() {
        $.ajax({
            url: '/api/security/rules',
            method: 'GET',
            success: function(response) {
                if (response && response.rules) {
                    // Filtrer les règles valides
                    allRules = response.rules.filter(rule => {
                        return rule && rule.id && rule.name;
                    });
                    console.log(`📋 ${allRules.length} règles chargées`);
                    updateRulesList();
                } else {
                    console.warn('⚠️ Aucune règle trouvée dans la réponse');
                    allRules = [];
                    $('#rules-list').html('<p class="text-muted text-center">Aucune règle disponible</p>');
                }
            },
            error: function(xhr) {
                console.error('❌ Erreur lors du chargement des règles:', xhr);
                $('#rules-list').html('<p class="text-danger text-center"><i class="fa fa-exclamation-triangle"></i> Erreur lors du chargement des règles</p>');
                showNotification('Erreur lors du chargement des règles', 'error');
            }
        });
    }

    // Mettre à jour l'interface depuis la configuration
    function updateUIFromConfig() {
        // Sévérités
        $('.filter-severity').each(function() {
            const severity = $(this).data('severity');
            $(this).prop('checked', analysisConfig.severity[severity] || false);
        });

        // Catégories
        $('.filter-category').each(function() {
            const category = $(this).data('category');
            $(this).prop('checked', analysisConfig.categories[category] || false);
        });

        // Standards
        $('.filter-standard').each(function() {
            const standard = $(this).data('standard');
            $(this).prop('checked', analysisConfig.standards[standard] || false);
        });

        // Types de fichiers
        $('.file-type-filter').each(function() {
            const type = $(this).data('type');
            $(this).prop('checked', analysisConfig.fileTypes[type] || false);
        });

        // Options
        $('#analysis-depth').val(analysisConfig.options.depth);
        $('#stop-on-critical').prop('checked', analysisConfig.options.stopOnCritical);
        $('#include-recommendations').prop('checked', analysisConfig.options.includeRecommendations);
        $('#include-statistics').prop('checked', analysisConfig.options.includeStatistics);
        $('#include-code-snippets').prop('checked', analysisConfig.options.includeCodeSnippets);
        $('#group-by-severity').prop('checked', analysisConfig.options.groupBySeverity);
        $('#output-format').val(analysisConfig.output.format);

        updateConfigSummary();
    }

    // Mettre à jour la configuration depuis l'interface
    function updateConfigFromUI() {
        // Sévérités
        $('.filter-severity').each(function() {
            const severity = $(this).data('severity');
            analysisConfig.severity[severity] = $(this).is(':checked');
        });

        // Catégories
        $('.filter-category').each(function() {
            const category = $(this).data('category');
            analysisConfig.categories[category] = $(this).is(':checked');
        });

        // Standards
        $('.filter-standard').each(function() {
            const standard = $(this).data('standard');
            analysisConfig.standards[standard] = $(this).is(':checked');
        });

        // Types de fichiers
        $('.file-type-filter').each(function() {
            const type = $(this).data('type');
            analysisConfig.fileTypes[type] = $(this).is(':checked');
        });

        // Options
        analysisConfig.options.depth = $('#analysis-depth').val();
        analysisConfig.options.stopOnCritical = $('#stop-on-critical').is(':checked');
        analysisConfig.options.includeRecommendations = $('#include-recommendations').is(':checked');
        analysisConfig.options.includeStatistics = $('#include-statistics').is(':checked');
        analysisConfig.options.includeCodeSnippets = $('#include-code-snippets').is(':checked');
        analysisConfig.options.groupBySeverity = $('#group-by-severity').is(':checked');
        analysisConfig.output.format = $('#output-format').val();

        updateConfigSummary();
    }

    // Mettre à jour le résumé de configuration
    function updateConfigSummary() {
        const severityCount = Object.values(analysisConfig.severity).filter(v => v).length;
        const standardsCount = Object.values(analysisConfig.standards).filter(v => v).length;
        const rulesCount = analysisConfig.selectedRules.length || 'Toutes';
        
        $('#config-summary').html(
            `<i class="fa fa-info-circle"></i> ` +
            `${severityCount} sévérités, ${standardsCount} standards, ${rulesCount} règles`
        );
    }

    // Mettre à jour la liste des règles
    function updateRulesList() {
        const searchTerm = $('#rules-search').val() ? $('#rules-search').val().toLowerCase() : '';
        const filteredRules = allRules.filter(rule => {
            if (!rule || !rule.id || !rule.name) return false;
            
            if (searchTerm) {
                const name = (rule.name || '').toLowerCase();
                const id = (rule.id || '').toLowerCase();
                const description = (rule.description || '').toLowerCase();
                
                if (!name.includes(searchTerm) && 
                    !id.includes(searchTerm) &&
                    !description.includes(searchTerm)) {
                    return false;
                }
            }
            return true;
        });

        const html = filteredRules.map(rule => {
            const isSelected = analysisConfig.selectedRules.includes(rule.id);
            const severity = rule.severity || 'medium';
            const severityClass = `severity-${severity}`;
            const name = rule.name || 'Règle sans nom';
            const id = rule.id || 'unknown';
            const description = rule.description || 'Pas de description';
            
            return `
                <div class="checkbox rule-checkbox">
                    <label>
                        <input type="checkbox" class="rule-select" data-rule-id="${id}" ${isSelected ? 'checked' : ''}>
                        <span class="severity-badge ${severityClass}">${severity.toUpperCase()}</span>
                        <strong>${name}</strong>
                        <br>
                        <small class="text-muted">${id} - ${description}</small>
                    </label>
                </div>
            `;
        }).join('');

        $('#rules-list').html(html || '<p class="text-muted text-center">Aucune règle trouvée</p>');
        updateSelectedRulesCount();
    }

    // Mettre à jour le compteur de règles sélectionnées
    function updateSelectedRulesCount() {
        const count = $('.rule-select:checked').length;
        $('#selected-rules-count').text(count);
        analysisConfig.selectedRules = $('.rule-select:checked').map(function() {
            return $(this).data('rule-id');
        }).get();
        updateConfigSummary();
    }

    // Appliquer un profil prédéfini
    function applyPreset(presetName) {
        if (presetName === 'custom') {
            // Passer au premier onglet pour configuration manuelle
            $('#config-tabs a[href="#config-filters"]').tab('show');
            return;
        }

        const preset = presets[presetName];
        if (!preset) {
            console.error('Profil inconnu:', presetName);
            return;
        }

        // Appliquer les sévérités
        if (preset.severity) {
            Object.assign(analysisConfig.severity, preset.severity);
        }

        // Appliquer les standards
        if (preset.standards) {
            Object.assign(analysisConfig.standards, preset.standards);
        }

        // Appliquer les options
        if (preset.options) {
            Object.assign(analysisConfig.options, preset.options);
        }

        updateUIFromConfig();
        showNotification(`Profil "${preset.name}" appliqué`, 'success');
    }

    // Aperçu de l'analyse
    function previewAnalysis() {
        updateConfigFromUI();
        
        const preview = {
            config: analysisConfig,
            estimatedRules: calculateEstimatedRules(),
            estimatedTime: calculateEstimatedTime()
        };

        const message = `
            <strong>Aperçu de l'analyse</strong><br><br>
            <strong>Règles actives:</strong> ${preview.estimatedRules}<br>
            <strong>Temps estimé:</strong> ${preview.estimatedTime}<br>
            <strong>Sévérités:</strong> ${Object.keys(analysisConfig.severity).filter(k => analysisConfig.severity[k]).join(', ')}<br>
            <strong>Standards:</strong> ${Object.keys(analysisConfig.standards).filter(k => analysisConfig.standards[k]).join(', ')}
        `;

        showNotification(message, 'info', 5000);
    }

    // Calculer le nombre estimé de règles
    function calculateEstimatedRules() {
        if (analysisConfig.selectedRules.length > 0) {
            return analysisConfig.selectedRules.length;
        }
        
        // Estimation basée sur les filtres
        let count = allRules.filter(rule => {
            if (!rule || !rule.severity) return false;
            
            const severityMatch = analysisConfig.severity[rule.severity];
            if (!severityMatch) return false;
            
            // Si la règle a un standard, vérifier qu'il est activé
            if (rule.standard) {
                return analysisConfig.standards[rule.standard];
            }
            
            return true;
        }).length;
        
        return count || 'Toutes';
    }

    // Calculer le temps estimé
    function calculateEstimatedTime() {
        const depth = analysisConfig.options.depth;
        const rulesCount = typeof calculateEstimatedRules() === 'number' ? calculateEstimatedRules() : allRules.length;
        
        let timePerRule = 0.1; // secondes
        if (depth === 'thorough') timePerRule = 0.3;
        else if (depth === 'fast') timePerRule = 0.05;
        
        const totalSeconds = Math.ceil(rulesCount * timePerRule);
        if (totalSeconds < 60) return `${totalSeconds}s`;
        return `${Math.ceil(totalSeconds / 60)}min`;
    }

    // Lancer l'analyse avec la configuration
    function startAnalysisWithConfig() {
        updateConfigFromUI();
        saveConfig();

        // Fermer le modal
        $('#analysisConfiguratorModal').modal('hide');

        // Déclencher l'analyse (à adapter selon votre implémentation)
        showNotification('Analyse lancée avec la configuration personnalisée', 'success');
        
        // Vous pouvez déclencher l'analyse ici
        if (typeof window.startSecurityAnalysis === 'function') {
            window.startSecurityAnalysis(analysisConfig);
        }
    }

    // Attacher les événements
    function attachEventHandlers() {
        // Ouvrir le modal - avec délégation d'événement pour plus de robustesse
        $(document).on('click', '#open-analysis-configurator-btn', function(e) {
            e.preventDefault();
            console.log('🔘 Bouton configurateur cliqué');
            $('#analysisConfiguratorModal').modal('show');
        });

        // Changements de filtres
        $('.filter-severity, .filter-category, .filter-standard, .file-type-filter').on('change', function() {
            updateConfigFromUI();
        });

        // Changements d'options
        $('#analysis-depth, #stop-on-critical, #include-recommendations, #include-statistics, #include-code-snippets, #group-by-severity, #output-format').on('change', function() {
            updateConfigFromUI();
        });

        // Recherche de règles
        $('#rules-search').on('input', function() {
            updateRulesList();
        });

        // Sélection de règles
        $(document).on('change', '.rule-select', function() {
            updateSelectedRulesCount();
        });

        // Tout sélectionner / désélectionner
        $('#select-all-rules').on('click', function() {
            $('.rule-select').prop('checked', true);
            updateSelectedRulesCount();
        });

        $('#deselect-all-rules').on('click', function() {
            $('.rule-select').prop('checked', false);
            updateSelectedRulesCount();
        });

        // Appliquer un profil
        $('.apply-preset-btn').on('click', function() {
            const preset = $(this).data('preset');
            applyPreset(preset);
        });

        // Boutons du footer
        $('#preview-analysis-btn').on('click', previewAnalysis);
        $('#save-analysis-config-btn').on('click', function() {
            updateConfigFromUI();
            saveConfig();
        });
        $('#start-analysis-with-config-btn').on('click', startAnalysisWithConfig);
    }

    // Afficher une notification
    function showNotification(message, type, duration) {
        type = type || 'info';
        duration = duration || 3000;

        const alertClass = {
            'success': 'alert-success',
            'error': 'alert-danger',
            'warning': 'alert-warning',
            'info': 'alert-info'
        }[type] || 'alert-info';

        const $alert = $(`
            <div class="alert ${alertClass} alert-dismissible" role="alert" style="position: fixed; top: 70px; right: 20px; z-index: 9999; min-width: 300px;">
                <button type="button" class="close" data-dismiss="alert">&times;</button>
                ${message}
            </div>
        `);

        $('body').append($alert);

        setTimeout(function() {
            $alert.fadeOut(function() {
                $(this).remove();
            });
        }, duration);
    }

    // Initialiser au chargement du document
    $(document).ready(function() {
        // Vérifier que nous sommes sur la bonne page
        if ($('#open-analysis-configurator-btn').length > 0) {
            console.log('✅ Bouton configurateur trouvé, initialisation...');
            initSecurityConfigurator();
        } else {
            console.log('ℹ️ Bouton configurateur non trouvé sur cette page');
        }
    });

    // Exposer certaines fonctions globalement
    window.SecurityAnalysisConfigurator = {
        getConfig: function() { return analysisConfig; },
        applyPreset: applyPreset,
        saveConfig: saveConfig
    };

})();

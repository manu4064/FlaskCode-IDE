/**
 * Modal Unifié de Configuration d'Analyse
 * Gère l'interface du modal de configuration
 */

(function() {
    'use strict';

    // Initialiser le modal
    function initUnifiedAnalysisModal() {
        console.log('🔧 Initialisation du modal unifié d\'analyse');
        
        // Charger la configuration actuelle dans l'interface
        loadConfigToUI();
        
        // Attacher les événements
        attachEventHandlers();
        
        // Mettre à jour le résumé
        updateSummary();
    }

    // Charger la configuration dans l'interface
    function loadConfigToUI() {
        const config = window.UnifiedAnalysisConfig.current;
        
        // Sécurité
        $('#security-enabled').prop('checked', config.security.enabled);
        $('.security-severity').each(function() {
            const severity = $(this).data('severity');
            $(this).prop('checked', config.security.severity[severity]);
        });
        $('.security-category').each(function() {
            const category = $(this).data('category');
            $(this).prop('checked', config.security.categories[category]);
        });
        $('.security-standard').each(function() {
            const standard = $(this).data('standard');
            $(this).prop('checked', config.security.standards[standard]);
        });
        
        // Erreurs
        $('#errors-enabled').prop('checked', config.errors.enabled);
        $('.error-type').each(function() {
            const type = $(this).data('type');
            $(this).prop('checked', config.errors.types[type]);
        });
        $('.error-severity').each(function() {
            const severity = $(this).data('severity');
            $(this).prop('checked', config.errors.severity[severity]);
        });
        
        // Qualité
        $('#quality-enabled').prop('checked', config.quality.enabled);
        $('.quality-check').each(function() {
            const check = $(this).data('check');
            $(this).prop('checked', config.quality.checks[check]);
        });
        
        // Options
        $('#analysis-depth-unified').val(config.options.depth);
        $('#stop-on-critical-unified').prop('checked', config.options.stopOnCritical);
        $('#include-recommendations-unified').prop('checked', config.options.includeRecommendations);
        $('#realtime-analysis-unified').prop('checked', config.options.realTimeAnalysis);
        $('#include-statistics-unified').prop('checked', config.options.includeStatistics);
        $('#include-code-snippets-unified').prop('checked', config.options.includeCodeSnippets);
        $('#group-by-severity-unified').prop('checked', config.options.groupBySeverity);
    }

    // Sauvegarder l'interface dans la configuration
    function saveUIToConfig(triggerEvent) {
        const config = window.UnifiedAnalysisConfig.current;
        
        // Sécurité
        config.security.enabled = $('#security-enabled').is(':checked');
        $('.security-severity').each(function() {
            const severity = $(this).data('severity');
            config.security.severity[severity] = $(this).is(':checked');
        });
        $('.security-category').each(function() {
            const category = $(this).data('category');
            config.security.categories[category] = $(this).is(':checked');
        });
        $('.security-standard').each(function() {
            const standard = $(this).data('standard');
            config.security.standards[standard] = $(this).is(':checked');
        });
        
        // Erreurs
        config.errors.enabled = $('#errors-enabled').is(':checked');
        $('.error-type').each(function() {
            const type = $(this).data('type');
            config.errors.types[type] = $(this).is(':checked');
        });
        $('.error-severity').each(function() {
            const severity = $(this).data('severity');
            config.errors.severity[severity] = $(this).is(':checked');
        });
        
        // Qualité
        config.quality.enabled = $('#quality-enabled').is(':checked');
        $('.quality-check').each(function() {
            const check = $(this).data('check');
            config.quality.checks[check] = $(this).is(':checked');
        });
        
        // Options
        config.options.depth = $('#analysis-depth-unified').val();
        config.options.stopOnCritical = $('#stop-on-critical-unified').is(':checked');
        config.options.includeRecommendations = $('#include-recommendations-unified').is(':checked');
        config.options.realTimeAnalysis = $('#realtime-analysis-unified').is(':checked');
        config.options.includeStatistics = $('#include-statistics-unified').is(':checked');
        config.options.includeCodeSnippets = $('#include-code-snippets-unified').is(':checked');
        config.options.groupBySeverity = $('#group-by-severity-unified').is(':checked');
        
        updateSummary();
        
        // Déclencher l'événement de changement si demandé
        if (triggerEvent !== false) {
            console.log('🔄 Déclenchement de l\'événement analysisConfigChanged depuis la modale');
            $(document).trigger('analysisConfigChanged', [config]);
        }
    }

    // Mettre à jour le résumé
    function updateSummary() {
        const summary = window.UnifiedAnalysisConfig.getSummary();
        
        const parts = [];
        if (summary.security.enabled) {
            parts.push(`Sécurité (${summary.security.severityCount} sévérités)`);
        }
        if (summary.errors.enabled) {
            parts.push(`Erreurs (${summary.errors.typesCount} types)`);
        }
        if (summary.quality.enabled) {
            parts.push(`Qualité (${summary.quality.checksCount} vérifications)`);
        }
        
        const text = parts.length > 0 ? parts.join(' • ') : 'Aucune analyse activée';
        $('#unified-summary-text').text(text);
    }

    // Attacher les événements
    function attachEventHandlers() {
        // Changements dans l'interface - NE PAS déclencher l'événement à chaque changement
        $('#security-enabled, #errors-enabled, #quality-enabled, ' +
          '.security-severity, .security-category, .security-standard, ' +
          '.error-type, .error-severity, .quality-check, ' +
          '#analysis-depth-unified, #stop-on-critical-unified, ' +
          '#include-recommendations-unified, #realtime-analysis-unified, ' +
          '#include-statistics-unified, #include-code-snippets-unified, ' +
          '#group-by-severity-unified').on('change', function() {
            saveUIToConfig(false); // Ne pas déclencher l'événement
        });
        
        // Bouton Sauvegarder
        $('#save-unified-config-btn').on('click', function() {
            saveUIToConfig(true); // Déclencher l'événement
            window.UnifiedAnalysisConfig.save();
            showNotification('Configuration sauvegardée', 'success');
        });
        
        // Bouton Appliquer
        $('#apply-unified-config-btn').on('click', function() {
            saveUIToConfig(true); // Déclencher l'événement
            window.UnifiedAnalysisConfig.save();
            $('#unifiedAnalysisConfigModal').modal('hide');
            showNotification('Configuration appliquée', 'success');
            
            // Déclencher une nouvelle analyse si on est dans l'éditeur
            if (typeof window.triggerEditorAnalysis === 'function') {
                window.triggerEditorAnalysis();
            }
        });
        
        // Appliquer un profil
        $('.apply-unified-preset').on('click', function() {
            const preset = $(this).data('preset');
            if (window.UnifiedAnalysisConfig.applyPreset(preset)) {
                loadConfigToUI();
                showNotification(`Profil "${preset}" appliqué`, 'success');
                // Le preset déclenche déjà l'événement via save()
            }
        });
        
        // Hover sur les profils
        $('.unified-preset-panel').on('mouseenter', function() {
            $(this).css('transform', 'translateY(-5px)');
        }).on('mouseleave', function() {
            $(this).css('transform', 'translateY(0)');
        });
    }

    // Afficher une notification
    function showNotification(message, type) {
        type = type || 'info';
        const alertClass = {
            'success': 'alert-success',
            'error': 'alert-danger',
            'warning': 'alert-warning',
            'info': 'alert-info'
        }[type] || 'alert-info';

        const $alert = $(`
            <div class="alert ${alertClass} alert-dismissible" role="alert" 
                 style="position: fixed; top: 70px; right: 20px; z-index: 9999; min-width: 300px;">
                <button type="button" class="close" data-dismiss="alert">&times;</button>
                ${message}
            </div>
        `);

        $('body').append($alert);

        setTimeout(function() {
            $alert.fadeOut(function() {
                $(this).remove();
            });
        }, 3000);
    }

    // Initialiser au chargement
    $(document).ready(function() {
        // Attendre que UnifiedAnalysisConfig soit chargé
        if (window.UnifiedAnalysisConfig) {
            initUnifiedAnalysisModal();
        } else {
            setTimeout(initUnifiedAnalysisModal, 100);
        }
    });

    // Exposer globalement
    window.UnifiedAnalysisModal = {
        open: function() {
            loadConfigToUI();
            $('#unifiedAnalysisConfigModal').modal('show');
        },
        close: function() {
            $('#unifiedAnalysisConfigModal').modal('hide');
        }
    };

})();

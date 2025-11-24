$(document).ready(function() {
    // Fonction pour collecter la configuration depuis le modal
    function getUnifiedAnalysisConfig() {
        const config = {
            security: {
                enabled: $('#security-enabled').is(':checked'),
                severity: [],
                categories: [],
                standards: []
            },
            errors: {
                enabled: $('#errors-enabled').is(':checked'),
                types: [],
                severity: []
            },
            quality: {
                enabled: $('#quality-enabled').is(':checked'),
                checks: []
            },
            options: {
                depth: $('#analysis-depth-unified').val(),
                stop_on_critical: $('#stop-on-critical-unified').is(':checked'),
                include_recommendations: $('#include-recommendations-unified').is(':checked'),
                realtime_analysis: $('#realtime-analysis-unified').is(':checked')
            }
        };

        // Sécurité
        $('.security-severity:checked').each(function() {
            config.security.severity.push($(this).data('severity'));
        });
        $('.security-category:checked').each(function() {
            config.security.categories.push($(this).data('category'));
        });
        $('.security-standard:checked').each(function() {
            config.security.standards.push($(this).data('standard'));
        });

        // Erreurs
        $('.error-type:checked').each(function() {
            config.errors.types.push($(this).data('type'));
        });
        $('.error-severity:checked').each(function() {
            config.errors.severity.push($(this).data('severity'));
        });

        // Qualité
        $('.quality-check:checked').each(function() {
            config.quality.checks.push($(this).data('check'));
        });

        return config;
    }

    // Appliquer la configuration et lancer l'analyse
    $('#apply-unified-config-btn').on('click', function() {
        const config = getUnifiedAnalysisConfig();
        const code = editor.getValue();
        const filename = $('#header-filename').text();

        $.ajax({
            url: '/unified/analyze',
            method: 'POST',
            data: {
                code: code,
                filename: filename,
                config: JSON.stringify(config)
            },
            success: function(response) {
                if (response.success) {
                    // Afficher les résultats (à implémenter)
                    console.log(response.result);
                    alert('Analyse terminée avec succès!');
                } else {
                    alert('Erreur lors de l\'analyse: ' + response.message);
                }
            },
            error: function() {
                alert('Erreur de communication avec le serveur.');
            }
        });

        $('#unifiedAnalysisConfigModal').modal('hide');
    });
});

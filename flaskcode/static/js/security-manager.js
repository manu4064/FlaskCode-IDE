/**
 * Gestionnaire de Sécurité
 */
(function($) {
    'use strict';
    
    var securityRules = [];
    var analysisRules = [];
    
    $(document).ready(function() {
        // Charger les données au démarrage
        loadSecurityRules();
        loadAnalysisRules();
        loadSecurityConfig();
        loadPythonVersions();
        loadSources();
        
        // Gestionnaires d'événements
        setupEventHandlers();
    });
    
    function setupEventHandlers() {
        // Boutons d'ajout
        $('#add-security-rule-btn').on('click', function() {
            openSecurityRuleModal();
        });
        
        $('#add-analysis-rule-btn').on('click', function() {
            openAnalysisRuleModal();
        });
        
        // Formulaires
        $('#security-rule-form').on('submit', function(e) {
            e.preventDefault();
            saveSecurityRule();
        });
        
        $('#analysis-rule-form').on('submit', function(e) {
            e.preventDefault();
            saveAnalysisRule();
        });
        
        $('#security-config-form').on('submit', function(e) {
            e.preventDefault();
            saveSecurityConfig();
        });
        
        // Import
        $('#import-security-rules-btn').on('click', function() {
            importRules('security');
        });
        
        $('#import-analysis-rules-btn').on('click', function() {
            importRules('analysis');
        });
        
        // Mise à jour depuis standards
        $('#update-rules-btn').on('click', function() {
            updateFromStandards();
        });
        
        // Mise à jour rapide depuis URL
        $('#quick-update-form').on('submit', function(e) {
            e.preventDefault();
            quickUpdateFromUrl();
        });
        
        // Gestion des sources
        $('#add-source-btn').on('click', function() {
            openSourceModal();
        });
        
        $('#source-form').on('submit', function(e) {
            e.preventDefault();
            saveSource();
        });
    }
    
    // ========================================
    // Règles de Sécurité
    // ========================================
    
    function loadSecurityRules() {
        $.get('/security/rules')
            .done(function(resp) {
                if (resp.success) {
                    securityRules = resp.rules || [];
                    renderSecurityRules();
                }
            })
            .fail(function() {
                $('#security-rules-list').html(
                    '<div class="alert alert-danger">Erreur de chargement</div>'
                );
            });
    }
    
    function renderSecurityRules() {
        var html = '';
        
        if (securityRules.length === 0) {
            html = '<p class="text-center text-muted">Aucune règle définie</p>';
        } else {
            securityRules.forEach(function(rule, index) {
                html += '<div class="rule-item ' + rule.severity + '">';
                html += '<div class="row">';
                html += '<div class="col-md-8">';
                html += '<h5 style="margin-top: 0;">';
                html += '<span class="severity-badge severity-' + rule.severity + '">' + rule.severity + '</span> ';
                html += rule.name;
                html += '</h5>';
                html += '<p style="margin-bottom: 5px;"><strong>ID:</strong> ' + rule.id + '</p>';
                html += '<p style="margin-bottom: 5px;"><strong>Pattern:</strong> <code>' + escapeHtml(rule.pattern) + '</code></p>';
                html += '<p style="margin-bottom: 5px;"><strong>Description:</strong> ' + rule.description + '</p>';
                html += '<p style="margin-bottom: 0;"><strong>Recommandation:</strong> ' + rule.recommendation + '</p>';
                html += '</div>';
                html += '<div class="col-md-4 text-right">';
                html += '<button class="btn btn-sm btn-primary" onclick="editSecurityRule(' + index + ')">';
                html += '<i class="fa fa-edit"></i> Éditer';
                html += '</button> ';
                html += '<button class="btn btn-sm btn-danger" onclick="deleteSecurityRule(' + index + ')">';
                html += '<i class="fa fa-trash"></i> Supprimer';
                html += '</button>';
                html += '</div>';
                html += '</div>';
                html += '</div>';
            });
        }
        
        $('#security-rules-list').html(html);
    }
    
    function openSecurityRuleModal(index) {
        if (index !== undefined) {
            var rule = securityRules[index];
            $('#security-modal-title').text('Éditer la Règle de Sécurité');
            $('#security-rule-index').val(index);
            $('#security-rule-id').val(rule.id);
            $('#security-rule-name').val(rule.name);
            $('#security-rule-severity').val(rule.severity);
            $('#security-rule-pattern').val(rule.pattern);
            $('#security-rule-description').val(rule.description);
            $('#security-rule-recommendation').val(rule.recommendation);
        } else {
            $('#security-modal-title').text('Ajouter une Règle de Sécurité');
            $('#security-rule-form')[0].reset();
            $('#security-rule-index').val('');
        }
        $('#securityRuleModal').modal('show');
    }
    
    function saveSecurityRule() {
        var index = $('#security-rule-index').val();
        var rule = {
            id: $('#security-rule-id').val(),
            name: $('#security-rule-name').val(),
            severity: $('#security-rule-severity').val(),
            pattern: $('#security-rule-pattern').val(),
            description: $('#security-rule-description').val(),
            recommendation: $('#security-rule-recommendation').val()
        };
        
        if (index === '') {
            securityRules.push(rule);
        } else {
            securityRules[parseInt(index)] = rule;
        }
        
        saveSecurityRulesToServer();
    }
    
    function deleteSecurityRule(index) {
        if (confirm('Êtes-vous sûr de vouloir supprimer cette règle ?')) {
            securityRules.splice(index, 1);
            saveSecurityRulesToServer();
        }
    }
    
    function saveSecurityRulesToServer() {
        $.ajax({
            url: '/security/rules',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({ rules: securityRules }),
            success: function(resp) {
                if (resp.success) {
                    $('#securityRuleModal').modal('hide');
                    renderSecurityRules();
                    showNotification('success', 'Règles de sécurité sauvegardées');
                } else {
                    showNotification('error', resp.message || 'Erreur de sauvegarde');
                }
            },
            error: function() {
                showNotification('error', 'Erreur de connexion');
            }
        });
    }
    
    // ========================================
    // Règles d'Analyse
    // ========================================
    
    function loadAnalysisRules() {
        $.get('/security/analysis-rules')
            .done(function(resp) {
                if (resp.success) {
                    analysisRules = resp.patterns || [];
                    renderAnalysisRules();
                }
            })
            .fail(function() {
                $('#analysis-rules-list').html(
                    '<div class="alert alert-danger">Erreur de chargement</div>'
                );
            });
    }
    
    function renderAnalysisRules() {
        var html = '';
        
        if (analysisRules.length === 0) {
            html = '<p class="text-center text-muted">Aucun pattern défini</p>';
        } else {
            analysisRules.forEach(function(rule, index) {
                html += '<div class="rule-item">';
                html += '<div class="row">';
                html += '<div class="col-md-8">';
                html += '<h5 style="margin-top: 0;">';
                html += '<span class="label label-' + getSeverityClass(rule.severity) + '">' + rule.severity + '</span> ';
                html += rule.name;
                html += '</h5>';
                html += '<p style="margin-bottom: 5px;"><strong>ID:</strong> ' + rule.id + '</p>';
                html += '<p style="margin-bottom: 5px;"><strong>Pattern:</strong> <code>' + escapeHtml(rule.pattern) + '</code></p>';
                html += '<p style="margin-bottom: 0;"><strong>Catégorie:</strong> ' + rule.category + '</p>';
                html += '</div>';
                html += '<div class="col-md-4 text-right">';
                html += '<button class="btn btn-sm btn-primary" onclick="editAnalysisRule(' + index + ')">';
                html += '<i class="fa fa-edit"></i> Éditer';
                html += '</button> ';
                html += '<button class="btn btn-sm btn-danger" onclick="deleteAnalysisRule(' + index + ')">';
                html += '<i class="fa fa-trash"></i> Supprimer';
                html += '</button>';
                html += '</div>';
                html += '</div>';
                html += '</div>';
            });
        }
        
        $('#analysis-rules-list').html(html);
    }
    
    function openAnalysisRuleModal(index) {
        if (index !== undefined) {
            var rule = analysisRules[index];
            $('#analysis-modal-title').text('Éditer le Pattern d\'Analyse');
            $('#analysis-rule-index').val(index);
            $('#analysis-rule-id').val(rule.id);
            $('#analysis-rule-name').val(rule.name);
            $('#analysis-rule-severity').val(rule.severity);
            $('#analysis-rule-pattern').val(rule.pattern);
            $('#analysis-rule-category').val(rule.category);
        } else {
            $('#analysis-modal-title').text('Ajouter un Pattern d\'Analyse');
            $('#analysis-rule-form')[0].reset();
            $('#analysis-rule-index').val('');
        }
        $('#analysisRuleModal').modal('show');
    }
    
    function saveAnalysisRule() {
        var index = $('#analysis-rule-index').val();
        var rule = {
            id: $('#analysis-rule-id').val(),
            name: $('#analysis-rule-name').val(),
            severity: $('#analysis-rule-severity').val(),
            pattern: $('#analysis-rule-pattern').val(),
            category: $('#analysis-rule-category').val()
        };
        
        if (index === '') {
            analysisRules.push(rule);
        } else {
            analysisRules[parseInt(index)] = rule;
        }
        
        saveAnalysisRulesToServer();
    }
    
    function deleteAnalysisRule(index) {
        if (confirm('Êtes-vous sûr de vouloir supprimer ce pattern ?')) {
            analysisRules.splice(index, 1);
            saveAnalysisRulesToServer();
        }
    }
    
    function saveAnalysisRulesToServer() {
        $.ajax({
            url: '/security/analysis-rules',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({ patterns: analysisRules }),
            success: function(resp) {
                if (resp.success) {
                    $('#analysisRuleModal').modal('hide');
                    renderAnalysisRules();
                    showNotification('success', 'Patterns d\'analyse sauvegardés');
                } else {
                    showNotification('error', resp.message || 'Erreur de sauvegarde');
                }
            },
            error: function() {
                showNotification('error', 'Erreur de connexion');
            }
        });
    }
    
    // ========================================
    // Configuration Sécurité
    // ========================================
    
    function loadSecurityConfig() {
        $.get('/security/config')
            .done(function(resp) {
                if (resp.success && resp.config) {
                    var config = resp.config;
                    $('[name="security_level"]').val(config.security_level || 'medium');
                    $('[name="scan_frequency"]').val(config.scan_frequency || 'on_save');
                    $('[name="notify_critical"]').prop('checked', config.notify_critical !== false);
                    $('[name="notify_high"]').prop('checked', config.notify_high !== false);
                    $('[name="notify_medium"]').prop('checked', config.notify_medium !== false);
                    $('[name="notify_low"]').prop('checked', config.notify_low !== false);
                    $('[name="block_on_critical"]').prop('checked', config.block_on_critical !== false);
                    $('[name="block_on_high"]').prop('checked', config.block_on_high || false);
                    $('[name="generate_reports"]').prop('checked', config.generate_reports !== false);
                    $('[name="report_format"]').val(config.report_format || 'html');
                }
            });
    }
    
    function saveSecurityConfig() {
        var config = {
            security_level: $('[name="security_level"]').val(),
            scan_frequency: $('[name="scan_frequency"]').val(),
            notify_critical: $('[name="notify_critical"]').is(':checked'),
            notify_high: $('[name="notify_high"]').is(':checked'),
            notify_medium: $('[name="notify_medium"]').is(':checked'),
            notify_low: $('[name="notify_low"]').is(':checked'),
            block_on_critical: $('[name="block_on_critical"]').is(':checked'),
            block_on_high: $('[name="block_on_high"]').is(':checked'),
            generate_reports: $('[name="generate_reports"]').is(':checked'),
            report_format: $('[name="report_format"]').val()
        };
        
        $.ajax({
            url: '/security/config',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify(config),
            success: function(resp) {
                if (resp.success) {
                    showNotification('success', 'Configuration sauvegardée');
                } else {
                    showNotification('error', resp.message || 'Erreur de sauvegarde');
                }
            },
            error: function() {
                showNotification('error', 'Erreur de connexion');
            }
        });
    }
    
    // ========================================
    // Versions Python
    // ========================================
    
    function loadPythonVersions() {
        $.get('/security/python-versions')
            .done(function(resp) {
                if (resp.success) {
                    renderPythonVersions(resp.versions || []);
                }
            })
            .fail(function() {
                $('#python-versions-list').html(
                    '<div class="alert alert-danger">Erreur de chargement</div>'
                );
            });
    }
    
    function renderPythonVersions(versions) {
        var html = '';
        
        versions.forEach(function(version) {
            var itemClass = version.deprecated ? 'python-version-item deprecated' : 'python-version-item';
            html += '<div class="' + itemClass + '">';
            html += '<div class="row">';
            html += '<div class="col-md-8">';
            html += '<h5 style="margin-top: 0;">';
            html += '<i class="fa fa-code"></i> Python ' + version.version;
            if (version.deprecated) {
                html += ' <span class="label label-danger">Obsolète</span>';
            } else if (version.recommended) {
                html += ' <span class="label label-success">Recommandé</span>';
            }
            html += '</h5>';
            html += '<p style="margin-bottom: 5px;"><strong>Statut:</strong> ' + version.status + '</p>';
            html += '<p style="margin-bottom: 5px;"><strong>Support:</strong> ' + version.support_end + '</p>';
            if (version.vulnerabilities && version.vulnerabilities.length > 0) {
                html += '<p style="margin-bottom: 0; color: #ef4444;">';
                html += '<i class="fa fa-exclamation-triangle"></i> ';
                html += version.vulnerabilities.length + ' vulnérabilité(s) connue(s)';
                html += '</p>';
            }
            html += '</div>';
            html += '<div class="col-md-4 text-right">';
            if (version.deprecated) {
                html += '<button class="btn btn-warning" onclick="showPythonDetails(\'' + version.version + '\')">';
                html += '<i class="fa fa-info-circle"></i> Détails';
                html += '</button>';
            } else {
                html += '<button class="btn btn-success" onclick="setPythonVersion(\'' + version.version + '\')">';
                html += '<i class="fa fa-check"></i> Utiliser';
                html += '</button>';
            }
            html += '</div>';
            html += '</div>';
            html += '</div>';
        });
        
        $('#python-versions-list').html(html);
    }
    
    // ========================================
    // Utilitaires
    // ========================================
    
    function importRules(type) {
        var input = document.createElement('input');
        input.type = 'file';
        input.accept = '.json';
        input.onchange = function(e) {
            var file = e.target.files[0];
            var reader = new FileReader();
            reader.onload = function(event) {
                try {
                    var data = JSON.parse(event.target.result);
                    if (type === 'security') {
                        securityRules = data.rules || [];
                        saveSecurityRulesToServer();
                    } else {
                        analysisRules = data.patterns || [];
                        saveAnalysisRulesToServer();
                    }
                } catch (err) {
                    showNotification('error', 'Fichier JSON invalide');
                }
            };
            reader.readAsText(file);
        };
        input.click();
    }
    
    function getSeverityClass(severity) {
        var map = {
            'error': 'danger',
            'warning': 'warning',
            'info': 'info'
        };
        return map[severity] || 'default';
    }
    
    function escapeHtml(text) {
        var map = {
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#039;'
        };
        return text.replace(/[&<>"']/g, function(m) { return map[m]; });
    }
    
    function showNotification(type, message) {
        var colors = {
            'success': '#10b981',
            'error': '#ef4444',
            'info': '#3b82f6',
            'warning': '#f59e0b'
        };
        
        var $notification = $('<div>')
            .css({
                'position': 'fixed',
                'top': '80px',
                'right': '20px',
                'background': colors[type] || colors.info,
                'color': 'white',
                'padding': '15px 20px',
                'border-radius': '8px',
                'box-shadow': '0 4px 12px rgba(0,0,0,0.15)',
                'z-index': 10000,
                'min-width': '300px'
            })
            .html('<i class="fa fa-check-circle"></i> ' + message);
        
        $('body').append($notification);
        
        setTimeout(function() {
            $notification.fadeOut(300, function() {
                $(this).remove();
            });
        }, 3000);
    }
    
    // Exposer les fonctions globalement
    window.editSecurityRule = openSecurityRuleModal;
    window.deleteSecurityRule = deleteSecurityRule;
    window.editAnalysisRule = openAnalysisRuleModal;
    window.deleteAnalysisRule = deleteAnalysisRule;
    window.editSource = openSourceModal;
    window.toggleSource = toggleSource;
    window.deleteSource = deleteSource;
    window.showPythonDetails = function(version) {
        alert('Détails pour Python ' + version + '\n\nCette version est obsolète et ne devrait plus être utilisée.');
    };
    window.setPythonVersion = function(version) {
        alert('Python ' + version + ' sera utilisé par défaut pour les nouvelles applications.');
    };
    
    // ========================================
    // Sources Web
    // ========================================
    
    function loadSources() {
        $.get('/security/sources')
            .done(function(resp) {
                if (resp.success) {
                    renderSources(resp.sources || []);
                }
            })
            .fail(function() {
                $('#sources-list').html(
                    '<div class="alert alert-danger">Erreur de chargement</div>'
                );
            });
    }
    
    function renderSources(sources) {
        var html = '';
        
        if (sources.length === 0) {
            html = '<p class="text-center text-muted">Aucune source configurée</p>';
        } else {
            sources.forEach(function(source, index) {
                html += '<div class="config-item">';
                html += '<div class="row">';
                html += '<div class="col-md-8">';
                html += '<h5 style="margin-top: 0;">';
                html += '<i class="fa fa-globe"></i> ' + source.name;
                if (source.enabled) {
                    html += ' <span class="label label-success">Activé</span>';
                } else {
                    html += ' <span class="label label-default">Désactivé</span>';
                }
                html += '</h5>';
                html += '<p style="margin-bottom: 5px;"><strong>Type:</strong> ' + source.type + '</p>';
                if (source.url) {
                    html += '<p style="margin-bottom: 5px;"><strong>URL:</strong> <code>' + escapeHtml(source.url) + '</code></p>';
                }
                html += '<p style="margin-bottom: 0;">' + source.description + '</p>';
                html += '</div>';
                html += '<div class="col-md-4 text-right">';
                if (source.url) {
                    html += '<button class="btn btn-sm btn-primary" onclick="updateFromSource(' + index + ')" ' + (source.enabled ? '' : 'disabled') + '>';
                    html += '<i class="fa fa-download"></i> Importer';
                    html += '</button><br style="margin-bottom: 5px;">';
                }
                html += '<button class="btn btn-sm btn-info" onclick="editSource(' + index + ')">';
                html += '<i class="fa fa-edit"></i> Éditer';
                html += '</button> ';
                html += '<button class="btn btn-sm btn-' + (source.enabled ? 'warning' : 'success') + '" onclick="toggleSource(' + index + ')">';
                html += '<i class="fa fa-' + (source.enabled ? 'pause' : 'play') + '"></i> ' + (source.enabled ? 'Désactiver' : 'Activer');
                html += '</button> ';
                html += '<button class="btn btn-sm btn-danger" onclick="deleteSource(' + index + ')">';
                html += '<i class="fa fa-trash"></i> Supprimer';
                html += '</button>';
                html += '</div>';
                html += '</div>';
                html += '</div>';
            });
        }
        
        $('#sources-list').html(html);
    }
    
    function openSourceModal(index) {
        if (index !== undefined) {
            $.get('/api/sources')
                .done(function(resp) {
                    if (resp.success && resp.sources[index]) {
                        var source = resp.sources[index];
                        $('#source-modal-title').text('Éditer la Source');
                        $('#source-index').val(index);
                        $('#source-name').val(source.name);
                        $('#source-type').val(source.type);
                        $('#source-url').val(source.url || '');
                        $('#source-description').val(source.description);
                        $('#source-enabled').prop('checked', source.enabled !== false);
                        $('#sourceModal').modal('show');
                    }
                });
        } else {
            $('#source-modal-title').text('Ajouter une Source');
            $('#source-form')[0].reset();
            $('#source-index').val('');
            $('#source-enabled').prop('checked', true);
            $('#sourceModal').modal('show');
        }
    }
    
    function saveSource() {
        var index = $('#source-index').val();
        var source = {
            name: $('#source-name').val(),
            type: $('#source-type').val(),
            url: $('#source-url').val() || null,
            description: $('#source-description').val(),
            enabled: $('#source-enabled').is(':checked')
        };
        
        var url = index === '' ? '/api/sources' : '/api/sources/' + index;
        var method = index === '' ? 'POST' : 'PUT';
        
        $.ajax({
            url: url,
            method: method,
            contentType: 'application/json',
            data: JSON.stringify(source),
            success: function(resp) {
                if (resp.success) {
                    $('#sourceModal').modal('hide');
                    loadSources();
                    showNotification('success', 'Source sauvegardée');
                } else {
                    showNotification('error', resp.message || 'Erreur de sauvegarde');
                }
            },
            error: function() {
                showNotification('error', 'Erreur de connexion');
            }
        });
    }
    
    function toggleSource(index) {
        $.ajax({
            url: '/api/sources/' + index + '/toggle',
            method: 'POST',
            success: function(resp) {
                if (resp.success) {
                    loadSources();
                    showNotification('success', 'Source ' + (resp.enabled ? 'activée' : 'désactivée'));
                } else {
                    showNotification('error', resp.message || 'Erreur');
                }
            },
            error: function() {
                showNotification('error', 'Erreur de connexion');
            }
        });
    }
    
    function deleteSource(index) {
        if (confirm('Êtes-vous sûr de vouloir supprimer cette source ?')) {
            $.ajax({
                url: '/api/sources/' + index,
                method: 'DELETE',
                success: function(resp) {
                    if (resp.success) {
                        loadSources();
                        showNotification('success', 'Source supprimée');
                    } else {
                        showNotification('error', resp.message || 'Erreur de suppression');
                    }
                },
                error: function() {
                    showNotification('error', 'Erreur de connexion');
                }
            });
        }
    }
    
    function quickUpdateFromUrl() {
        var url = $('#quick-update-url').val();
        var type = $('#quick-update-type').val();
        
        if (!url) {
            showNotification('error', 'URL requise');
            return;
        }
        
        var $btn = $('#quick-update-form button[type="submit"]');
        $btn.prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Téléchargement...');
        $('#quick-update-result').hide();
        
        $.ajax({
            url: '/security/update-from-url',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({
                url: url,
                type: type
            }),
            success: function(resp) {
                if (resp.success) {
                    $('#quick-update-result').html(
                        '<div class="alert alert-success">' +
                        '<i class="fa fa-check-circle"></i> ' + resp.message +
                        '<br><strong>Règles importées:</strong> ' + resp.rules_count +
                        '<br><strong>Durée:</strong> ' + resp.duration + 's' +
                        '</div>'
                    ).show();
                    
                    // Recharger les règles
                    if (type === 'security') {
                        loadSecurityRules();
                    } else {
                        loadAnalysisRules();
                    }
                    
                    showNotification('success', 'Règles importées avec succès');
                } else {
                    $('#quick-update-result').html(
                        '<div class="alert alert-danger">' +
                        '<i class="fa fa-exclamation-triangle"></i> ' + resp.message +
                        '</div>'
                    ).show();
                }
            },
            error: function() {
                $('#quick-update-result').html(
                    '<div class="alert alert-danger">' +
                    '<i class="fa fa-exclamation-triangle"></i> Erreur de connexion' +
                    '</div>'
                ).show();
            },
            complete: function() {
                $btn.prop('disabled', false).html('<i class="fa fa-download"></i> Télécharger');
            }
        });
    }
    
    window.updateFromSource = function(index) {
        $.get('/security/sources')
            .done(function(resp) {
                if (resp.success && resp.sources[index]) {
                    var source = resp.sources[index];
                    $('#quick-update-url').val(source.url);
                    $('#quick-update-type').val(source.type);
                    $('a[href="#sources-tab"]').tab('show');
                    $('#quick-update-form').submit();
                }
            });
    };
    
    // ========================================
    // Mise à jour depuis Standards
    // ========================================
    
    function updateFromStandards() {
        if (!confirm('Importer les règles depuis les standards de sécurité?\n\n' +
                     '• CWE MITRE Top 25\n' +
                     '• CERT Secure Coding\n' +
                     '• OWASP Top 10 2021\n' +
                     '• SANS Top 25\n\n' +
                     'Cela peut prendre quelques secondes.')) {
            return;
        }
        
        var $btn = $('#update-rules-btn');
        var originalHtml = $btn.html();
        
        $btn.prop('disabled', true)
            .html('<i class="fa fa-spinner fa-spin"></i> Import en cours...');
        
        $.ajax({
            url: '/api/import/standards',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({}),
            timeout: 60000, // 60 secondes
            success: function(resp) {
                if (resp.success) {
                    showNotification('success', 
                        'Standards importés avec succès!\n' +
                        resp.rules_count + ' règles disponibles\n' +
                        'Durée: ' + resp.duration + 's'
                    );
                    
                    // Afficher les détails
                    var details = '<div class="alert alert-success" style="margin-top: 10px;">' +
                        '<h4><i class="fa fa-check-circle"></i> Import Réussi!</h4>' +
                        '<p><strong>Règles totales:</strong> ' + resp.rules_count + '</p>' +
                        '<p><strong>Standards importés:</strong></p>' +
                        '<ul>';
                    
                    resp.standards.forEach(function(std) {
                        details += '<li>' + std + '</li>';
                    });
                    
                    details += '</ul>' +
                        '<p><strong>Durée:</strong> ' + resp.duration + ' secondes</p>' +
                        '</div>';
                    
                    // Insérer les détails avant la liste des règles
                    $('#security-rules-list').before(details);
                    
                    // Recharger les règles
                    loadSecurityRules();
                    
                    // Supprimer l'alerte après 10 secondes
                    setTimeout(function() {
                        $('.alert-success').fadeOut(300, function() {
                            $(this).remove();
                        });
                    }, 10000);
                } else {
                    showNotification('error', 'Erreur: ' + resp.message);
                }
            },
            error: function(xhr) {
                var message = 'Erreur de connexion';
                if (xhr.responseJSON && xhr.responseJSON.message) {
                    message = xhr.responseJSON.message;
                }
                showNotification('error', message);
            },
            complete: function() {
                $btn.prop('disabled', false).html(originalHtml);
            }
        });
    }
    
})(jQuery);

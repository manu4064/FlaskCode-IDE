/**
 * Gestionnaire d'analyse de code (erreurs et sécurité)
 */

(function($) {
    'use strict';
    
    let currentAnalysisResults = {
        errors: [],
        warnings: [],
        security: [],
        files: []
    };
    
    let currentFilter = 'all';
    let currentSecurityFilter = 'all';
    
    /**
     * Filtre les résultats de sécurité selon la configuration
     */
    function filterSecurityResults(results) {
        if (!window.UnifiedAnalysisConfig || !results || results.length === 0) {
            console.log('⚠️ Pas de filtrage: config ou résultats manquants');
            return results;
        }
        
        const config = window.UnifiedAnalysisConfig.current;
        console.log(`🔍 Filtrage de ${results.length} résultats de sécurité...`);
        console.log('Config sécurité:', config.security);
        
        const filtered = results.filter(issue => {
            // Vérifier si l'analyse de sécurité est activée
            if (!config.security.enabled) {
                console.log('❌ Sécurité désactivée');
                return false;
            }
            
            // Normaliser la sévérité
            const severity = (issue.severity || 'low').toString().toLowerCase();
            
            // Vérifier la sévérité
            if (!config.security.severity[severity]) {
                console.log(`❌ Filtrage ${issue.id || issue.name}: sévérité ${severity} désactivée`);
                return false;
            }
            
            console.log(`✅ Conservé ${issue.id || issue.name}: sévérité ${severity}`);
            return true;
        });
        
        console.log(`✅ Résultats après filtrage: ${filtered.length}/${results.length}`);
        return filtered;
    }
    
    /**
     * Initialisation
     */
    function init() {
        // Boutons d'analyse
        $('#analyze-project-btn').on('click', analyzeProject);
        $('#refresh-errors').on('click', analyzeProject);
        $('#analyze-security').on('click', analyzeSecurityProject);
        
        // Filtres d'erreurs
        $('#errors-filters button[data-filter]').on('click', function() {
            $('#errors-filters button').removeClass('active');
            $(this).addClass('active');
            currentFilter = $(this).data('filter');
            renderErrorsList();
        });
        
        // Filtres de sécurité
        $('#security-filters button[data-filter]').on('click', function() {
            $('#security-filters button').removeClass('active');
            $(this).addClass('active');
            currentSecurityFilter = $(this).data('filter');
            renderSecurityList();
        });
        
        // Expand/Collapse
        $('#expand-all-errors').on('click', function() {
            $('.error-file-content').slideDown();
            $('.folder-toggle').removeClass('fa-plus-square-o').addClass('fa-minus-square-o');
        });
        
        $('#collapse-all-errors').on('click', function() {
            $('.error-file-content').slideUp();
            $('.folder-toggle').removeClass('fa-minus-square-o').addClass('fa-plus-square-o');
        });
        
        $('#expand-all-security').on('click', function() {
            $('.security-file-content').slideDown();
            $('.folder-toggle').removeClass('fa-plus-square-o').addClass('fa-minus-square-o');
        });
        
        $('#collapse-all-security').on('click', function() {
            $('.security-file-content').slideUp();
            $('.folder-toggle').removeClass('fa-minus-square-o').addClass('fa-plus-square-o');
        });
        
        // Conseils de sécurité
        $('#show-security-tips').on('click', showSecurityTips);
        
        // ÉCOUTEUR DE CHANGEMENT DE CONFIGURATION UNIFIÉE
        $(document).on('analysisConfigChanged', function(event, config) {
            console.log('🔄 Configuration changée dans code-analyzer, mise à jour des résultats...');
            console.log('Nouvelle config:', config);
            
            // Réappliquer le filtrage aux résultats existants
            if (currentAnalysisResults.security && currentAnalysisResults.security.length > 0) {
                console.log('🔄 Réapplication du filtrage aux résultats de sécurité existants');
                updateSecurityStats();
                renderSecurityList();
            }
            
            if (currentAnalysisResults.errors && currentAnalysisResults.errors.length > 0) {
                console.log('🔄 Réapplication du filtrage aux erreurs existantes');
                updateErrorStats();
                renderErrorsList();
            }
        });
        
        console.log('✅ Code analyzer initialisé avec écouteur de configuration unifiée');
    }
    
    /**
     * Analyse complète du projet (erreurs)
     */
    function analyzeProject() {
        const appName = window.APP_NAME || 'default';
        
        // Obtenir la configuration unifiée
        const config = window.UnifiedAnalysisConfig ? window.UnifiedAnalysisConfig.current : null;
        
        $('#analyze-project-btn').prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Analyse...');
        $('#errors-list').html('<div class="text-center" style="padding: 40px;"><i class="fa fa-spinner fa-spin fa-3x"></i><p style="margin-top: 15px;">Analyse en cours...</p></div>');
        
        // Envoyer la configuration avec la requête
        $.ajax({
            url: `/${appName}/analyze-project`,
            method: 'POST',
            data: JSON.stringify({ config: config }),
            contentType: 'application/json',
            success: function(resp) {
                if (resp.success) {
                    let errors = resp.errors || [];
                    let warnings = resp.warnings || [];
                    
                    console.log(`📊 Résultats bruts: ${errors.length} erreurs, ${warnings.length} avertissements`);
                    
                    // Filtrer les résultats selon la configuration
                    if (window.UnifiedAnalysisConfig) {
                        console.log('🔧 Configuration unifiée détectée, application du filtrage...');
                        
                        // Mapper les erreurs
                        const mappedErrors = errors.map(e => ({
                            ...e,
                            type: 'error',
                            severity: 'error',
                            errorType: e.errorType || 'syntax'
                        }));
                        
                        // Mapper les avertissements
                        const mappedWarnings = warnings.map(w => ({
                            ...w,
                            type: 'error',
                            severity: 'warning',
                            errorType: w.errorType || 'syntax'
                        }));
                        
                        errors = window.UnifiedAnalysisConfig.filterResults(mappedErrors);
                        warnings = window.UnifiedAnalysisConfig.filterResults(mappedWarnings);
                        
                        console.log(`✅ Après filtrage: ${errors.length} erreurs, ${warnings.length} avertissements`);
                    } else {
                        console.warn('⚠️ UnifiedAnalysisConfig non disponible, pas de filtrage');
                    }
                    
                    currentAnalysisResults.errors = errors;
                    currentAnalysisResults.warnings = warnings;
                    currentAnalysisResults.files = resp.files || [];
                    
                    updateErrorsStats();
                    renderErrorsList();
                    
                    // Afficher les stats et filtres
                    $('#errors-stats').slideDown();
                    $('#errors-filters').slideDown();
                    
                    // Afficher un message si la configuration a filtré des résultats
                    if (config && config.errors && !config.errors.enabled) {
                        showInfo('Analyse d\'erreurs désactivée dans la configuration');
                    }
                } else {
                    showError('Erreur d\'analyse: ' + resp.message);
                }
            },
            error: function() {
                showError('Erreur de communication avec le serveur');
            },
            complete: function() {
                $('#analyze-project-btn').prop('disabled', false).html('<i class="fa fa-search"></i> Analyser Tout');
            }
        });
    }
    
    /**
     * Analyse de sécurité du projet
     */
    function analyzeSecurityProject() {
        const appName = window.APP_NAME || 'default';
        
        console.log('🚀 Démarrage de l\'analyse de sécurité...');
        console.log('UnifiedAnalysisConfig disponible?', typeof window.UnifiedAnalysisConfig !== 'undefined');
        
        // Obtenir la configuration unifiée
        const config = window.UnifiedAnalysisConfig ? window.UnifiedAnalysisConfig.current : null;
        
        if (config) {
            console.log('✅ Configuration chargée:', config);
        } else {
            console.warn('⚠️ Aucune configuration unifiée, utilisation des paramètres par défaut');
        }
        
        $('#analyze-security').prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Analyse...');
        $('#security-issues').html('<div class="text-center" style="padding: 40px;"><i class="fa fa-spinner fa-spin fa-3x"></i><p style="margin-top: 15px;">Analyse en cours...</p></div>');
        
        // Envoyer la configuration avec la requête
        $.ajax({
            url: `/${appName}/analyze-project`,
            method: 'POST',
            data: JSON.stringify({ config: config }),
            contentType: 'application/json',
            success: function(resp) {
                if (resp.success) {
                    let securityIssues = resp.security_issues || [];
                    
                    console.log(`📊 Résultats bruts de sécurité: ${securityIssues.length}`);
                    
                    // Log d'un exemple d'alerte pour voir sa structure
                    if (securityIssues.length > 0) {
                        console.log('📋 Exemple d\'alerte reçue:', securityIssues[0]);
                        console.log('📋 Champs disponibles:', Object.keys(securityIssues[0]));
                    }
                    
                    // FILTRAGE DIRECT ET SIMPLE
                    console.log(`📊 AVANT FILTRAGE: ${securityIssues.length} résultats`);
                    
                    if (window.UnifiedAnalysisConfig && window.UnifiedAnalysisConfig.current) {
                        const config = window.UnifiedAnalysisConfig.current.security;
                        console.log('🔧 Application du filtrage avec config:', config.severity);
                        
                        // FILTRAGE DIRECT - Simple et efficace
                        const originalCount = securityIssues.length;
                        securityIssues = securityIssues.filter(issue => {
                            // Vérifier si la sécurité est activée
                            if (!config.enabled) {
                                console.log('❌ Sécurité désactivée');
                                return false;
                            }
                            
                            // Normaliser la sévérité
                            const severity = (issue.severity || 'low').toString().toLowerCase();
                            
                            // Vérifier si cette sévérité est activée
                            const isEnabled = config.severity[severity];
                            
                            if (!isEnabled) {
                                console.log(`❌ FILTRÉ: ${issue.id || issue.name} (${severity})`);
                            } else {
                                console.log(`✅ CONSERVÉ: ${issue.id || issue.name} (${severity})`);
                            }
                            
                            return isEnabled;
                        });
                        
                        console.log(`✅ APRÈS FILTRAGE: ${securityIssues.length}/${originalCount} résultats`);
                        console.log(`🗑️ ${originalCount - securityIssues.length} résultats filtrés`);
                    } else {
                        console.warn('⚠️ Pas de configuration, tous les résultats affichés');
                    }
                    
                    currentAnalysisResults.security = securityIssues;
                    
                    updateSecurityStats();
                    renderSecurityList();
                    
                    // Afficher les stats et filtres
                    $('#security-stats').slideDown();
                    $('#security-filters').slideDown();
                    
                    // Afficher un message si la configuration a filtré des résultats
                    if (config && config.security && !config.security.enabled) {
                        showInfo('Analyse de sécurité désactivée dans la configuration');
                    }
                } else {
                    showError('Erreur d\'analyse: ' + resp.message);
                }
            },
            error: function() {
                showError('Erreur de communication avec le serveur');
            },
            complete: function() {
                $('#analyze-security').prop('disabled', false).html('<i class="fa fa-search"></i> Analyser');
            }
        });
    }
    
    /**
     * Met à jour les statistiques d'erreurs
     */
    function updateErrorsStats() {
        const errorCount = currentAnalysisResults.errors.length;
        const warningCount = currentAnalysisResults.warnings.length;
        const filesCount = currentAnalysisResults.files.length;
        const totalCount = errorCount + warningCount;
        
        $('#errors-count').text(errorCount);
        $('#warnings-count').text(warningCount);
        $('#files-count').text(filesCount);
        $('#total-issues').text(totalCount);
    }
    
    /**
     * Met à jour les statistiques de sécurité
     */
    function updateSecurityStats() {
        console.log('📊 updateSecurityStats appelée');
        
        // APPLIQUER LE FILTRAGE AUX STATISTIQUES
        const security = filterSecurityResults(currentAnalysisResults.security);
        
        let critical = 0, high = 0, medium = 0, low = 0;
        
        security.forEach(issue => {
            const severity = (issue.severity || 'low').toString().toLowerCase();
            if (severity === 'critical') critical++;
            else if (severity === 'high') high++;
            else if (severity === 'medium') medium++;
            else low++;
        });
        
        console.log(`📊 Compteurs après filtrage: Critical=${critical}, High=${high}, Medium=${medium}, Low=${low}, Total=${security.length}`);
        
        $('#critical-count').text(critical);
        $('#high-count').text(high);
        $('#medium-count').text(medium);
        $('#low-count').text(low);
        $('#security-total').text(security.length);
    }
    
    /**
     * Affiche la liste des erreurs
     */
    function renderErrorsList() {
        const container = $('#errors-list');
        
        // Filtrer les erreurs et avertissements
        let errors = currentAnalysisResults.errors;
        let warnings = currentAnalysisResults.warnings;
        
        if (currentFilter === 'error') {
            warnings = [];
        } else if (currentFilter === 'warning') {
            errors = [];
        }
        
        // Grouper par fichier
        const fileGroups = {};
        
        errors.forEach(error => {
            const file = error.file || 'unknown';
            if (!fileGroups[file]) fileGroups[file] = { errors: [], warnings: [] };
            fileGroups[file].errors.push(error);
        });
        
        warnings.forEach(warning => {
            const file = warning.file || 'unknown';
            if (!fileGroups[file]) fileGroups[file] = { errors: [], warnings: [] };
            fileGroups[file].warnings.push(warning);
        });
        
        // Vérifier si vide
        if (Object.keys(fileGroups).length === 0) {
            container.html(`
                <div class="text-center" style="padding: 40px 20px; color: #6c757d;">
                    <i class="fa fa-check-circle fa-3x" style="color: #28a745; opacity: 0.5;"></i>
                    <p style="margin-top: 15px; font-size: 14px;">Aucun problème détecté !</p>
                </div>
            `);
            return;
        }
        
        // Générer le HTML
        let html = '';
        
        Object.keys(fileGroups).sort().forEach(file => {
            const group = fileGroups[file];
            const totalIssues = group.errors.length + group.warnings.length;
            
            html += `
                <div class="error-file-group" style="margin-bottom: 15px;">
                    <div style="background: white; padding: 10px; border-radius: 6px; cursor: pointer; border: 1px solid #dee2e6;" onclick="$(this).next().slideToggle(); $(this).find('.folder-toggle').toggleClass('fa-plus-square-o fa-minus-square-o');">
                        <i class="fa fa-minus-square-o folder-toggle"></i>
                        <i class="fa fa-file-code-o" style="color: #667eea;"></i>
                        <strong>${escapeHtml(file)}</strong>
                        <span class="badge" style="background: #dc3545; margin-left: 10px;">${group.errors.length}</span>
                        <span class="badge" style="background: #ffc107; margin-left: 5px;">${group.warnings.length}</span>
                    </div>
                    <div class="error-file-content" style="margin-top: 5px; padding-left: 20px;">
            `;
            
            // Erreurs
            group.errors.forEach(error => {
                html += renderErrorItem(error, 'error');
            });
            
            // Avertissements
            group.warnings.forEach(warning => {
                html += renderErrorItem(warning, 'warning');
            });
            
            html += `
                    </div>
                </div>
            `;
        });
        
        container.html(html);
    }
    
    /**
     * Affiche un élément d'erreur
     */
    function renderErrorItem(issue, type) {
        const severity = issue.severity || type;
        const issueType = issue.type || 'Unknown';
        const message = issue.message || 'Pas de description';
        const line = issue.line || '?';
        const code = issue.text || '';
        
        const bgColor = type === 'error' ? '#fff5f5' : '#fffbf0';
        const borderColor = type === 'error' ? '#ef4444' : '#f59e0b';
        const badgeColor = type === 'error' ? '#dc3545' : '#ffc107';
        const badgeText = type === 'error' ? 'ERREUR' : 'AVERTISSEMENT';
        
        return `
            <div style="background: ${bgColor}; border-left: 4px solid ${borderColor}; padding: 12px; margin-bottom: 8px; border-radius: 4px;">
                <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 8px;">
                    <div style="flex: 1;">
                        <span class="error-type" style="background: ${badgeColor}; color: white; padding: 2px 8px; border-radius: 3px; font-size: 11px; font-weight: bold; margin-right: 8px;">${badgeText}</span>
                        <span style="color: #6b7280; font-size: 12px;">Ligne ${line} • ${escapeHtml(issueType)}</span>
                    </div>
                </div>
                <div style="font-weight: 600; color: #1f2937; margin-bottom: 5px;">${escapeHtml(message)}</div>
                ${code ? `<div style="background: #1f2937; color: #f3f4f6; padding: 8px 12px; border-radius: 4px; font-family: monospace; font-size: 12px; overflow-x: auto;">${escapeHtml(code)}</div>` : ''}
            </div>
        `;
    }
    
    /**
     * Affiche la liste des problèmes de sécurité
     */
    function renderSecurityList() {
        const container = $('#security-issues');
        
        console.log('🎨 renderSecurityList appelée');
        console.log('Résultats bruts:', currentAnalysisResults.security.length);
        
        // FILTRAGE SELON LA CONFIGURATION UNIFIÉE
        let issues = currentAnalysisResults.security;
        
        // Appliquer le filtrage de configuration
        if (window.UnifiedAnalysisConfig && window.UnifiedAnalysisConfig.current) {
            const config = window.UnifiedAnalysisConfig.current.security;
            console.log('🔧 Filtrage selon configuration:', config.severity);
            
            const beforeFilter = issues.length;
            issues = issues.filter(issue => {
                const severity = (issue.severity || 'low').toString().toLowerCase();
                return config.enabled && config.severity[severity];
            });
            
            console.log(`✅ Filtrage appliqué: ${issues.length}/${beforeFilter} (${beforeFilter - issues.length} filtrés)`);
        }
        
        // Filtrer par le filtre de l'interface (all/critical/high/etc.)
        if (currentSecurityFilter !== 'all') {
            issues = issues.filter(issue => issue.severity === currentSecurityFilter);
            console.log(`🔍 Filtre interface "${currentSecurityFilter}": ${issues.length} résultats`);
        }
        
        // Grouper par fichier
        const fileGroups = {};
        
        issues.forEach(issue => {
            const file = issue.file || 'unknown';
            if (!fileGroups[file]) fileGroups[file] = [];
            fileGroups[file].push(issue);
        });
        
        // Vérifier si vide
        if (Object.keys(fileGroups).length === 0) {
            container.html(`
                <div class="text-center" style="padding: 40px 20px; color: #6c757d;">
                    <i class="fa fa-shield fa-3x" style="color: #28a745; opacity: 0.5;"></i>
                    <p style="margin-top: 15px; font-size: 14px;">Aucun problème de sécurité détecté !</p>
                </div>
            `);
            return;
        }
        
        // Générer le HTML
        let html = '';
        
        Object.keys(fileGroups).sort().forEach(file => {
            const fileIssues = fileGroups[file];
            
            html += `
                <div class="security-file-group" style="margin-bottom: 15px;">
                    <div style="background: white; padding: 10px; border-radius: 6px; cursor: pointer; border: 1px solid #dee2e6;" onclick="$(this).next().slideToggle(); $(this).find('.folder-toggle').toggleClass('fa-plus-square-o fa-minus-square-o');">
                        <i class="fa fa-minus-square-o folder-toggle"></i>
                        <i class="fa fa-file-code-o" style="color: #f5576c;"></i>
                        <strong>${escapeHtml(file)}</strong>
                        <span class="badge" style="background: #dc3545; margin-left: 10px;">${fileIssues.length}</span>
                    </div>
                    <div class="security-file-content" style="margin-top: 5px; padding-left: 20px;">
            `;
            
            fileIssues.forEach(issue => {
                html += renderSecurityItem(issue);
            });
            
            html += `
                    </div>
                </div>
            `;
        });
        
        container.html(html);
    }
    
    /**
     * Affiche un élément de sécurité
     */
    function renderSecurityItem(issue) {
        // Log pour debug
        console.log('🔍 Rendu de l\'alerte:', issue);
        
        const severity = issue.severity || 'low';
        const category = issue.category || 'security';
        const ruleName = issue.rule_name || issue.name || issue.id || 'Problème de sécurité';
        const description = issue.description || issue.message || issue.details || '';
        const line = issue.line || issue.line_number || '?';
        const code = issue.code || issue.code_snippet || issue.text || '';
        const recommendation = issue.recommendation || issue.fix || issue.solution || '';
        
        // Log des champs extraits
        console.log(`  - Nom: ${ruleName}`);
        console.log(`  - Description: ${description ? 'Présente' : 'Absente'}`);
        console.log(`  - Code: ${code ? 'Présent' : 'Absent'}`);
        console.log(`  - Recommandation: ${recommendation ? 'Présente' : 'Absente'}`);
        
        const colors = {
            critical: { bg: '#fee2e2', border: '#dc2626', badge: '#dc2626' },
            high: { bg: '#fef3c7', border: '#f59e0b', badge: '#f59e0b' },
            medium: { bg: '#dbeafe', border: '#3b82f6', badge: '#3b82f6' },
            low: { bg: '#f3f4f6', border: '#6b7280', badge: '#6b7280' }
        };
        
        const color = colors[severity] || colors.low;
        
        // Si aucun détail n'est disponible, afficher un message
        const hasDetails = description || code || recommendation;
        
        return `
            <div class="security-issue-item" style="background: ${color.bg}; border-left: 4px solid ${color.border}; padding: 12px; margin-bottom: 8px; border-radius: 4px;">
                <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 8px;">
                    <div style="flex: 1;">
                        <span class="security-badge ${severity}" style="background: ${color.badge}; color: white; padding: 2px 8px; border-radius: 3px; font-size: 11px; font-weight: bold; margin-right: 8px; text-transform: uppercase;">${severity}</span>
                        <span style="color: #6b7280; font-size: 12px;">Ligne ${line} • ${escapeHtml(category)}</span>
                    </div>
                </div>
                <div style="font-weight: 600; color: #1f2937; margin-bottom: 5px;">${escapeHtml(ruleName)}</div>
                ${description ? `<div style="color: #4b5563; font-size: 13px; margin-bottom: 8px;">${escapeHtml(description)}</div>` : ''}
                ${code ? `<div style="background: #1f2937; color: #f3f4f6; padding: 8px 12px; border-radius: 4px; font-family: monospace; font-size: 12px; overflow-x: auto; margin: 8px 0;">${escapeHtml(code)}</div>` : ''}
                ${recommendation ? `<div style="background: #f0fdf4; border-left: 3px solid #10b981; padding: 8px 12px; border-radius: 4px; margin-top: 8px; font-size: 13px;"><strong style="color: #059669;">Recommandation:</strong> ${escapeHtml(recommendation)}</div>` : ''}
                ${!hasDetails ? `<div style="color: #9ca3af; font-size: 12px; font-style: italic; margin-top: 8px;">Aucun détail supplémentaire disponible</div>` : ''}
            </div>
        `;
    }
    
    /**
     * Affiche les conseils de sécurité
     */
    function showSecurityTips() {
        $('#securityTipsModal').modal('show');
        $('#security-tips-content').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/security/recommendations')
            .done(function(resp) {
                let html = '';
                
                if (resp.best_practices && resp.best_practices.length > 0) {
                    html += '<h4><i class="fa fa-lightbulb-o"></i> Bonnes Pratiques</h4>';
                    resp.best_practices.forEach(practice => {
                        html += `
                            <div style="background: #f8f9fa; padding: 15px; border-radius: 6px; margin-bottom: 15px; border-left: 4px solid #667eea;">
                                <h5 style="margin-top: 0; color: #667eea;">${escapeHtml(practice.title)}</h5>
                                <p>${escapeHtml(practice.description)}</p>
                                ${practice.examples ? `
                                    <ul>
                                        ${practice.examples.map(ex => `<li>${escapeHtml(ex)}</li>`).join('')}
                                    </ul>
                                ` : ''}
                            </div>
                        `;
                    });
                }
                
                if (resp.tools && resp.tools.length > 0) {
                    html += '<h4 style="margin-top: 30px;"><i class="fa fa-wrench"></i> Outils Recommandés</h4>';
                    resp.tools.forEach(tool => {
                        html += `
                            <div style="background: #f8f9fa; padding: 15px; border-radius: 6px; margin-bottom: 10px;">
                                <h5 style="margin-top: 0;">${escapeHtml(tool.name)}</h5>
                                <p>${escapeHtml(tool.description)}</p>
                                <code style="background: #1f2937; color: #10b981; padding: 5px 10px; border-radius: 4px; display: inline-block;">${escapeHtml(tool.command)}</code>
                            </div>
                        `;
                    });
                }
                
                $('#security-tips-content').html(html);
            })
            .fail(function() {
                $('#security-tips-content').html('<p class="text-danger">Erreur de chargement des conseils</p>');
            });
    }
    
    /**
     * Affiche une erreur
     */
    function showError(message) {
        $('#errors-list').html(`
            <div class="alert alert-danger" style="margin: 15px;">
                <i class="fa fa-exclamation-triangle"></i> ${escapeHtml(message)}
            </div>
        `);
    }
    
    /**
     * Affiche une information
     */
    function showInfo(message) {
        const $alert = $(`
            <div class="alert alert-info alert-dismissible" role="alert" style="position: fixed; top: 70px; right: 20px; z-index: 9999; min-width: 300px;">
                <button type="button" class="close" data-dismiss="alert">&times;</button>
                <i class="fa fa-info-circle"></i> ${escapeHtml(message)}
            </div>
        `);
        $('body').append($alert);
        setTimeout(function() {
            $alert.fadeOut(function() { $(this).remove(); });
        }, 3000);
    }
    
    /**
     * Échappe le HTML
     */
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    // Initialiser au chargement
    $(document).ready(init);
    
    // Exposer les fonctions publiques
    window.CodeAnalyzer = {
        analyzeProject: analyzeProject,
        analyzeSecurityProject: analyzeSecurityProject
    };
    
})(jQuery);

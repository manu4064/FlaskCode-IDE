/**
 * Analyseur Simple - Erreurs et Sécurité
 */

(function() {
    'use strict';
    
    var appName = null;
    
    // Ajouter les styles CSS
    function addStyles() {
        if ($('#analyzer-styles').length === 0) {
            var styles = `
                <style id="analyzer-styles">
                    .stat-box {
                        text-align: center;
                        padding: 15px;
                        border-radius: 8px;
                        font-weight: bold;
                        margin: 5px;
                    }
                    .stat-box span {
                        font-size: 32px;
                        display: block;
                        margin-bottom: 5px;
                    }
                    .stat-box.error { background: #fee2e2; color: #dc2626; }
                    .stat-box.warning { background: #fef3c7; color: #f59e0b; }
                    .stat-box.info { background: #dbeafe; color: #3b82f6; }
                    .stat-box.critical { background: #fee2e2; color: #dc2626; }
                    .stat-box.high { background: #fef3c7; color: #f59e0b; }
                    .stat-box.medium { background: #dbeafe; color: #3b82f6; }
                    .stat-box.low { background: #f3f4f6; color: #6b7280; }
                    .stat-box.total { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; }
                    
                    .file-group {
                        margin-bottom: 15px;
                        border: 1px solid #e5e7eb;
                        border-radius: 8px;
                        overflow: hidden;
                    }
                    .file-group-header {
                        background: #f9fafb;
                        padding: 12px 15px;
                        cursor: pointer;
                        display: flex;
                        justify-content: space-between;
                        align-items: center;
                        transition: background 0.2s;
                    }
                    .file-group-header:hover {
                        background: #f3f4f6;
                    }
                    .file-name {
                        font-weight: 600;
                        color: #1f2937;
                    }
                    .file-badges {
                        display: flex;
                        gap: 5px;
                    }
                    .file-badge {
                        padding: 3px 8px;
                        border-radius: 12px;
                        font-size: 11px;
                        font-weight: 600;
                    }
                    .file-badge.error {
                        background: #dc2626;
                        color: white;
                    }
                    .file-badge.warning {
                        background: #f59e0b;
                        color: white;
                    }
                    .file-group-content {
                        padding: 15px;
                        background: white;
                    }
                    
                    .error-item, .security-issue {
                        padding: 12px;
                        margin-bottom: 10px;
                        border-radius: 6px;
                        border-left: 4px solid;
                    }
                    .error-item[data-severity="error"] {
                        background: #fee2e2;
                        border-left-color: #dc2626;
                    }
                    .error-item[data-severity="warning"] {
                        background: #fef3c7;
                        border-left-color: #f59e0b;
                    }
                    
                    .security-issue.critical {
                        background: #fee2e2;
                        border-left-color: #dc2626;
                    }
                    .security-issue.high {
                        background: #fef3c7;
                        border-left-color: #f59e0b;
                    }
                    .security-issue.medium {
                        background: #dbeafe;
                        border-left-color: #3b82f6;
                    }
                    .security-issue.low {
                        background: #f3f4f6;
                        border-left-color: #6b7280;
                    }
                    
                    .security-badge {
                        display: inline-block;
                        padding: 3px 10px;
                        border-radius: 12px;
                        font-size: 11px;
                        font-weight: 700;
                        text-transform: uppercase;
                        margin-right: 8px;
                    }
                    .security-badge.critical {
                        background: #dc2626;
                        color: white;
                    }
                    .security-badge.high {
                        background: #f59e0b;
                        color: white;
                    }
                    .security-badge.medium {
                        background: #3b82f6;
                        color: white;
                    }
                    .security-badge.low {
                        background: #6b7280;
                        color: white;
                    }
                    
                    .security-issue-title {
                        font-weight: 600;
                        color: #1f2937;
                        margin-bottom: 5px;
                    }
                    .security-issue-line {
                        font-size: 12px;
                        color: #6b7280;
                        margin: 5px 0;
                    }
                    .security-issue-recommendation {
                        margin-top: 10px;
                        padding: 10px;
                        background: #f0fdf4;
                        border-left: 3px solid #10b981;
                        border-radius: 4px;
                        font-size: 13px;
                    }
                    
                    pre {
                        background: #1f2937;
                        color: #f3f4f6;
                        padding: 10px;
                        border-radius: 4px;
                        overflow-x: auto;
                        margin: 10px 0;
                    }
                    pre code {
                        font-family: 'Courier New', monospace;
                        font-size: 12px;
                    }
                </style>
            `;
            $('head').append(styles);
        }
    }
    
    // Créer les panneaux s'ils n'existent pas
    function createPanels() {
        addStyles();
        
        if ($('#errors-panel').length === 0) {
            var errorsPanel = `
                <div id="errors-panel" class="analysis-panel" style="display: none; margin: 20px 0;">
                    <div class="panel panel-default">
                        <div class="panel-heading">
                            <h4><i class="fa fa-bug"></i> Analyse des Erreurs du Projet</h4>
                        </div>
                        <div class="panel-body">
                            <div id="errors-stats" style="display: none; margin-bottom: 15px;">
                                <div class="row">
                                    <div class="col-md-3"><div class="stat-box error"><span id="errors-count">0</span><br>ERREURS</div></div>
                                    <div class="col-md-3"><div class="stat-box warning"><span id="warnings-count">0</span><br>AVERTISSEMENTS</div></div>
                                    <div class="col-md-3"><div class="stat-box info"><span id="files-count">0</span><br>FICHIERS</div></div>
                                    <div class="col-md-3"><div class="stat-box total"><span id="total-issues">0</span><br>TOTAL</div></div>
                                </div>
                            </div>
                            <div id="errors-filters" class="btn-group" style="display: none; margin-bottom: 15px;">
                                <button class="btn btn-sm btn-default active" data-filter="all">Tous</button>
                                <button class="btn btn-sm btn-danger" data-filter="error">Erreurs</button>
                                <button class="btn btn-sm btn-warning" data-filter="warning">Avertissements</button>
                            </div>
                            <div id="errors-list"></div>
                        </div>
                    </div>
                </div>
            `;
            $('body').append(errorsPanel);
        }
        
        if ($('#security-panel').length === 0) {
            var securityPanel = `
                <div id="security-panel" class="analysis-panel" style="display: none; margin: 20px 0;">
                    <div class="panel panel-default">
                        <div class="panel-heading" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
                            <h4><i class="fa fa-shield"></i> Analyse de Sécurité</h4>
                        </div>
                        <div class="panel-body">
                            <div id="security-stats" style="display: none; margin-bottom: 15px;">
                                <div class="row">
                                    <div class="col-md-3"><div class="stat-box critical"><span id="critical-count">0</span><br>CRITICAL</div></div>
                                    <div class="col-md-3"><div class="stat-box high"><span id="high-count">0</span><br>HIGH</div></div>
                                    <div class="col-md-3"><div class="stat-box medium"><span id="medium-count">0</span><br>MEDIUM</div></div>
                                    <div class="col-md-3"><div class="stat-box low"><span id="low-count">0</span><br>LOW</div></div>
                                </div>
                                <div class="row" style="margin-top: 10px;">
                                    <div class="col-md-12"><div class="stat-box total"><span id="security-total">0</span><br>TOTAL</div></div>
                                </div>
                            </div>
                            <div id="security-filters" class="btn-group" style="display: none; margin-bottom: 15px;">
                                <button class="btn btn-sm btn-default active" data-filter="all">Tous</button>
                                <button class="btn btn-sm btn-danger" data-filter="critical">Critical</button>
                                <button class="btn btn-sm btn-warning" data-filter="high">High</button>
                                <button class="btn btn-sm btn-info" data-filter="medium">Medium</button>
                                <button class="btn btn-sm btn-default" data-filter="low">Low</button>
                            </div>
                            <div id="security-issues"></div>
                        </div>
                    </div>
                </div>
            `;
            $('body').append(securityPanel);
        }
    }
    
    // Initialisation
    function init(app) {
        appName = app;
        console.log('Analyseur initialisé pour:', appName);
        
        // Créer les panneaux
        createPanels();
        
        // Afficher les panneaux
        $('#errors-panel').show();
        $('#security-panel').show();
        
        // Boutons
        $('#analyze-project-btn, #refresh-errors, #analyze-security').click(function() {
            analyzeProject();
        });
        
        // Filtres erreurs
        $(document).on('click', '#errors-filters button', function() {
            var filter = $(this).data('filter');
            $(this).siblings().removeClass('active');
            $(this).addClass('active');
            filterErrors(filter);
        });
        
        // Filtres sécurité
        $(document).on('click', '#security-filters button', function() {
            var filter = $(this).data('filter');
            $(this).siblings().removeClass('active');
            $(this).addClass('active');
            filterSecurity(filter);
        });
    }
    
    // Analyser le projet
    function analyzeProject() {
        console.log('Analyse du projet...');
        showLoading();
        
        var url = '/' + appName + '/analyze-project';
        console.log('URL:', url);
        
        $.ajax({
            url: url,
            method: 'POST',
            timeout: 30000,
            success: function(data) {
                console.log('Résultats:', data);
                if (data.success) {
                    displayResults(data);
                } else {
                    showError(data.message || 'Erreur inconnue');
                }
            },
            error: function(xhr, status, error) {
                console.error('Erreur AJAX:', status, error, 'URL:', url);
                showError('Erreur: ' + error + ' (Status: ' + xhr.status + ')');
            }
        });
    }
    
    // Afficher le chargement
    function showLoading() {
        $('#errors-stats, #errors-filters').hide();
        $('#errors-list').html('<div class="text-center" style="padding: 40px;"><i class="fa fa-spinner fa-spin fa-3x"></i><p style="margin-top: 15px;">Analyse en cours...</p></div>');
        
        $('#security-stats, #security-filters').hide();
        $('#security-issues').html('<div class="text-center" style="padding: 40px;"><i class="fa fa-spinner fa-spin fa-3x"></i><p style="margin-top: 15px;">Analyse en cours...</p></div>');
    }
    
    // Afficher une erreur
    function showError(message) {
        $('#errors-list').html('<div class="alert alert-danger"><i class="fa fa-exclamation-circle"></i> ' + message + '</div>');
        $('#security-issues').html('<div class="alert alert-danger"><i class="fa fa-exclamation-circle"></i> ' + message + '</div>');
    }
    
    // Afficher les résultats
    function displayResults(data) {
        displayErrors(data);
        displaySecurity(data);
    }
    
    // Afficher les erreurs
    function displayErrors(data) {
        var errors = data.errors || [];
        var warnings = data.warnings || [];
        var total = errors.length + warnings.length;
        
        // Stats
        $('#errors-count').text(errors.length);
        $('#warnings-count').text(warnings.length);
        $('#files-count').text(data.files_analyzed || 0);
        $('#total-issues').text(total);
        $('#errors-stats').show();
        
        if (total === 0) {
            $('#errors-filters').hide();
            $('#errors-list').html('<div class="alert alert-success"><i class="fa fa-check-circle"></i> Aucune erreur détectée !</div>');
            return;
        }
        
        $('#errors-filters').show();
        
        // Grouper par fichier
        var files = {};
        errors.forEach(function(e) {
            var f = e.file || 'unknown';
            if (!files[f]) files[f] = {errors: [], warnings: []};
            files[f].errors.push(e);
        });
        warnings.forEach(function(w) {
            var f = w.file || 'unknown';
            if (!files[f]) files[f] = {errors: [], warnings: []};
            files[f].warnings.push(w);
        });
        
        // Afficher
        var html = '';
        Object.keys(files).sort().forEach(function(file) {
            var items = files[file];
            html += '<div class="file-group">';
            html += '<div class="file-group-header">';
            html += '<div class="file-name"><i class="fa fa-file-code-o"></i> ' + escapeHtml(file) + '</div>';
            html += '<div class="file-badges">';
            if (items.errors.length > 0) html += '<span class="file-badge error">' + items.errors.length + ' err.</span>';
            if (items.warnings.length > 0) html += '<span class="file-badge warning">' + items.warnings.length + ' avert.</span>';
            html += '</div></div>';
            html += '<div class="file-group-content">';
            
            items.errors.forEach(function(e) {
                html += createErrorHtml(e, 'error');
            });
            items.warnings.forEach(function(w) {
                html += createErrorHtml(w, 'warning');
            });
            
            html += '</div></div>';
        });
        
        $('#errors-list').html(html);
        
        // Toggle
        $('.file-group-header').click(function() {
            $(this).next('.file-group-content').slideToggle(200);
        });
    }
    
    // Créer HTML d'erreur
    function createErrorHtml(item, type) {
        var html = '<div class="error-item" data-severity="' + type + '">';
        html += '<div class="error-type">' + (item.type || type).toUpperCase() + '</div>';
        html += '<div class="error-message">' + escapeHtml(item.message) + '</div>';
        html += '<div class="error-location"><i class="fa fa-map-marker"></i> Ligne ' + item.line + ', Col ' + (item.column || 1) + '</div>';
        if (item.text) html += '<div class="error-details">' + escapeHtml(item.text) + '</div>';
        html += '</div>';
        return html;
    }
    
    // Afficher la sécurité
    function displaySecurity(data) {
        var issues = data.security_issues || [];
        
        // Compter
        var counts = {critical: 0, high: 0, medium: 0, low: 0};
        issues.forEach(function(i) {
            var sev = i.severity || 'low';
            counts[sev]++;
        });
        
        // Stats - Afficher TOUS les niveaux
        $('#critical-count').text(counts.critical);
        $('#high-count').text(counts.high);
        $('#medium-count').text(counts.medium);
        $('#low-count').text(counts.low);  // Ajout du compteur LOW
        $('#security-total').text(issues.length);
        $('#security-stats').show();
        
        if (issues.length === 0) {
            $('#security-filters').hide();
            $('#security-issues').html('<div class="alert alert-success"><i class="fa fa-shield"></i> Aucun problème de sécurité !</div>');
            return;
        }
        
        $('#security-filters').show();
        
        // Grouper par fichier
        var files = {};
        issues.forEach(function(i) {
            var f = i.file || 'unknown';
            if (!files[f]) files[f] = [];
            files[f].push(i);
        });
        
        // Afficher
        var html = '';
        Object.keys(files).sort().forEach(function(file) {
            var items = files[file];
            html += '<div class="file-group security-file-group">';
            html += '<div class="file-group-header" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">';
            html += '<div class="file-name"><i class="fa fa-file-code-o"></i> ' + escapeHtml(file) + '</div>';
            html += '<div class="file-badges"><span class="file-badge">' + items.length + ' problème(s)</span></div>';
            html += '</div>';
            html += '<div class="file-group-content security-file-content">';
            
            items.forEach(function(i) {
                html += createSecurityHtml(i);
            });
            
            html += '</div></div>';
        });
        
        $('#security-issues').html(html);
        
        // Toggle
        $('.file-group-header').click(function() {
            $(this).next('.file-group-content').slideToggle(200);
        });
    }
    
    // Créer HTML sécurité
    function createSecurityHtml(item) {
        var sev = item.severity || 'low';
        var ruleName = item.rule_name || item.name || 'Problème de sécurité';
        var description = item.description || item.message || '';
        var category = item.category || '';
        
        var html = '<div class="security-issue ' + sev + '" data-severity="' + sev + '">';
        html += '<div class="security-issue-title">';
        html += '<span class="security-badge ' + sev + '">' + sev.toUpperCase() + '</span>';
        html += escapeHtml(ruleName);
        html += '</div>';
        
        // Description
        if (description) {
            html += '<div class="security-issue-description" style="color: #6b7280; font-size: 13px; margin: 5px 0;">';
            html += escapeHtml(description);
            html += '</div>';
        }
        
        // Ligne et catégorie
        html += '<div class="security-issue-line"><i class="fa fa-map-marker"></i> Ligne ' + item.line;
        if (category) html += ' <i class="fa fa-tag"></i> ' + escapeHtml(category);
        if (item.rule_id) html += ' <span style="color: #9ca3af; font-size: 11px;">(' + escapeHtml(item.rule_id) + ')</span>';
        html += '</div>';
        
        // Code
        if (item.code) html += '<pre><code>' + escapeHtml(item.code) + '</code></pre>';
        
        // Recommandation
        if (item.recommendation) {
            html += '<div class="security-issue-recommendation"><strong><i class="fa fa-lightbulb-o"></i> Recommandation:</strong> ' + escapeHtml(item.recommendation) + '</div>';
        }
        
        html += '</div>';
        return html;
    }
    
    // Filtrer les erreurs
    function filterErrors(filter) {
        $('.error-item').each(function() {
            var sev = $(this).data('severity');
            if (filter === 'all' || sev === filter) {
                $(this).show();
            } else {
                $(this).hide();
            }
        });
        
        // Masquer les groupes vides
        $('.file-group').each(function() {
            var visible = $(this).find('.error-item:visible').length;
            $(this).toggle(visible > 0);
        });
    }
    
    // Filtrer la sécurité
    function filterSecurity(filter) {
        $('.security-issue').each(function() {
            var sev = $(this).data('severity');
            if (filter === 'all' || sev === filter) {
                $(this).show();
            } else {
                $(this).hide();
            }
        });
        
        // Masquer les groupes vides
        $('.security-file-group').each(function() {
            var visible = $(this).find('.security-issue:visible').length;
            $(this).toggle(visible > 0);
        });
    }
    
    // Échapper HTML
    function escapeHtml(text) {
        var div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    // Export global
    window.simpleAnalyzer = {
        init: init,
        analyze: analyzeProject
    };
})();

/**
 * Analyseur de projet complet - Erreurs et Sécurité
 */

var projectAnalyzer = {
    appName: null,
    currentResults: null,
    errorFilter: 'all',
    securityFilter: 'all',
    
    init: function(appName) {
        this.appName = appName;
        console.log('✅ Analyseur de projet initialisé pour:', appName);
        
        // Afficher les panneaux
        $('#errors-panel').show();
        $('#security-panel').show();
        
        // Gestionnaires des boutons principaux
        $('#analyze-project-btn, #refresh-errors').on('click', () => {
            console.log('🔍 Lancement de l\'analyse complète...');
            this.analyzeFullProject();
        });
        
        $('#analyze-security').on('click', () => {
            console.log('🔍 Lancement de l\'analyse de sécurité...');
            this.analyzeFullProject();
        });
        
        // Gestionnaires des filtres d'erreurs
        $(document).on('click', '#errors-filters button[data-filter]', function() {
            const filter = $(this).data('filter');
            projectAnalyzer.errorFilter = filter;
            projectAnalyzer.applyErrorFilter();
            $('#errors-filters button').removeClass('active');
            $(this).addClass('active');
        });
        
        // Gestionnaires des filtres de sécurité
        $(document).on('click', '#security-filters button[data-filter]', function() {
            const filter = $(this).data('filter');
            projectAnalyzer.securityFilter = filter;
            projectAnalyzer.applySecurityFilter();
            $('#security-filters button').removeClass('active');
            $(this).addClass('active');
        });
        
        // Gestionnaires expand/collapse
        $(document).on('click', '#expand-all-errors', () => {
            $('.file-group-content').slideDown(200);
        });
        
        $(document).on('click', '#collapse-all-errors', () => {
            $('.file-group-content').slideUp(200);
        });
        
        $(document).on('click', '#expand-all-security', () => {
            $('.security-file-content').slideDown(200);
        });
        
        $(document).on('click', '#collapse-all-security', () => {
            $('.security-file-content').slideUp(200);
        });
    },
    
    analyzeFullProject: function() {
        console.log('Analyse complète du projet...');
        
        // Afficher les panneaux en mode chargement
        this.showLoading();
        
        // Appeler l'API
        $.ajax({
            url: `/flaskcode/${this.appName}/analyze-project`,
            method: 'POST',
            success: (result) => {
                console.log('Résultats de l\'analyse:', result);
                this.currentResults = result;
                this.displayResults(result);
            },
            error: (xhr, status, error) => {
                console.error('Erreur lors de l\'analyse:', error);
                this.showError('Erreur lors de l\'analyse du projet: ' + error);
            }
        });
    },
    
    showLoading: function() {
        // Panneau d'erreurs
        $('#errors-stats').hide();
        $('#errors-filters').hide();
        $('#errors-list').html(`
            <div class="loading-state">
                <i class="fa fa-spinner fa-spin"></i>
                <p style="margin-top: 15px; color: #667eea; font-weight: 600;">Analyse en cours...</p>
                <p style="font-size: 12px; color: #9ca3af; margin-top: 5px;">Scan de tous les fichiers Python du projet</p>
            </div>
        `);
        
        // Panneau de sécurité
        $('#security-stats').hide();
        $('#security-filters').hide();
        $('#security-issues').html(`
            <div class="loading-state">
                <i class="fa fa-spinner fa-spin"></i>
                <p style="margin-top: 15px; color: #f5576c; font-weight: 600;">Analyse en cours...</p>
                <p style="font-size: 12px; color: #9ca3af; margin-top: 5px;">Détection des vulnérabilités de sécurité</p>
            </div>
        `);
    },
    
    showError: function(message) {
        $('#errors-list').html(`
            <div class="alert alert-danger">
                <i class="fa fa-exclamation-circle"></i> ${message}
            </div>
        `);
        
        $('#security-issues').html(`
            <div class="alert alert-danger" style="margin: 0;">
                <i class="fa fa-exclamation-circle"></i> ${message}
            </div>
        `);
    },
    
    displayResults: function(result) {
        if (!result.success) {
            this.showError(result.message || 'Erreur inconnue');
            return;
        }
        
        // Afficher les erreurs
        this.displayErrors(result);
        
        // Afficher la sécurité
        this.displaySecurity(result);
    },
    
    displayErrors: function(result) {
        const $errorsList = $('#errors-list');
        $errorsList.empty();
        
        const totalErrors = result.total_errors || 0;
        const totalWarnings = result.total_warnings || 0;
        const filesAnalyzed = result.files_analyzed || 0;
        
        // Afficher les statistiques
        $('#errors-count').text(totalErrors);
        $('#warnings-count').text(totalWarnings);
        $('#files-count').text(filesAnalyzed);
        $('#total-issues').text(totalErrors + totalWarnings);
        $('#errors-stats').show();
        
        if (totalErrors === 0 && totalWarnings === 0) {
            $('#errors-filters').hide();
            $errorsList.html(`
                <div class="empty-state">
                    <i class="fa fa-check-circle" style="color: #10b981;"></i>
                    <p style="color: #10b981; font-weight: 600;">Aucune erreur détectée !</p>
                    <p style="font-size: 14px; margin-top: 10px;">${filesAnalyzed} fichier(s) analysé(s)</p>
                </div>
            `);
            return;
        }
        
        // Afficher les filtres
        $('#errors-filters').show();
        
        // Grouper par fichier
        const fileGroups = {};
        
        result.errors.forEach(error => {
            const file = error.file || 'unknown';
            if (!fileGroups[file]) fileGroups[file] = { errors: [], warnings: [] };
            fileGroups[file].errors.push(error);
        });
        
        result.warnings.forEach(warning => {
            const file = warning.file || 'unknown';
            if (!fileGroups[file]) fileGroups[file] = { errors: [], warnings: [] };
            fileGroups[file].warnings.push(warning);
        });
        
        // Afficher par fichier
        Object.keys(fileGroups).sort().forEach(file => {
            const group = fileGroups[file];
            const $fileGroup = $('<div class="file-group">');
            
            const $fileHeader = $('<div class="file-group-header">').html(`
                <div class="file-name">
                    <i class="fa fa-file-code-o"></i>
                    <span>${this.escapeHtml(file)}</span>
                </div>
                <div class="file-badges">
                    ${group.errors.length > 0 ? `<span class="file-badge error">${group.errors.length} erreur(s)</span>` : ''}
                    ${group.warnings.length > 0 ? `<span class="file-badge warning">${group.warnings.length} avert.</span>` : ''}
                </div>
            `);
            
            const $fileContent = $('<div class="file-group-content">');
            
            // Erreurs
            group.errors.forEach(error => {
                const $item = this.createErrorItem(error, 'error');
                $fileContent.append($item);
            });
            
            // Avertissements
            group.warnings.forEach(warning => {
                const $item = this.createErrorItem(warning, 'warning');
                $fileContent.append($item);
            });
            
            $fileGroup.append($fileHeader).append($fileContent);
            
            // Toggle collapse
            $fileHeader.on('click', function() {
                $fileContent.slideToggle(200);
            });
            
            $errorsList.append($fileGroup);
        });
        
        // Appliquer le filtre actuel
        this.applyErrorFilter();
    },
    
    createErrorItem: function(item, type) {
        const $item = $('<div class="error-item">')
            .attr('data-severity', type)
            .css('cursor', 'pointer')
            .html(`
                <div class="error-type">${item.type || type.toUpperCase()}</div>
                <div class="error-message">${this.escapeHtml(item.message)}</div>
                <div class="error-time">
                    <i class="fa fa-file-o"></i> ${this.escapeHtml(item.file || 'unknown')} - 
                    Ligne ${item.line}, Colonne ${item.column || 1}
                </div>
                ${item.text ? `<div class="error-details">${this.escapeHtml(item.text)}</div>` : ''}
            `);
        
        // Cliquer pour ouvrir le fichier
        $item.on('click', () => {
            this.openFile(item.file, item.line);
        });
        
        return $item;
    },
    
    displaySecurity: function(result) {
        const $securityIssues = $('#security-issues');
        $securityIssues.empty();
        
        const issues = result.security_issues || [];
        const filesAnalyzed = result.files_analyzed || 0;
        
        // Compter par sévérité
        const counts = {
            critical: 0,
            high: 0,
            medium: 0,
            low: 0
        };
        
        issues.forEach(issue => {
            const severity = issue.severity || 'low';
            counts[severity] = (counts[severity] || 0) + 1;
        });
        
        // Afficher les statistiques
        $('#critical-count').text(counts.critical);
        $('#high-count').text(counts.high);
        $('#medium-count').text(counts.medium);
        $('#security-total').text(issues.length);
        $('#security-stats').show();
        
        if (issues.length === 0) {
            $('#security-filters').hide();
            $securityIssues.html(`
                <div class="empty-state">
                    <i class="fa fa-shield" style="color: #10b981;"></i>
                    <p style="color: #10b981; font-weight: 600;">Aucun problème de sécurité !</p>
                    <p style="font-size: 14px; margin-top: 10px;">${filesAnalyzed} fichier(s) analysé(s)</p>
                </div>
            `);
            return;
        }
        
        // Afficher les filtres
        $('#security-filters').show();
        
        // Grouper par fichier
        const fileGroups = {};
        issues.forEach(issue => {
            const file = issue.file || 'unknown';
            if (!fileGroups[file]) fileGroups[file] = [];
            fileGroups[file].push(issue);
        });
        
        // Afficher par fichier
        Object.keys(fileGroups).sort().forEach(file => {
            const fileIssues = fileGroups[file];
            
            // Compter par sévérité pour ce fichier
            const fileCounts = { critical: 0, high: 0, medium: 0, low: 0 };
            fileIssues.forEach(issue => {
                const sev = issue.severity || 'low';
                fileCounts[sev]++;
            });
            
            const $fileGroup = $('<div class="file-group security-file-group">');
            
            const $fileHeader = $('<div class="file-group-header" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">').html(`
                <div class="file-name">
                    <i class="fa fa-file-code-o"></i>
                    <span>${this.escapeHtml(file)}</span>
                </div>
                <div class="file-badges">
                    ${fileCounts.critical > 0 ? `<span class="file-badge" style="background: #dc3545;">${fileCounts.critical} critique</span>` : ''}
                    ${fileCounts.high > 0 ? `<span class="file-badge" style="background: #ffc107; color: #333;">${fileCounts.high} élevé</span>` : ''}
                    ${fileCounts.medium > 0 ? `<span class="file-badge" style="background: #17a2b8;">${fileCounts.medium} moyen</span>` : ''}
                </div>
            `);
            
            const $fileContent = $('<div class="file-group-content security-file-content">');
            
            fileIssues.forEach(issue => {
                const $issue = this.createSecurityItem(issue);
                $fileContent.append($issue);
            });
            
            $fileGroup.append($fileHeader).append($fileContent);
            
            // Toggle collapse
            $fileHeader.on('click', function() {
                $fileContent.slideToggle(200);
            });
            
            $securityIssues.append($fileGroup);
        });
        
        // Appliquer le filtre actuel
        this.applySecurityFilter();
    },
    
    createSecurityItem: function(issue) {
        const $issue = $('<div class="security-issue">')
            .addClass(issue.severity || 'low')
            .attr('data-severity', issue.severity || 'low')
            .html(`
                <div class="security-issue-title">
                    <span class="security-badge ${issue.severity || 'low'}">${(issue.severity || 'low').toUpperCase()}</span>
                    ${this.escapeHtml(issue.message)}
                </div>
                <div class="security-issue-line">
                    <i class="fa fa-map-marker"></i> Ligne ${issue.line}
                    ${issue.cwe ? `<span style="margin-left: 10px;"><i class="fa fa-tag"></i> ${issue.cwe}</span>` : ''}
                    ${issue.owasp ? `<span style="margin-left: 10px;"><i class="fa fa-shield"></i> ${issue.owasp}</span>` : ''}
                </div>
                ${issue.code ? `<pre style="margin-top: 8px; padding: 8px; background: #f5f5f5; border-radius: 4px; font-size: 12px;"><code>${this.escapeHtml(issue.code)}</code></pre>` : ''}
                ${issue.recommendation ? `<div class="security-issue-recommendation"><strong><i class="fa fa-lightbulb-o"></i> Recommandation:</strong> ${this.escapeHtml(issue.recommendation)}</div>` : ''}
            `);
        
        // Cliquer pour ouvrir le fichier
        $issue.css('cursor', 'pointer').on('click', () => {
            this.openFile(issue.file, issue.line);
        });
        
        return $issue;
    },
    
    applyErrorFilter: function() {
        const filter = this.errorFilter;
        let visibleCount = 0;
        
        $('.error-item').each(function() {
            const severity = $(this).data('severity');
            if (filter === 'all' || severity === filter) {
                $(this).show();
                visibleCount++;
            } else {
                $(this).hide();
            }
        });
        
        // Masquer les groupes de fichiers vides
        $('.file-group').each(function() {
            const visibleItems = $(this).find('.error-item:visible').length;
            if (visibleItems > 0) {
                $(this).show();
            } else {
                $(this).hide();
            }
        });
        
        console.log(`Filtre appliqué: ${filter}, ${visibleCount} élément(s) visible(s)`);
    },
    
    applySecurityFilter: function() {
        const filter = this.securityFilter;
        let visibleCount = 0;
        
        $('.security-issue').each(function() {
            const severity = $(this).data('severity');
            if (filter === 'all' || severity === filter) {
                $(this).show();
                visibleCount++;
            } else {
                $(this).hide();
            }
        });
        
        // Masquer les groupes de fichiers vides
        $('.security-file-group').each(function() {
            const visibleItems = $(this).find('.security-issue:visible').length;
            if (visibleItems > 0) {
                $(this).show();
            } else {
                $(this).hide();
            }
        });
        
        console.log(`Filtre sécurité appliqué: ${filter}, ${visibleCount} élément(s) visible(s)`);
    },
    
    openFile: function(file, line) {
        console.log('Ouverture du fichier:', file, 'ligne:', line);
        // TODO: Implémenter l'ouverture du fichier dans l'éditeur
        // Pour l'instant, on peut juste afficher un message
        alert(`Ouvrir ${file} à la ligne ${line}`);
    },
    
    escapeHtml: function(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
};

// Export global
window.projectAnalyzer = projectAnalyzer;

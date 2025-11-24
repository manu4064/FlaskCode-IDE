/**
 * Gestion du panneau de sécurité avec filtres
 */

var securityPanel = {
    currentFilter: 'all',
    allIssues: [],
    
    init: function() {
        console.log('Initialisation du panneau de sécurité');
        
        // Gestionnaire des filtres
        $('#security-filters button[data-filter]').on('click', function() {
            const filter = $(this).data('filter');
            securityPanel.applyFilter(filter);
            
            // Mettre à jour l'apparence des boutons
            $('#security-filters button').removeClass('active');
            $(this).addClass('active');
        });
    },
    
    applyFilter: function(filter) {
        this.currentFilter = filter;
        console.log('Application du filtre:', filter);
        
        // Filtrer les problèmes affichés
        $('.security-issue').each(function() {
            const $issue = $(this);
            const severity = $issue.data('severity');
            
            if (filter === 'all' || severity === filter) {
                $issue.show();
            } else {
                $issue.hide();
            }
        });
        
        // Mettre à jour le compteur
        const visibleCount = $('.security-issue:visible').length;
        console.log('Problèmes visibles:', visibleCount);
    },
    
    displayIssues: function(issues) {
        this.allIssues = issues;
        const $container = $('#security-issues');
        
        if (!issues || issues.length === 0) {
            $container.html(`
                <div class="alert alert-success" style="margin: 0;">
                    <i class="fa fa-check-circle"></i> Aucun problème de sécurité détecté !
                </div>
            `);
            $('#security-summary').hide();
            $('#security-filters').hide();
            return;
        }
        
        // Afficher le résumé et les filtres
        $('#security-summary').show();
        $('#security-filters').show();
        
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
        
        // Mettre à jour les compteurs
        $('#critical-count').text(counts.critical);
        $('#high-count').text(counts.high);
        $('#medium-count').text(counts.medium);
        $('#total-issues').text(issues.length);
        
        // Afficher les problèmes
        $container.empty();
        
        issues.forEach(issue => {
            const $issue = $('<div>')
                .addClass('security-issue')
                .addClass(issue.severity || 'low')
                .attr('data-severity', issue.severity || 'low')
                .html(`
                    <div class="security-issue-title">
                        <span class="security-badge ${issue.severity || 'low'}">${issue.severity || 'LOW'}</span>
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
            
            // Cliquer pour aller à la ligne
            $issue.css('cursor', 'pointer').on('click', function() {
                if (window.errorAnalyzer && window.errorAnalyzer.editor) {
                    window.errorAnalyzer.goToLine(issue.line, 1);
                }
            });
            
            $container.append($issue);
        });
        
        // Appliquer le filtre actuel
        this.applyFilter(this.currentFilter);
    },
    
    escapeHtml: function(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
};

// Initialiser au chargement
$(document).ready(function() {
    securityPanel.init();
});

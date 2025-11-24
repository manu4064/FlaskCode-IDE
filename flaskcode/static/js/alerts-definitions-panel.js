/**
 * Panneau des Définitions d'Alertes - Tab Overview
 * Affiche toutes les définitions des alertes avec détails complets
 */

(function() {
    'use strict';

    // Charger les règles depuis les fichiers JSON
    let securityRules = [];
    let analysisRules = [];
    let allRules = [];

    // Initialiser le panneau
    function initAlertsDefinitionsPanel() {
        console.log('🔍 Initialisation du panneau des définitions d\'alertes');
        
        // Charger les règles
        loadRules();
        
        // Créer le panneau s'il n'existe pas
        if ($('#alerts-definitions-panel').length === 0) {
            createPanel();
        }
    }

    // Charger les règles depuis les fichiers JSON
    async function loadRules() {
        try {
            // Charger les règles de sécurité
            const securityResponse = await fetch('/static/data/security_rules.json');
            const securityData = await securityResponse.json();
            securityRules = securityData.rules || [];
            
            // Charger les règles d'analyse
            const analysisResponse = await fetch('/static/data/analysis_rules.json');
            const analysisData = await analysisResponse.json();
            analysisRules = analysisData.patterns || [];
            
            // Combiner toutes les règles
            allRules = [
                ...securityRules.map(r => ({...r, type: 'security'})),
                ...analysisRules.map(r => ({...r, type: 'analysis'}))
            ];
            
            console.log(`✅ ${allRules.length} règles chargées`);
            
            // Afficher les règles
            displayRules();
            
        } catch (error) {
            console.error('❌ Erreur lors du chargement des règles:', error);
            showError('Impossible de charger les définitions des alertes');
        }
    }

    // Créer le panneau HTML
    function createPanel() {
        const panelHTML = `
            <div id="alerts-definitions-panel" style="display: none; padding: 20px; background: #f8f9fa;">
                <!-- En-tête -->
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                    <h2 style="margin: 0 0 10px 0; font-size: 1.8em;">🔍 Définitions des Alertes</h2>
                    <p style="margin: 0; opacity: 0.9;">Catalogue complet des règles de sécurité et d'analyse</p>
                </div>

                <!-- Statistiques -->
                <div id="alerts-stats" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px; margin-bottom: 20px;">
                </div>

                <!-- Filtres -->
                <div style="background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
                    <h3 style="margin: 0 0 15px 0;">🔎 Filtres</h3>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px;">
                        <div>
                            <label style="display: block; margin-bottom: 5px; font-weight: 600;">Sévérité</label>
                            <select id="filter-severity" style="width: 100%; padding: 8px; border: 2px solid #e5e7eb; border-radius: 5px;">
                                <option value="">Toutes</option>
                                <option value="critical">Critical</option>
                                <option value="high">High</option>
                                <option value="medium">Medium</option>
                                <option value="low">Low</option>
                                <option value="info">Info</option>
                            </select>
                        </div>
                        <div>
                            <label style="display: block; margin-bottom: 5px; font-weight: 600;">Type</label>
                            <select id="filter-type" style="width: 100%; padding: 8px; border: 2px solid #e5e7eb; border-radius: 5px;">
                                <option value="">Tous</option>
                                <option value="security">Sécurité</option>
                                <option value="analysis">Analyse</option>
                            </select>
                        </div>
                        <div>
                            <label style="display: block; margin-bottom: 5px; font-weight: 600;">Recherche</label>
                            <input type="text" id="filter-search" placeholder="ID, nom, description..." style="width: 100%; padding: 8px; border: 2px solid #e5e7eb; border-radius: 5px;">
                        </div>
                        <div style="display: flex; align-items: flex-end;">
                            <button onclick="window.AlertsDefinitions.applyFilters()" style="padding: 8px 20px; background: #667eea; color: white; border: none; border-radius: 5px; cursor: pointer; font-weight: 600;">
                                Filtrer
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Liste des alertes -->
                <div id="alerts-list"></div>
            </div>
        `;

        // Ajouter au DOM (dans le conteneur principal de l'éditeur)
        if ($('.editor-container').length > 0) {
            $('.editor-container').append(panelHTML);
        } else {
            $('body').append(panelHTML);
        }
    }

    // Afficher les statistiques
    function displayStats(rules) {
        const stats = {
            total: rules.length,
            critical: rules.filter(r => (r.severity || '').toLowerCase() === 'critical').length,
            high: rules.filter(r => (r.severity || '').toLowerCase() === 'high').length,
            medium: rules.filter(r => (r.severity || '').toLowerCase() === 'medium').length,
            low: rules.filter(r => (r.severity || '').toLowerCase() === 'low').length,
            info: rules.filter(r => (r.severity || '').toLowerCase() === 'info').length
        };

        const statsHTML = `
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 15px; border-radius: 8px; text-align: center;">
                <div style="font-size: 2em; font-weight: bold;">${stats.total}</div>
                <div style="opacity: 0.9;">Total</div>
            </div>
            <div style="background: white; padding: 15px; border-radius: 8px; text-align: center; border-left: 4px solid #dc2626;">
                <div style="font-size: 2em; font-weight: bold; color: #dc2626;">${stats.critical}</div>
                <div style="color: #6b7280;">🔴 Critical</div>
            </div>
            <div style="background: white; padding: 15px; border-radius: 8px; text-align: center; border-left: 4px solid #f59e0b;">
                <div style="font-size: 2em; font-weight: bold; color: #f59e0b;">${stats.high}</div>
                <div style="color: #6b7280;">🟠 High</div>
            </div>
            <div style="background: white; padding: 15px; border-radius: 8px; text-align: center; border-left: 4px solid #3b82f6;">
                <div style="font-size: 2em; font-weight: bold; color: #3b82f6;">${stats.medium}</div>
                <div style="color: #6b7280;">🟡 Medium</div>
            </div>
            <div style="background: white; padding: 15px; border-radius: 8px; text-align: center; border-left: 4px solid #10b981;">
                <div style="font-size: 2em; font-weight: bold; color: #10b981;">${stats.low}</div>
                <div style="color: #6b7280;">🟢 Low</div>
            </div>
            <div style="background: white; padding: 15px; border-radius: 8px; text-align: center; border-left: 4px solid #6b7280;">
                <div style="font-size: 2em; font-weight: bold; color: #6b7280;">${stats.info}</div>
                <div style="color: #6b7280;">🔵 Info</div>
            </div>
        `;

        $('#alerts-stats').html(statsHTML);
    }

    // Afficher les règles
    function displayRules(rules = allRules) {
        displayStats(rules);

        if (rules.length === 0) {
            $('#alerts-list').html(`
                <div style="text-align: center; padding: 60px; color: #6b7280;">
                    <div style="font-size: 4em; margin-bottom: 20px;">🔍</div>
                    <h3>Aucune alerte trouvée</h3>
                    <p>Essayez de modifier vos filtres</p>
                </div>
            `);
            return;
        }

        const rulesHTML = rules.map(rule => createRuleCard(rule)).join('');
        $('#alerts-list').html(rulesHTML);
    }

    // Créer une carte pour une règle
    function createRuleCard(rule) {
        const severity = (rule.severity || 'info').toLowerCase();
        const severityColors = {
            critical: '#dc2626',
            high: '#f59e0b',
            medium: '#3b82f6',
            low: '#10b981',
            info: '#6b7280'
        };
        const severityEmojis = {
            critical: '🔴',
            high: '🟠',
            medium: '🟡',
            low: '🟢',
            info: '🔵'
        };

        const color = severityColors[severity] || '#6b7280';
        const emoji = severityEmojis[severity] || '⚪';

        return `
            <div style="background: white; border-radius: 10px; padding: 20px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); border-left: 5px solid ${color};">
                <!-- En-tête -->
                <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 15px;">
                    <div style="flex: 1;">
                        <h3 style="margin: 0 0 5px 0; color: #1f2937; font-size: 1.2em;">
                            ${emoji} ${escapeHtml(rule.name || 'Sans nom')}
                        </h3>
                        <div style="font-family: monospace; color: #6b7280; font-size: 0.9em;">
                            ID: ${escapeHtml(rule.id)}
                        </div>
                    </div>
                    <span style="padding: 5px 15px; border-radius: 20px; background: ${color}; color: white; font-weight: 600; font-size: 0.85em; text-transform: uppercase;">
                        ${severity}
                    </span>
                </div>

                <!-- Description -->
                ${rule.description ? `
                    <div style="margin-bottom: 15px;">
                        <h4 style="margin: 0 0 8px 0; color: #374151; font-size: 1em;">📝 Description</h4>
                        <p style="margin: 0; color: #4b5563; line-height: 1.6;">${escapeHtml(rule.description)}</p>
                    </div>
                ` : ''}

                <!-- Pattern -->
                ${rule.pattern ? `
                    <div style="margin-bottom: 15px;">
                        <h4 style="margin: 0 0 8px 0; color: #374151; font-size: 1em;">🔍 Pattern de détection</h4>
                        <div style="background: #f3f4f6; padding: 10px; border-radius: 5px; font-family: monospace; font-size: 0.85em; overflow-x: auto; border: 1px solid #e5e7eb;">
                            ${escapeHtml(rule.pattern)}
                        </div>
                    </div>
                ` : ''}

                <!-- Recommandation -->
                ${rule.recommendation ? `
                    <div style="background: #ecfdf5; border-left: 4px solid #10b981; padding: 15px; border-radius: 5px; margin-bottom: 15px;">
                        <h4 style="margin: 0 0 10px 0; color: #10b981; font-size: 1em;">💡 Recommandation</h4>
                        <p style="margin: 0; color: #065f46; line-height: 1.6;">${escapeHtml(rule.recommendation)}</p>
                    </div>
                ` : ''}

                <!-- Tags -->
                <div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 15px;">
                    ${rule.category ? `<span style="padding: 5px 12px; border-radius: 15px; background: #dbeafe; color: #1e40af; font-size: 0.85em; font-weight: 500;">📂 ${escapeHtml(rule.category)}</span>` : ''}
                    ${rule.standard || rule.source ? `<span style="padding: 5px 12px; border-radius: 15px; background: #fef3c7; color: #92400e; font-size: 0.85em; font-weight: 500;">📋 ${escapeHtml(rule.standard || rule.source)}</span>` : ''}
                    ${rule.cwe ? `<span style="padding: 5px 12px; border-radius: 15px; background: #fee2e2; color: #991b1b; font-size: 0.85em; font-weight: 500;">🔐 ${escapeHtml(rule.cwe)}</span>` : ''}
                    ${rule.owasp ? `<span style="padding: 5px 12px; border-radius: 15px; background: #d1fae5; color: #065f46; font-size: 0.85em; font-weight: 500;">🛡️ ${escapeHtml(rule.owasp)}</span>` : ''}
                    ${rule.type ? `<span style="padding: 5px 12px; border-radius: 15px; background: #f3f4f6; color: #374151; font-size: 0.85em; font-weight: 500;">${rule.type === 'security' ? '🔒 Sécurité' : '📊 Analyse'}</span>` : ''}
                </div>

                <!-- Source -->
                ${rule.source || rule.standard ? `
                    <div style="margin-top: 15px; padding: 10px; background: #f9fafb; border-radius: 5px; font-size: 0.9em; color: #6b7280;">
                        📚 Source: ${escapeHtml(rule.source || rule.standard)}
                    </div>
                ` : ''}
            </div>
        `;
    }

    // Appliquer les filtres
    function applyFilters() {
        const severity = $('#filter-severity').val().toLowerCase();
        const type = $('#filter-type').val();
        const search = $('#filter-search').val().toLowerCase();

        let filtered = allRules.filter(rule => {
            if (severity && (rule.severity || '').toLowerCase() !== severity) return false;
            if (type && rule.type !== type) return false;
            if (search) {
                const searchText = `${rule.id} ${rule.name} ${rule.description || ''}`.toLowerCase();
                if (!searchText.includes(search)) return false;
            }
            return true;
        });

        displayRules(filtered);
    }

    // Échapper le HTML
    function escapeHtml(text) {
        if (!text) return '';
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // Afficher une erreur
    function showError(message) {
        $('#alerts-list').html(`
            <div style="background: #fee2e2; border-left: 4px solid #dc2626; padding: 20px; border-radius: 8px;">
                <h3 style="margin: 0 0 10px 0; color: #dc2626;">❌ Erreur</h3>
                <p style="margin: 0; color: #991b1b;">${escapeHtml(message)}</p>
            </div>
        `);
    }

    // Afficher/masquer le panneau
    function togglePanel(show) {
        if (show) {
            $('#alerts-definitions-panel').show();
        } else {
            $('#alerts-definitions-panel').hide();
        }
    }

    // Exposer les fonctions publiques
    window.AlertsDefinitions = {
        init: initAlertsDefinitionsPanel,
        show: () => togglePanel(true),
        hide: () => togglePanel(false),
        applyFilters: applyFilters,
        reload: loadRules
    };

    // Auto-initialisation au chargement du DOM
    $(document).ready(function() {
        initAlertsDefinitionsPanel();
    });

})();

/**
 * Panneau de statistiques de sécurité pour l'analyse de code
 */

(function($) {
    'use strict';
    
    /**
     * Crée et affiche le panneau de statistiques de sécurité
     */
    function createSecurityStatsPanel() {
        // Vérifier si le panneau existe déjà
        if ($('#security-stats-panel').length > 0) {
            return;
        }
        
        const panelHTML = `
            <div id="security-stats-panel" style="
                position: fixed;
                top: 80px;
                right: 20px;
                width: 320px;
                background: white;
                border-radius: 12px;
                box-shadow: 0 8px 24px rgba(0,0,0,0.15);
                z-index: 1000;
                display: none;
                max-height: calc(100vh - 100px);
                overflow-y: auto;
            ">
                <!-- Header -->
                <div style="
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 16px 20px;
                    border-radius: 12px 12px 0 0;
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                ">
                    <div>
                        <h4 style="margin: 0; font-size: 16px; font-weight: 600;">
                            <i class="fa fa-shield"></i> Analyse de Sécurité
                        </h4>
                    </div>
                    <button id="close-security-stats" style="
                        background: rgba(255,255,255,0.2);
                        border: none;
                        color: white;
                        width: 28px;
                        height: 28px;
                        border-radius: 50%;
                        cursor: pointer;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        transition: background 0.2s;
                    " onmouseover="this.style.background='rgba(255,255,255,0.3)'" onmouseout="this.style.background='rgba(255,255,255,0.2)'">
                        <i class="fa fa-times"></i>
                    </button>
                </div>
                
                <!-- Stats -->
                <div style="padding: 20px;">
                    <!-- Bouton d'analyse -->
                    <button id="analyze-security-btn" class="btn btn-primary btn-block" style="
                        margin-bottom: 16px;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        border: none;
                        padding: 10px;
                        font-weight: 600;
                    ">
                        <i class="fa fa-search"></i> Analyser le Projet
                    </button>
                    
                    <!-- Statistiques -->
                    <div id="security-stats-content" style="display: none;">
                        <!-- Critical -->
                        <div style="
                            background: #fee2e2;
                            border-left: 4px solid #dc2626;
                            padding: 12px;
                            margin-bottom: 10px;
                            border-radius: 6px;
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                        ">
                            <div>
                                <div style="font-size: 11px; color: #991b1b; font-weight: 600; text-transform: uppercase;">Critical</div>
                                <div style="font-size: 24px; font-weight: 700; color: #dc2626;" id="stat-critical">0</div>
                            </div>
                            <i class="fa fa-exclamation-circle" style="font-size: 32px; color: #dc2626; opacity: 0.3;"></i>
                        </div>
                        
                        <!-- High -->
                        <div style="
                            background: #fef3c7;
                            border-left: 4px solid #f59e0b;
                            padding: 12px;
                            margin-bottom: 10px;
                            border-radius: 6px;
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                        ">
                            <div>
                                <div style="font-size: 11px; color: #92400e; font-weight: 600; text-transform: uppercase;">High</div>
                                <div style="font-size: 24px; font-weight: 700; color: #f59e0b;" id="stat-high">0</div>
                            </div>
                            <i class="fa fa-exclamation-triangle" style="font-size: 32px; color: #f59e0b; opacity: 0.3;"></i>
                        </div>
                        
                        <!-- Medium -->
                        <div style="
                            background: #dbeafe;
                            border-left: 4px solid #3b82f6;
                            padding: 12px;
                            margin-bottom: 10px;
                            border-radius: 6px;
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                        ">
                            <div>
                                <div style="font-size: 11px; color: #1e40af; font-weight: 600; text-transform: uppercase;">Medium</div>
                                <div style="font-size: 24px; font-weight: 700; color: #3b82f6;" id="stat-medium">0</div>
                            </div>
                            <i class="fa fa-info-circle" style="font-size: 32px; color: #3b82f6; opacity: 0.3;"></i>
                        </div>
                        
                        <!-- Low -->
                        <div style="
                            background: #f3f4f6;
                            border-left: 4px solid: #6b7280;
                            padding: 12px;
                            margin-bottom: 10px;
                            border-radius: 6px;
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                        ">
                            <div>
                                <div style="font-size: 11px; color: #374151; font-weight: 600; text-transform: uppercase;">Low</div>
                                <div style="font-size: 24px; font-weight: 700; color: #6b7280;" id="stat-low">0</div>
                            </div>
                            <i class="fa fa-check-circle" style="font-size: 32px; color: #6b7280; opacity: 0.3;"></i>
                        </div>
                        
                        <!-- Total -->
                        <div style="
                            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                            color: white;
                            padding: 12px;
                            border-radius: 6px;
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                            margin-top: 16px;
                        ">
                            <div>
                                <div style="font-size: 11px; opacity: 0.9; font-weight: 600; text-transform: uppercase;">Total</div>
                                <div style="font-size: 24px; font-weight: 700;" id="stat-total">0</div>
                            </div>
                            <i class="fa fa-list" style="font-size: 32px; opacity: 0.3;"></i>
                        </div>
                        
                        <!-- Bouton voir détails -->
                        <button id="view-security-details" class="btn btn-default btn-block" style="margin-top: 16px;">
                            <i class="fa fa-list-ul"></i> Voir les Détails
                        </button>
                    </div>
                    
                    <!-- Message de chargement -->
                    <div id="security-stats-loading" style="display: none; text-align: center; padding: 20px;">
                        <i class="fa fa-spinner fa-spin fa-2x" style="color: #667eea;"></i>
                        <p style="margin-top: 10px; color: #6b7280;">Analyse en cours...</p>
                    </div>
                    
                    <!-- Message d'erreur -->
                    <div id="security-stats-error" style="display: none; padding: 12px; background: #fee2e2; border-radius: 6px; color: #991b1b;">
                        <i class="fa fa-exclamation-triangle"></i> <span id="security-stats-error-msg"></span>
                    </div>
                </div>
            </div>
        `;
        
        $('body').append(panelHTML);
        
        // Event handlers
        $('#close-security-stats').on('click', function() {
            $('#security-stats-panel').fadeOut(200);
        });
        
        $('#analyze-security-btn').on('click', function() {
            analyzeProjectSecurity();
        });
        
        $('#view-security-details').on('click', function() {
            // Ouvrir le gestionnaire de sécurité ou afficher les détails
            window.location.href = window.location.pathname.replace('/resource/', '/security-manager');
        });
    }
    
    /**
     * Affiche le panneau de statistiques
     */
    function showSecurityStatsPanel() {
        createSecurityStatsPanel();
        $('#security-stats-panel').fadeIn(200);
    }
    
    /**
     * Met à jour les statistiques affichées
     */
    function updateSecurityStats(stats) {
        $('#stat-critical').text(stats.critical || 0);
        $('#stat-high').text(stats.high || 0);
        $('#stat-medium').text(stats.medium || 0);
        $('#stat-low').text(stats.low || 0);
        $('#stat-total').text(stats.total || 0);
        
        $('#security-stats-loading').hide();
        $('#security-stats-error').hide();
        $('#security-stats-content').fadeIn(200);
    }
    
    /**
     * Analyse la sécurité du projet
     */
    function analyzeProjectSecurity() {
        const appName = window.APP_NAME || getAppNameFromUrl();
        
        if (!appName) {
            showSecurityError('Impossible de déterminer le nom de l\'application');
            return;
        }
        
        $('#security-stats-content').hide();
        $('#security-stats-error').hide();
        $('#security-stats-loading').show();
        $('#analyze-security-btn').prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Analyse...');
        
        $.post(`/${appName}/analyze-project`)
            .done(function(resp) {
                if (resp.success && resp.stats) {
                    updateSecurityStats(resp.stats);
                } else {
                    showSecurityError(resp.message || 'Erreur d\'analyse');
                }
            })
            .fail(function(xhr) {
                showSecurityError('Erreur de communication avec le serveur');
            })
            .always(function() {
                $('#analyze-security-btn').prop('disabled', false).html('<i class="fa fa-search"></i> Analyser le Projet');
            });
    }
    
    /**
     * Affiche une erreur
     */
    function showSecurityError(message) {
        $('#security-stats-loading').hide();
        $('#security-stats-content').hide();
        $('#security-stats-error-msg').text(message);
        $('#security-stats-error').fadeIn(200);
    }
    
    /**
     * Récupère le nom de l'application depuis l'URL
     */
    function getAppNameFromUrl() {
        const path = window.location.pathname;
        const match = path.match(/\/([^\/]+)\/resource/);
        return match ? match[1] : null;
    }
    
    /**
     * Ajoute un bouton dans la barre d'outils pour ouvrir le panneau
     */
    function addSecurityButton() {
        // Chercher la barre d'outils
        const toolbar = $('.editor-toolbar, .navbar-right, .pull-right').first();
        
        if (toolbar.length > 0) {
            const button = $(`
                <!-- <button id="toggle-security-stats" class="btn btn-default" style="margin-left: 5px;" title="Analyse de Sécurité">
                    <i class="fa fa-shield"></i> Sécurité
                 </button>-->
            `);
            
            button.on('click', function() {
                showSecurityStatsPanel();
            });
            
            toolbar.append(button);
        }
    }
    
    // Initialisation au chargement de la page
    $(document).ready(function() {
        addSecurityButton();
        
        // Créer le panneau (caché)
        createSecurityStatsPanel();
    });
    
    // Exposer les fonctions publiques
    window.SecurityStatsPanel = {
        show: showSecurityStatsPanel,
        updateStats: updateSecurityStats,
        analyze: analyzeProjectSecurity
    };
    
})(jQuery);

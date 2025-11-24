/**
 * Gestion des contrôles d'application (Run, Stop, Export, Preview)
 */
(function($) {
    'use strict';
    
    var appName = null;
    var appRunning = false;
    var appUrl = null;
    var sidePanelOpen = false;
    var minimapEnabled = false;
    
    // Initialisation
    $(document).ready(function() {
        appName = flaskcode.config.get('appName');
        
        // Initialiser les panneaux fermés au démarrage
        console.log('🔧 Initialisation des panneaux');
        $('#terminal-panel').css({
            'display': 'none',
            'width': '0'
        });
        $('#preview-panel').css({
            'display': 'none',
            'width': '0'
        });
        console.log('✅ Panneaux initialisés (fermés)');
        
        // Bouton Run
        $('#run-app').on('click', function(e) {
            e.preventDefault();
            runApp();
        });
        
        // Bouton Stop
        $('#stop-app').on('click', function(e) {
            e.preventDefault();
            stopApp();
        });
        
        // Bouton Export
        $('#export-app').on('click', function(e) {
            e.preventDefault();
            exportApp();
        });
        
        // Toggle Minimap
        $('#toggle-minimap').on('click', function(e) {
            e.preventDefault();
            toggleMinimap();
        });
        
        // Toggle Terminal
        $('#toggle-terminal').on('click', function(e) {
            e.preventDefault();
            toggleTerminal();
        });
        
        // Toggle Preview
        $('#toggle-preview').on('click', function(e) {
            e.preventDefault();
            togglePreview();
        });
        
        // Fermer les panneaux
        $('#terminal-close').on('click', function() {
            toggleTerminal();
        });
        
        $('#preview-close').on('click', function() {
            togglePreview();
        });
        
        // Refresh Preview
        $('#preview-refresh').on('click', function() {
            refreshPreview();
        });
        
        // Ouvrir Preview dans nouvel onglet
        $('#preview-open').on('click', function() {
            if (appUrl) {
                window.open(appUrl, '_blank');
            }
        });
    });
    
    // Exécuter l'application
    function runApp() {
        var $btn = $('#run-app');
        $btn.find('.badge').html('<i class="fa fa-spinner fa-spin"></i> Démarrage...');
        
        console.log('🚀 Démarrage de l\'application:', appName);
        
        $.post('/apps/' + appName + '/start')
            .done(function(resp) {
                console.log('📥 Réponse du serveur:', resp);
                console.log('📥 Type de réponse:', typeof resp);
                console.log('📥 Clés disponibles:', Object.keys(resp));
                
                if (resp.success) {
                    appRunning = true;
                    
                    // Essayer différents champs pour l'URL
                    appUrl = resp.url || resp.app_url || resp.address || resp.link;
                    
                    // Si pas d'URL, construire à partir du port
                    if (!appUrl && resp.port) {
                        appUrl = 'http://localhost:' + resp.port;
                    }
                    
                    // Si toujours pas d'URL, construire à partir de l'host
                    if (!appUrl && resp.host && resp.port) {
                        appUrl = 'http://' + resp.host + ':' + resp.port;
                    }
                    
                    console.log('✅ Application démarrée sur:', appUrl);
                    console.log('📊 Détails:', {
                        url: resp.url,
                        port: resp.port,
                        host: resp.host,
                        appUrl: appUrl
                    });
                    
                    // Mettre à jour l'interface
                    $('#run-app').hide();
                    $('#stop-app').show();
                    $('#toggle-preview').show();
                    
                    // Afficher le lien
                    $('#app-url-text').text(appUrl);
                    $('#app-url-link').attr('href', appUrl);
                    $('#app-running-link').show();
                    
                    // Notification
                    showNotification('success', 'Application démarrée sur ' + appUrl);
                    
                    // Ouvrir automatiquement le preview si URL disponible
                    if (appUrl) {
                        setTimeout(function() {
                            console.log('🔄 Ouverture automatique du preview');
                            togglePreview();
                        }, 500);
                    } else {
                        console.warn('⚠️ Pas d\'URL disponible, preview non ouvert');
                        showNotification('warning', 'Application démarrée mais URL non disponible');
                    }
                } else {
                    console.error('❌ Erreur:', resp.message);
                    showNotification('error', resp.message || 'Erreur lors du démarrage');
                }
            })
            .fail(function(xhr, status, error) {
                console.error('❌ Échec de la requête:', status, error);
                showNotification('error', 'Erreur de connexion au serveur');
            })
            .always(function() {
                $btn.find('.badge').html('<i class="fa fa-play"></i> Run');
            });
    }
    
    // Arrêter l'application
    function stopApp() {
        var $btn = $('#stop-app');
        $btn.find('.badge').html('<i class="fa fa-spinner fa-spin"></i> Arrêt...');
        
        $.post('/apps/' + appName + '/stop')
            .done(function(resp) {
                if (resp.success) {
                    appRunning = false;
                    appUrl = null;
                    
                    // Mettre à jour l'interface
                    $('#stop-app').hide();
                    $('#run-app').show();
                    $('#toggle-preview').hide();
                    $('#app-running-link').hide();
                    
                    // Fermer le preview si ouvert
                    if ($('#preview-panel').css('display') !== 'none') {
                        togglePreview();
                    }
                    
                    showNotification('success', 'Application arrêtée');
                } else {
                    showNotification('error', resp.message || 'Erreur lors de l\'arrêt');
                }
            })
            .fail(function() {
                showNotification('error', 'Erreur de connexion au serveur');
            })
            .always(function() {
                $btn.find('.badge').html('<i class="fa fa-stop"></i> Stop');
            });
    }
    
    // Exporter l'application
    function exportApp() {
        var $btn = $('#export-app');
        $btn.find('.badge').html('<i class="fa fa-spinner fa-spin"></i> Export...');
        
        // Télécharger le fichier
        window.location.href = '/apps/' + appName + '/export';
        
        setTimeout(function() {
            $btn.find('.badge').html('<i class="fa fa-download"></i> Export');
            showNotification('info', 'Export en cours de téléchargement...');
        }, 500);
    }
    
    // Toggle Minimap
    function toggleMinimap() {
        if (flaskcode.editorWidget && flaskcode.editorWidget.editor) {
            minimapEnabled = !minimapEnabled;
            flaskcode.editorWidget.editor.updateOptions({
                minimap: {
                    enabled: minimapEnabled
                }
            });
            
            var status = minimapEnabled ? 'activée' : 'désactivée';
            showNotification('info', 'Minimap ' + status);
        }
    }
    
    // Toggle Terminal Panel
    function toggleTerminal() {
        console.log('💻 Toggle Terminal');
        
        var $terminalPanel = $('#terminal-panel');
        var $previewPanel = $('#preview-panel');
        var $editor = $('#editor-container');
        
        // Vérifier si le terminal est visible (display: block ET width > 5px pour éviter les valeurs résiduelles)
        var currentWidth = parseInt($terminalPanel.css('width')) || 0;
        var isOpen = $terminalPanel.css('display') === 'block' && currentWidth > 5;
        
        console.log('Terminal actuellement:', isOpen ? 'ouvert' : 'fermé');
        console.log('Display:', $terminalPanel.css('display'), 'Width:', currentWidth + 'px');
        
        if (isOpen) {
            // Fermer le terminal
            console.log('→ Fermeture du terminal');
            $terminalPanel.css({
                'width': '0',
                'display': 'none'
            });
            $editor.css('flex', '1');
        } else {
            // Fermer le preview si ouvert
            console.log('→ Ouverture du terminal');
            $previewPanel.css({
                'width': '0',
                'display': 'none'
            });
            
            // Ouvrir le terminal
            $terminalPanel.css({
                'display': 'block',
                'width': '40%',
                'height': '100%'
            });
            $editor.css('flex', '1');
            
            console.log('✅ Terminal ouvert - Display:', $terminalPanel.css('display'), 'Width:', $terminalPanel.css('width'));
        }
        
        // Redimensionner l'éditeur
        resizeEditor();
    }
    
    // Toggle Preview Panel
    function togglePreview() {
        console.log('👁️ Toggle Preview');
        
        var $terminalPanel = $('#terminal-panel');
        var $previewPanel = $('#preview-panel');
        var $editor = $('#editor-container');
        
        // Vérifier si le preview est visible (display: block ET width > 5px pour éviter les valeurs résiduelles)
        var currentWidth = parseInt($previewPanel.css('width')) || 0;
        var isOpen = $previewPanel.css('display') === 'block' && currentWidth > 5;
        
        console.log('Preview actuellement:', isOpen ? 'ouvert' : 'fermé');
        console.log('Display:', $previewPanel.css('display'), 'Width:', currentWidth + 'px');
        
        if (isOpen) {
            // Fermer le preview
            console.log('→ Fermeture du preview');
            $previewPanel.css({
                'width': '0',
                'display': 'none'
            });
            $editor.css('flex', '1');
        } else {
            // Fermer le terminal si ouvert
            console.log('→ Ouverture du preview');
            $terminalPanel.css({
                'width': '0',
                'display': 'none'
            });
            
            // Ouvrir le preview
            $previewPanel.css({
                'display': 'block',
                'width': '50%'
            });
            $editor.css('flex', '1');
            
            // Charger le preview
            loadPreview();
        }
        
        // Redimensionner l'éditeur
        resizeEditor();
    }
    
    // Fermer tous les panneaux
    function closeAllPanels() {
        $('#terminal-panel').css({
            'width': '0',
            'display': 'none'
        });
        $('#preview-panel').css({
            'width': '0',
            'display': 'none'
        });
        $('#editor-container').css('flex', '1');
        resizeEditor();
    }
    
    // Redimensionner l'éditeur
    function resizeEditor() {
        if (flaskcode.editorWidget && flaskcode.editorWidget.editor) {
            setTimeout(function() {
                flaskcode.editorWidget.editor.layout();
            }, 350);
        }
    }
    
    // Charger le preview
    function loadPreview() {
        if (appUrl) {
            console.log('🔍 Chargement du preview:', appUrl);
            
            // Utiliser le proxy pour éviter les problèmes CORS
            var proxyUrl = '/apps/' + appName + '/proxy';
            console.log('🔄 Utilisation du proxy:', proxyUrl);
            
            // Afficher l'URL originale dans le header du preview
            $('#preview-url-display').text(appUrl);
            
            // Afficher le loading
            $('#preview-loading').show();
            
            // Charger l'iframe
            var $frame = $('#preview-frame');
            
            // Supprimer les anciens event listeners
            $frame.off('load error');
            
            // Gérer le chargement réussi
            $frame.on('load', function() {
                console.log('✅ Preview chargé avec succès via proxy');
                $('#preview-loading').fadeOut(300);
            });
            
            // Gérer les erreurs de chargement
            $frame.on('error', function() {
                console.error('❌ Erreur de chargement du preview');
                $('#preview-loading').html(
                    '<i class="fa fa-exclamation-triangle fa-3x" style="color: #ef4444;"></i>' +
                    '<p style="margin-top: 15px; color: #ef4444;">Erreur de chargement</p>' +
                    '<p style="font-size: 12px; color: #6b7280;">Essayez d\'ouvrir dans un nouvel onglet</p>' +
                    '<button class="btn btn-primary" style="margin-top: 10px;" onclick="window.open(\'' + appUrl + '\', \'_blank\')">Ouvrir dans un nouvel onglet</button>'
                );
            });
            
            // Charger via le proxy
            $frame.attr('src', proxyUrl);
            
            // Timeout de sécurité (10 secondes)
            setTimeout(function() {
                if ($('#preview-loading').is(':visible')) {
                    console.warn('⚠️ Timeout du chargement du preview');
                    $('#preview-loading').fadeOut(300);
                }
            }, 10000);
        } else {
            console.error('❌ Pas d\'URL d\'application disponible');
            showNotification('error', 'Aucune URL d\'application disponible');
        }
    }
    
    // Rafraîchir le preview
    function refreshPreview() {
        if (appUrl) {
            console.log('🔄 Rafraîchissement du preview');
            $('#preview-loading').show();
            $('#preview-loading').html(
                '<i class="fa fa-spinner fa-spin fa-3x" style="color: #3b82f6;"></i>' +
                '<p style="margin-top: 15px; color: #6b7280;">Rafraîchissement...</p>'
            );
            
            var $frame = $('#preview-frame');
            var src = $frame.attr('src');
            
            // Forcer le rechargement
            $frame.attr('src', '');
            setTimeout(function() {
                $frame.attr('src', src);
            }, 100);
        } else {
            showNotification('error', 'Aucune application en cours d\'exécution');
        }
    }
    
    // Afficher une notification
    function showNotification(type, message) {
        var colors = {
            'success': '#10b981',
            'error': '#ef4444',
            'info': '#3b82f6',
            'warning': '#f59e0b'
        };
        
        var icons = {
            'success': 'check-circle',
            'error': 'exclamation-circle',
            'info': 'info-circle',
            'warning': 'exclamation-triangle'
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
                'min-width': '300px',
                'animation': 'slideInRight 0.3s ease'
            })
            .html('<i class="fa fa-' + (icons[type] || icons.info) + '"></i> ' + message);
        
        $('body').append($notification);
        
        setTimeout(function() {
            $notification.fadeOut(300, function() {
                $(this).remove();
            });
        }, type === 'error' ? 5000 : 3000);
    }
    
})(jQuery);

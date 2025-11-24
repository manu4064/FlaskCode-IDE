/* FlaskCode - Fonctionnalités avancées de l'éditeur */
'use strict';

var flaskcodeAdvanced = window.flaskcodeAdvanced || {};

// Gestion de la réduction des dossiers
flaskcodeAdvanced.folderCollapse = {
    init: function() {
        // Ajouter des boutons de réduction/expansion pour tous les dossiers
        $('.dir-item').each(function() {
            var $item = $(this);
            if (!$item.find('.folder-toggle').length) {
                var $toggle = $('<span class="folder-toggle"><i class="fa fa-minus-square-o"></i></span>');
                $item.prepend($toggle);
            }
        });
        
        // Gérer les clics sur les boutons
        $(document).on('click', '.folder-toggle', function(e) {
            e.stopPropagation();
            var $item = $(this).closest('.dir-item');
            flaskcodeAdvanced.folderCollapse.toggle($item);
        });
    },
    
    toggle: function($item) {
        var $children = $item.find('> ul');
        if ($item.hasClass('collapsed')) {
            $children.slideDown(200);
            $item.removeClass('collapsed');
            $item.find('> .folder-toggle i').removeClass('fa-plus-square-o').addClass('fa-minus-square-o');
        } else {
            $children.slideUp(200);
            $item.addClass('collapsed');
            $item.find('> .folder-toggle i').removeClass('fa-minus-square-o').addClass('fa-plus-square-o');
        }
    },
    
    collapseAll: function() {
        $('.dir-item').each(function() {
            var $item = $(this);
            if (!$item.hasClass('collapsed')) {
                flaskcodeAdvanced.folderCollapse.toggle($item);
            }
        });
    },
    
    expandAll: function() {
        $('.dir-item').each(function() {
            var $item = $(this);
            if ($item.hasClass('collapsed')) {
                flaskcodeAdvanced.folderCollapse.toggle($item);
            }
        });
    }
};

// Terminal intégré
flaskcodeAdvanced.terminal = {
    isOpen: false,
    history: [],
    historyIndex: -1,
    
    init: function() {
        // Le terminal sera initialisé quand l'utilisateur clique sur l'onglet
    },
    
    open: function() {
        if (!this.isOpen) {
            var $terminal = $('#terminal-panel');
            var $editor = $('#editor-container');
            
            // Afficher le terminal et ajuster les tailles
            $terminal.css('display', 'block');
            setTimeout(function() {
                $terminal.css('width', '40%');
                $editor.css('flex', '0 0 60%');
                $('#terminal-input').focus();
                
                // Redimensionner l'éditeur Monaco
                if (window.editor && window.editor.layout) {
                    setTimeout(function() {
                        window.editor.layout();
                    }, 350);
                }
            }, 10);
            
            this.isOpen = true;
        }
    },
    
    close: function() {
        if (this.isOpen) {
            var $terminal = $('#terminal-panel');
            var $editor = $('#editor-container');
            
            // Masquer le terminal et restaurer la taille de l'éditeur
            $terminal.css('width', '0');
            $editor.css('flex', '1');
            
            setTimeout(function() {
                $terminal.css('display', 'none');
                
                // Redimensionner l'éditeur Monaco
                if (window.editor && window.editor.layout) {
                    window.editor.layout();
                }
            }, 300);
            
            this.isOpen = false;
        }
    },
    
    toggle: function() {
        if (this.isOpen) {
            this.close();
        } else {
            this.open();
        }
    },
    
    execute: function(command) {
        if (!command.trim()) return;
        
        // Ajouter à l'historique
        this.history.push(command);
        this.historyIndex = this.history.length;
        
        // Afficher la commande
        this.appendOutput('$ ' + command, 'command');
        
        // Envoyer au serveur
        var appName = flaskcode.config.get('appName');
        $.ajax({
            type: 'POST',
            url: '/' + appName + '/terminal/execute',
            data: { command: command },
            dataType: 'json'
        }).done(function(resp) {
            if (resp.success) {
                if (resp.stdout) {
                    flaskcodeAdvanced.terminal.appendOutput(resp.stdout, 'stdout');
                }
                if (resp.stderr) {
                    flaskcodeAdvanced.terminal.appendOutput(resp.stderr, 'stderr');
                }
            } else {
                flaskcodeAdvanced.terminal.appendOutput('Error: ' + resp.message, 'error');
            }
        }).fail(function() {
            flaskcodeAdvanced.terminal.appendOutput('Failed to execute command', 'error');
        });
    },
    
    appendOutput: function(text, type) {
        var $output = $('#terminal-output');
        var className = 'terminal-' + type;
        $output.append('<div class="' + className + '">' + text + '</div>');
        $output.scrollTop($output[0].scrollHeight);
    },
    
    clear: function() {
        $('#terminal-output').empty();
    },
    
    historyUp: function() {
        if (this.historyIndex > 0) {
            this.historyIndex--;
            $('#terminal-input').val(this.history[this.historyIndex]);
        }
    },
    
    historyDown: function() {
        if (this.historyIndex < this.history.length - 1) {
            this.historyIndex++;
            $('#terminal-input').val(this.history[this.historyIndex]);
        } else {
            this.historyIndex = this.history.length;
            $('#terminal-input').val('');
        }
    }
};

// Vue des erreurs
flaskcodeAdvanced.errors = {
    list: [],
    
    init: function() {
        // Initialiser la vue des erreurs
    },
    
    refresh: function() {
        var appName = flaskcode.config.get('appName');
        $.get('/' + appName + '/errors').done(function(resp) {
            if (resp.success) {
                flaskcodeAdvanced.errors.list = resp.errors || [];
                flaskcodeAdvanced.errors.render();
            }
        });
    },
    
    render: function() {
        var $container = $('#errors-list');
        $container.empty();
        
        if (this.list.length === 0) {
            $container.html('<div class="alert alert-success"><i class="fa fa-check"></i> Aucune erreur</div>');
            return;
        }
        
        this.list.forEach(function(error) {
            var $item = $('<div class="error-item">');
            $item.append('<div class="error-type">' + error.log_type + '</div>');
            $item.append('<div class="error-message">' + error.message + '</div>');
            $item.append('<div class="error-time">' + error.timestamp + '</div>');
            if (error.details) {
                $item.append('<div class="error-details">' + error.details + '</div>');
            }
            $container.append($item);
        });
    }
};

// Initialisation au chargement
$(function() {
    // Initialiser la réduction des dossiers
    flaskcodeAdvanced.folderCollapse.init();
    
    // Gérer le terminal
    $('#toggle-terminal').on('click', function() {
        flaskcodeAdvanced.terminal.toggle();
    });
    
    // Les boutons toggle-errors et toggle-security sont maintenant gérés
    // par le script d'analyse dans index.html qui ouvre une modale
    
    $('#terminal-input').on('keydown', function(e) {
        if (e.key === 'Enter') {
            e.preventDefault();
            var command = $(this).val();
            flaskcodeAdvanced.terminal.execute(command);
            $(this).val('');
        } else if (e.key === 'ArrowUp') {
            e.preventDefault();
            flaskcodeAdvanced.terminal.historyUp();
        } else if (e.key === 'ArrowDown') {
            e.preventDefault();
            flaskcodeAdvanced.terminal.historyDown();
        }
    });
    
    $('#terminal-clear').on('click', function() {
        flaskcodeAdvanced.terminal.clear();
    });
    
    $('#terminal-close').on('click', function() {
        flaskcodeAdvanced.terminal.close();
    });
    
    // Gérer les erreurs
    $('#refresh-errors').on('click', function() {
        flaskcodeAdvanced.errors.refresh();
    });
    
    // Boutons de réduction/expansion globale
    $('#collapse-all-folders').on('click', function() {
        flaskcodeAdvanced.folderCollapse.collapseAll();
    });
    
    $('#expand-all-folders').on('click', function() {
        flaskcodeAdvanced.folderCollapse.expandAll();
    });
});


// Gestion de l'analyse de sécurité
flaskcodeAdvanced.security = {
    init: function() {
        // Bouton analyser
        $('#analyze-security').on('click', function() {
            flaskcodeAdvanced.security.analyzeCode();
        });
        
        // Bouton conseils
        $('#show-security-tips').on('click', function() {
            flaskcodeAdvanced.security.showTips();
        });
    },
    
    analyzeCode: function() {
        if (!flaskcode.editorWidget || !flaskcode.editorWidget.editor) {
            alert('Aucun fichier ouvert');
            return;
        }
        
        var code = flaskcode.editorWidget.editor.getValue();
        var filename = flaskcode.editorWidget.currentFile || '<string>';
        
        $('#analyze-security').prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Analyse...');
        $('#security-issues').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Analyse en cours...</p>');
        
        $.post('/security/analyze', {
            code: code,
            filename: filename
        })
        .done(function(resp) {
            if (resp.success) {
                flaskcodeAdvanced.security.displayResults(resp);
            } else {
                $('#security-issues').html('<div class="alert alert-danger">Erreur: ' + resp.message + '</div>');
            }
        })
        .fail(function() {
            $('#security-issues').html('<div class="alert alert-danger">Erreur de connexion</div>');
        })
        .always(function() {
            $('#analyze-security').prop('disabled', false).html('<i class="fa fa-search"></i> Analyser');
        });
    },
    
    displayResults: function(resp) {
        var issues = resp.issues || [];
        var summary = resp.summary || {};
        
        // Afficher le résumé
        $('#critical-count').text(summary.critical || 0);
        $('#high-count').text(summary.high || 0);
        $('#medium-count').text(summary.medium || 0);
        $('#total-issues').text(summary.total || 0);
        $('#security-summary').show();
        
        // Afficher les problèmes
        if (issues.length === 0) {
            $('#security-issues').html('<div class="alert alert-success"><i class="fa fa-check"></i> <strong>Aucun problème de sécurité détecté !</strong><br>Votre code semble sûr.</div>');
        } else {
            var html = '';
            issues.forEach(function(issue) {
                html += '<div class="security-issue ' + issue.severity + '">';
                html += '<div class="security-issue-title">';
                html += '<span class="security-badge ' + issue.severity + '">' + issue.severity.toUpperCase() + '</span>';
                html += issue.message;
                html += '</div>';
                html += '<div class="security-issue-line">';
                html += '<i class="fa fa-map-marker"></i> Ligne ' + issue.line;
                html += ' | <i class="fa fa-tag"></i> ' + issue.category;
                html += ' | <code>' + issue.code + '</code>';
                html += '</div>';
                if (issue.recommendation) {
                    html += '<div class="security-issue-recommendation">';
                    html += '<i class="fa fa-lightbulb-o"></i> <strong>Recommandation:</strong> ';
                    html += issue.recommendation;
                    html += '</div>';
                }
                html += '</div>';
            });
            $('#security-issues').html(html);
        }
    },
    
    showTips: function() {
        $('#security-tips-content').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        $('#securityTipsModal').modal('show');
        
        $.get('/security/recommendations')
        .done(function(resp) {
            var html = '';
            
            // Bonnes pratiques
            if (resp.best_practices) {
                html += '<h4><i class="fa fa-check-circle"></i> Bonnes Pratiques</h4>';
                resp.best_practices.forEach(function(practice) {
                    html += '<div class="panel panel-default">';
                    html += '<div class="panel-heading"><strong>' + practice.title + '</strong></div>';
                    html += '<div class="panel-body">';
                    html += '<p>' + practice.description + '</p>';
                    html += '<ul>';
                    practice.examples.forEach(function(example) {
                        html += '<li>' + example + '</li>';
                    });
                    html += '</ul>';
                    html += '</div>';
                    html += '</div>';
                });
            }
            
            // En-têtes de sécurité
            if (resp.security_headers) {
                html += '<h4><i class="fa fa-shield"></i> En-têtes de Sécurité Recommandés</h4>';
                html += '<ul>';
                resp.security_headers.forEach(function(header) {
                    html += '<li><code>' + header + '</code></li>';
                });
                html += '</ul>';
            }
            
            // Outils
            if (resp.tools) {
                html += '<h4><i class="fa fa-wrench"></i> Outils de Sécurité</h4>';
                resp.tools.forEach(function(tool) {
                    html += '<div class="panel panel-info">';
                    html += '<div class="panel-heading"><strong>' + tool.name + '</strong></div>';
                    html += '<div class="panel-body">';
                    html += '<p>' + tool.description + '</p>';
                    html += '<pre style="background: #f5f5f5; padding: 10px; border-radius: 4px;">' + tool.command + '</pre>';
                    html += '</div>';
                    html += '</div>';
                });
            }
            
            $('#security-tips-content').html(html);
        })
        .fail(function() {
            $('#security-tips-content').html('<div class="alert alert-danger">Erreur de chargement</div>');
        });
    }
};

// Initialiser au chargement
$(function() {
    flaskcodeAdvanced.security.init();
});

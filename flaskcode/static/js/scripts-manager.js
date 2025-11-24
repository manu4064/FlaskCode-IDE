/* FlaskCode - Gestionnaire de Scripts */
'use strict';

var scriptsManager = window.scriptsManager || {};

scriptsManager.currentScriptId = null;
scriptsManager.editor = null;

// Initialiser Monaco Editor pour les scripts
scriptsManager.initEditor = function() {
    require(['vs/editor/editor.main'], function() {
        scriptsManager.editor = monaco.editor.create(document.getElementById('script-editor'), {
            value: '#!/usr/bin/env python3\n# -*- coding: utf-8 -*-\n\ndef main():\n    print("Hello World")\n\nif __name__ == "__main__":\n    main()\n',
            language: 'python',
            theme: 'vs-dark',
            automaticLayout: true,
            minimap: { enabled: false }
        });
        
        console.log('✅ Éditeur de scripts initialisé');
    });
};

// Charger tous les scripts
scriptsManager.loadScripts = function() {
    $.get('/scripts/all')
        .done(function(resp) {
            if (resp.success && resp.scripts) {
                scriptsManager.renderScripts(resp.scripts);
            } else {
                $('#scripts-list').html('<p class="text-center text-muted" style="padding:20px;">Aucun script</p>');
            }
        })
        .fail(function() {
            $('#scripts-list').html('<p class="text-center text-danger" style="padding:20px;">Erreur de chargement</p>');
        });
};

// Afficher la liste des scripts
scriptsManager.renderScripts = function(scripts) {
    if (scripts.length === 0) {
        $('#scripts-list').html('<p class="text-center text-muted" style="padding:20px;">Aucun script</p>');
        return;
    }
    
    var html = '<div class="list-group" style="margin:0;">';
    scripts.forEach(function(script) {
        html += '<a href="#" class="list-group-item script-item" data-script-id="' + script.id + '">';
        html += '<h5 class="list-group-item-heading"><i class="fa fa-file-code-o"></i> ' + script.script_name + '</h5>';
        if (script.description) {
            html += '<p class="list-group-item-text"><small>' + script.description + '</small></p>';
        }
        html += '<p class="list-group-item-text"><small class="text-muted">' + script.python_version + '</small></p>';
        html += '</a>';
    });
    html += '</div>';
    
    $('#scripts-list').html(html);
};

// Charger un script
scriptsManager.loadScript = function(scriptId) {
    $.get('/scripts/' + scriptId)
        .done(function(resp) {
            if (resp.success && resp.script) {
                scriptsManager.currentScriptId = scriptId;
                $('#script-name-display').text(resp.script.script_name);
                $('#python-version-select').val(resp.script.python_version || 'python3');
                $('#script-info').show();
                $('#save-script-btn, #execute-script-btn, #schedule-script-btn').show();
                
                // Charger le contenu
                scriptsManager.loadScriptContent(scriptId);
            }
        });
};

// Charger le contenu d'un script
scriptsManager.loadScriptContent = function(scriptId) {
    $.get('/scripts/' + scriptId + '/content')
        .done(function(resp) {
            if (resp.success && scriptsManager.editor) {
                scriptsManager.editor.setValue(resp.content);
            }
        });
};

// Sauvegarder un script
scriptsManager.saveScript = function() {
    if (!scriptsManager.currentScriptId || !scriptsManager.editor) return;
    
    var content = scriptsManager.editor.getValue();
    var pythonVersion = $('#python-version-select').val();
    
    $.post('/scripts/' + scriptsManager.currentScriptId + '/save', {
        content: content,
        python_version: pythonVersion
    })
    .done(function(resp) {
        if (resp.success) {
            alert('Script sauvegardé!');
        } else {
            alert('Erreur: ' + resp.message);
        }
    });
};

// Exécuter un script
scriptsManager.executeScript = function() {
    if (!scriptsManager.currentScriptId) return;
    
    var $btn = $('#execute-script-btn');
    $btn.prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Exécution...');
    
    $.post('/scripts/' + scriptsManager.currentScriptId + '/execute')
        .done(function(resp) {
            if (resp.success) {
                var html = '<div class="alert alert-success">';
                html += '<strong>Exécution réussie!</strong><br>';
                html += '<strong>Code de sortie:</strong> ' + resp.exit_code + '<br>';
                if (resp.stdout) {
                    html += '<strong>Sortie:</strong><pre>' + resp.stdout + '</pre>';
                }
                if (resp.stderr) {
                    html += '<strong>Erreurs:</strong><pre style="color:red;">' + resp.stderr + '</pre>';
                }
                html += '<strong>Durée:</strong> ' + resp.duration.toFixed(2) + 's';
                html += '</div>';
                $('#execution-result').html(html);
            } else {
                $('#execution-result').html('<div class="alert alert-danger">Erreur: ' + resp.message + '</div>');
            }
        })
        .fail(function() {
            $('#execution-result').html('<div class="alert alert-danger">Erreur de connexion</div>');
        })
        .always(function() {
            $btn.prop('disabled', false).html('<i class="fa fa-play"></i> Exécuter');
        });
};

// Charger les prochaines exécutions
scriptsManager.loadUpcomingExecutions = function() {
    $.get('/scripts/upcoming')
        .done(function(resp) {
            if (resp.success && resp.schedules) {
                scriptsManager.renderUpcomingExecutions(resp.schedules);
            }
        });
};

// Afficher les prochaines exécutions
scriptsManager.renderUpcomingExecutions = function(schedules) {
    if (schedules.length === 0) {
        $('#upcoming-executions').html('<p class="text-muted">Aucune exécution planifiée</p>');
        return;
    }
    
    var html = '';
    schedules.forEach(function(schedule) {
        html += '<div class="execution-card scheduled">';
        html += '<strong>' + (schedule.script_name || 'Script') + '</strong><br>';
        html += '<small>Type: ' + schedule.schedule_type + '</small><br>';
        html += '<small>Prochaine exécution: ' + new Date(schedule.next_run).toLocaleString() + '</small>';
        html += '</div>';
    });
    
    $('#upcoming-executions').html(html);
};

// Initialisation
$(function() {
    // Initialiser l'éditeur
    scriptsManager.initEditor();
    
    // Charger les scripts
    scriptsManager.loadScripts();
    
    // Charger les prochaines exécutions
    scriptsManager.loadUpcomingExecutions();
    
    // Événements
    $(document).on('click', '.script-item', function(e) {
        e.preventDefault();
        $('.script-item').removeClass('active');
        $(this).addClass('active');
        var scriptId = $(this).data('script-id');
        scriptsManager.loadScript(scriptId);
    });
    
    $('#save-script-btn').on('click', function() {
        scriptsManager.saveScript();
    });
    
    $('#execute-script-btn').on('click', function() {
        scriptsManager.executeScript();
    });
    
    $('#new-script-btn').on('click', function() {
        var name = prompt('Nom du script:');
        if (name) {
            $.post('/scripts/create', { script_name: name })
                .done(function(resp) {
                    if (resp.success) {
                        scriptsManager.loadScripts();
                        alert('Script créé!');
                    } else {
                        alert('Erreur: ' + resp.message);
                    }
                });
        }
    });
});

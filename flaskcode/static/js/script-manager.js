/* Gestionnaire de Scripts pour FlaskCode */
'use strict';

var ScriptManager = (function() {
    var appName = null;
    var currentScript = null;

    function init(app) {
        appName = app;
        loadScripts();
    }

    function loadScripts() {
        $('#scripts-list').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/' + appName + '/scripts')
            .done(function(resp) {
                if (resp.success && resp.scripts) {
                    if (resp.scripts.length > 0) {
                        var html = '<div class="list-group" style="margin: 0;">';
                        
                        resp.scripts.forEach(function(script) {
                            html += '<a href="javascript:void(0);" class="list-group-item script-item" data-script-id="' + script.id + '">';
                            html += '<h5 class="list-group-item-heading">';
                            html += '<i class="fa fa-file-code-o"></i> ' + script.script_name;
                            html += '</h5>';
                            if (script.description) {
                                html += '<p class="list-group-item-text"><small>' + script.description + '</small></p>';
                            }
                            html += '</a>';
                        });
                        
                        html += '</div>';
                        $('#scripts-list').html(html);
                        
                        // Event handlers
                        $('.script-item').on('click', function() {
                            var scriptId = $(this).data('script-id');
                            $('.script-item').removeClass('active');
                            $(this).addClass('active');
                            loadScriptDetails(scriptId);
                        });
                    } else {
                        $('#scripts-list').html('<p class="text-muted text-center">Aucun script enregistré</p>');
                    }
                } else {
                    $('#scripts-list').html('<div class="alert alert-warning">' + (resp.message || 'Erreur') + '</div>');
                }
            })
            .fail(function() {
                $('#scripts-list').html('<div class="alert alert-danger">Erreur de chargement</div>');
            });
    }

    function loadScriptDetails(scriptId) {
        currentScript = scriptId;
        $('#script-details').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/scripts/' + scriptId)
            .done(function(resp) {
                if (resp.success && resp.script) {
                    var script = resp.script;
                    
                    var html = '<h4>' + script.script_name + '</h4>';
                    html += '<p class="text-muted">' + (script.description || 'Aucune description') + '</p>';
                    html += '<hr>';
                    
                    html += '<div class="row">';
                    html += '<div class="col-md-6">';
                    html += '<p><strong>Chemin:</strong> <code>' + script.script_path + '</code></p>';
                    html += '<p><strong>Python:</strong> <code>' + script.python_version + '</code></p>';
                    html += '</div>';
                    html += '<div class="col-md-6">';
                    html += '<p><strong>Créé:</strong> ' + script.created_at + '</p>';
                    html += '<p><strong>Modifié:</strong> ' + script.updated_at + '</p>';
                    html += '</div>';
                    html += '</div>';
                    
                    html += '<hr>';
                    
                    // Boutons d'action
                    html += '<div class="btn-group" style="margin-bottom: 15px;">';
                    html += '<button class="btn btn-success" id="execute-script-btn">';
                    html += '<i class="fa fa-play"></i> Exécuter';
                    html += '</button>';
                    html += '<button class="btn btn-primary" id="schedule-script-btn">';
                    html += '<i class="fa fa-clock-o"></i> Planifier';
                    html += '</button>';
                    html += '<button class="btn btn-info" id="view-executions-btn">';
                    html += '<i class="fa fa-history"></i> Historique';
                    html += '</button>';
                    html += '<button class="btn btn-warning" id="view-schedules-btn">';
                    html += '<i class="fa fa-calendar"></i> Planifications';
                    html += '</button>';
                    html += '<button class="btn btn-danger" id="delete-script-btn">';
                    html += '<i class="fa fa-trash"></i> Supprimer';
                    html += '</button>';
                    html += '</div>';
                    
                    html += '<div id="script-action-result"></div>';
                    
                    $('#script-details').html(html);
                    
                    // Event handlers
                    $('#execute-script-btn').on('click', function() {
                        executeScript(scriptId);
                    });
                    
                    $('#schedule-script-btn').on('click', function() {
                        showScheduleModal(scriptId);
                    });
                    
                    $('#view-executions-btn').on('click', function() {
                        loadExecutions(scriptId);
                    });
                    
                    $('#view-schedules-btn').on('click', function() {
                        loadSchedules(scriptId);
                    });
                    
                    $('#delete-script-btn').on('click', function() {
                        deleteScript(scriptId);
                    });
                } else {
                    $('#script-details').html('<div class="alert alert-danger">' + (resp.message || 'Erreur') + '</div>');
                }
            })
            .fail(function() {
                $('#script-details').html('<div class="alert alert-danger">Erreur de chargement</div>');
            });
    }

    function executeScript(scriptId) {
        var $btn = $('#execute-script-btn');
        $btn.prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Exécution...');
        
        $('#script-action-result').html('<div class="alert alert-info"><i class="fa fa-spinner fa-spin"></i> Exécution en cours...</div>');
        
        $.post('/scripts/' + scriptId + '/execute')
            .done(function(resp) {
                if (resp.success) {
                    var html = '<div class="alert alert-success">';
                    html += '<strong>✓ Exécution réussie</strong><br>';
                    html += 'Durée: ' + resp.duration.toFixed(2) + 's<br>';
                    html += 'Code de sortie: ' + resp.exit_code;
                    html += '</div>';
                    
                    if (resp.stdout) {
                        html += '<h5>Sortie standard:</h5>';
                        html += '<pre style="max-height: 200px; overflow: auto;">' + resp.stdout + '</pre>';
                    }
                    
                    $('#script-action-result').html(html);
                } else {
                    var html = '<div class="alert alert-danger">';
                    html += '<strong>✗ Erreur d\'exécution</strong><br>';
                    html += resp.message || 'Erreur inconnue';
                    html += '</div>';
                    
                    if (resp.stderr) {
                        html += '<h5>Erreur:</h5>';
                        html += '<pre style="max-height: 200px; overflow: auto;">' + resp.stderr + '</pre>';
                    }
                    
                    $('#script-action-result').html(html);
                }
            })
            .fail(function() {
                $('#script-action-result').html('<div class="alert alert-danger">Erreur lors de l\'exécution</div>');
            })
            .always(function() {
                $btn.prop('disabled', false).html('<i class="fa fa-play"></i> Exécuter');
            });
    }

    function loadExecutions(scriptId) {
        $('#script-action-result').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/scripts/' + scriptId + '/executions?limit=20')
            .done(function(resp) {
                if (resp.success && resp.executions) {
                    var html = '<h5><i class="fa fa-history"></i> Historique des Exécutions</h5>';
                    
                    if (resp.executions.length > 0) {
                        html += '<div class="table-responsive">';
                        html += '<table class="table table-condensed table-striped">';
                        html += '<thead><tr>';
                        html += '<th>Date</th><th>Statut</th><th>Durée</th><th>Déclenché par</th><th>Actions</th>';
                        html += '</tr></thead><tbody>';
                        
                        resp.executions.forEach(function(exec) {
                            html += '<tr>';
                            html += '<td><small>' + exec.started_at + '</small></td>';
                            
                            var statusClass = exec.status === 'success' ? 'success' : 'danger';
                            html += '<td><span class="label label-' + statusClass + '">' + exec.status + '</span></td>';
                            
                            html += '<td>' + (exec.duration_seconds ? exec.duration_seconds.toFixed(2) + 's' : '-') + '</td>';
                            html += '<td>' + exec.triggered_by + '</td>';
                            html += '<td>';
                            html += '<button class="btn btn-xs btn-info view-exec-details" data-exec-id="' + exec.id + '">';
                            html += '<i class="fa fa-eye"></i> Détails';
                            html += '</button>';
                            html += '</td>';
                            html += '</tr>';
                        });
                        
                        html += '</tbody></table></div>';
                        
                        $('#script-action-result').html(html);
                        
                        $('.view-exec-details').on('click', function() {
                            var execId = $(this).data('exec-id');
                            var exec = resp.executions.find(function(e) { return e.id === execId; });
                            showExecutionDetails(exec);
                        });
                    } else {
                        html += '<div class="alert alert-info">Aucune exécution pour le moment</div>';
                        $('#script-action-result').html(html);
                    }
                } else {
                    $('#script-action-result').html('<div class="alert alert-danger">' + (resp.message || 'Erreur') + '</div>');
                }
            })
            .fail(function() {
                $('#script-action-result').html('<div class="alert alert-danger">Erreur de chargement</div>');
            });
    }

    function showExecutionDetails(exec) {
        var html = '<h5>Détails de l\'Exécution #' + exec.id + '</h5>';
        html += '<p><strong>Statut:</strong> <span class="label label-' + (exec.status === 'success' ? 'success' : 'danger') + '">' + exec.status + '</span></p>';
        html += '<p><strong>Début:</strong> ' + exec.started_at + '</p>';
        html += '<p><strong>Fin:</strong> ' + (exec.finished_at || '-') + '</p>';
        html += '<p><strong>Durée:</strong> ' + (exec.duration_seconds ? exec.duration_seconds.toFixed(2) + 's' : '-') + '</p>';
        html += '<p><strong>Code de sortie:</strong> ' + (exec.exit_code !== null ? exec.exit_code : '-') + '</p>';
        
        if (exec.stdout) {
            html += '<h6>Sortie standard:</h6>';
            html += '<pre style="max-height: 200px; overflow: auto; background: white; padding: 10px;">' + exec.stdout + '</pre>';
        }
        
        if (exec.stderr) {
            html += '<h6>Erreur:</h6>';
            html += '<pre style="max-height: 200px; overflow: auto; background: #fee; padding: 10px;">' + exec.stderr + '</pre>';
        }
        
        html += '<button class="btn btn-sm btn-default" onclick="ScriptManager.loadExecutions(' + currentScript + ')">';
        html += '<i class="fa fa-arrow-left"></i> Retour';
        html += '</button>';
        
        $('#script-action-result').html(html);
    }

    function loadSchedules(scriptId) {
        $('#script-action-result').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/scripts/' + scriptId + '/schedules')
            .done(function(resp) {
                if (resp.success && resp.schedules) {
                    var html = '<h5><i class="fa fa-calendar"></i> Planifications</h5>';
                    
                    if (resp.schedules.length > 0) {
                        html += '<div class="table-responsive">';
                        html += '<table class="table table-condensed table-striped">';
                        html += '<thead><tr>';
                        html += '<th>Type</th><th>Valeur</th><th>Prochaine exécution</th><th>Actif</th><th>Actions</th>';
                        html += '</tr></thead><tbody>';
                        
                        resp.schedules.forEach(function(schedule) {
                            html += '<tr>';
                            html += '<td>' + schedule.schedule_type + '</td>';
                            html += '<td><code>' + schedule.schedule_value + '</code></td>';
                            html += '<td><small>' + schedule.next_run + '</small></td>';
                            html += '<td>';
                            if (schedule.is_active) {
                                html += '<span class="label label-success">Actif</span>';
                            } else {
                                html += '<span class="label label-default">Inactif</span>';
                            }
                            html += '</td>';
                            html += '<td>';
                            html += '<button class="btn btn-xs btn-warning toggle-schedule" data-schedule-id="' + schedule.id + '" data-active="' + schedule.is_active + '">';
                            html += '<i class="fa fa-' + (schedule.is_active ? 'pause' : 'play') + '"></i>';
                            html += '</button> ';
                            html += '<button class="btn btn-xs btn-danger delete-schedule" data-schedule-id="' + schedule.id + '">';
                            html += '<i class="fa fa-trash"></i>';
                            html += '</button>';
                            html += '</td>';
                            html += '</tr>';
                        });
                        
                        html += '</tbody></table></div>';
                        
                        $('#script-action-result').html(html);
                        
                        $('.toggle-schedule').on('click', function() {
                            var scheduleId = $(this).data('schedule-id');
                            var isActive = $(this).data('active');
                            toggleSchedule(scheduleId, !isActive, scriptId);
                        });
                        
                        $('.delete-schedule').on('click', function() {
                            var scheduleId = $(this).data('schedule-id');
                            deleteSchedule(scheduleId, scriptId);
                        });
                    } else {
                        html += '<div class="alert alert-info">Aucune planification</div>';
                        $('#script-action-result').html(html);
                    }
                } else {
                    $('#script-action-result').html('<div class="alert alert-danger">' + (resp.message || 'Erreur') + '</div>');
                }
            })
            .fail(function() {
                $('#script-action-result').html('<div class="alert alert-danger">Erreur de chargement</div>');
            });
    }

    function toggleSchedule(scheduleId, isActive, scriptId) {
        $.ajax({
            type: 'PUT',
            url: '/schedules/' + scheduleId,
            data: { is_active: isActive ? 'true' : 'false' }
        })
        .done(function(resp) {
            if (resp.success) {
                loadSchedules(scriptId);
            } else {
                alert('Erreur: ' + resp.message);
            }
        });
    }

    function deleteSchedule(scheduleId, scriptId) {
        if (!confirm('Supprimer cette planification ?')) {
            return;
        }
        
        $.ajax({
            type: 'DELETE',
            url: '/schedules/' + scheduleId
        })
        .done(function(resp) {
            if (resp.success) {
                loadSchedules(scriptId);
            } else {
                alert('Erreur: ' + resp.message);
            }
        });
    }

    function showScheduleModal(scriptId) {
        $('#schedule-script-id').val(scriptId);
        $('#scheduleScriptModal').modal('show');
    }

    function scheduleScript(scriptId, scheduleType, scheduleValue) {
        var $btn = $('#schedule-script-form button[type="submit"]');
        $btn.prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Planification...');
        
        $.post('/scripts/' + scriptId + '/schedule', {
            schedule_type: scheduleType,
            schedule_value: scheduleValue
        })
        .done(function(resp) {
            if (resp.success) {
                $('.schedule-script-msg').html('<div class="alert alert-success">Planification créée</div>');
                setTimeout(function() {
                    $('#scheduleScriptModal').modal('hide');
                    $('.schedule-script-msg').empty();
                    loadScriptDetails(scriptId);
                }, 1500);
            } else {
                $('.schedule-script-msg').html('<div class="alert alert-danger">' + resp.message + '</div>');
            }
        })
        .fail(function() {
            $('.schedule-script-msg').html('<div class="alert alert-danger">Erreur</div>');
        })
        .always(function() {
            $btn.prop('disabled', false).html('<i class="fa fa-clock-o"></i> Planifier');
        });
    }

    function registerScript(scriptName, scriptPath, description, pythonVersion) {
        var $btn = $('#register-script-form button[type="submit"]');
        $btn.prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Enregistrement...');
        
        $.post('/' + appName + '/scripts', {
            script_name: scriptName,
            script_path: scriptPath,
            description: description,
            python_version: pythonVersion
        })
        .done(function(resp) {
            if (resp.success) {
                $('.register-script-msg').html('<div class="alert alert-success">Script enregistré</div>');
                setTimeout(function() {
                    $('#registerScriptModal').modal('hide');
                    $('.register-script-msg').empty();
                    $('#register-script-form')[0].reset();
                    loadScripts();
                }, 1500);
            } else {
                $('.register-script-msg').html('<div class="alert alert-danger">' + resp.message + '</div>');
            }
        })
        .fail(function() {
            $('.register-script-msg').html('<div class="alert alert-danger">Erreur</div>');
        })
        .always(function() {
            $btn.prop('disabled', false).html('<i class="fa fa-plus"></i> Enregistrer');
        });
    }

    function deleteScript(scriptId) {
        if (!confirm('Supprimer ce script et toutes ses planifications ?')) {
            return;
        }
        
        $.ajax({
            type: 'DELETE',
            url: '/scripts/' + scriptId
        })
        .done(function(resp) {
            if (resp.success) {
                alert('Script supprimé');
                loadScripts();
                $('#script-details').html('<p class="text-center text-muted"><i class="fa fa-file-code-o fa-3x"></i><br><br>Sélectionnez un script</p>');
            } else {
                alert('Erreur: ' + resp.message);
            }
        });
    }

    return {
        init: init,
        loadScripts: loadScripts,
        loadScriptDetails: loadScriptDetails,
        loadExecutions: loadExecutions,
        registerScript: registerScript,
        scheduleScript: scheduleScript
    };
})();

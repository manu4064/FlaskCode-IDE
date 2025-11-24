/* Gestionnaire de Base de Données pour FlaskCode */
'use strict';

var DatabaseManager = (function() {
    var appName = null;
    var currentTable = null;

    function init(app) {
        appName = app;
        loadTables();
    }

    function loadTables() {
        $('#db-tables-list').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/' + appName + '/db/tables')
            .done(function(resp) {
                if (resp.success && resp.tables) {
                    if (resp.tables.length > 0) {
                        var html = '<div class="list-group" style="margin: 0;">';
                        
                        resp.tables.forEach(function(table) {
                            html += '<a href="javascript:void(0);" class="list-group-item table-item" data-table="' + table + '">';
                            html += '<i class="fa fa-table"></i> ' + table;
                            html += '</a>';
                        });
                        
                        html += '</div>';
                        $('#db-tables-list').html(html);
                        
                        // Event handlers
                        $('.table-item').on('click', function() {
                            var tableName = $(this).data('table');
                            $('.table-item').removeClass('active');
                            $(this).addClass('active');
                            loadTableData(tableName);
                        });
                    } else {
                        $('#db-tables-list').html('<p class="text-muted text-center">Aucune table trouvée</p>');
                    }
                } else {
                    $('#db-tables-list').html('<div class="alert alert-warning">' + (resp.message || 'Aucune base de données trouvée') + '</div>');
                }
            })
            .fail(function() {
                $('#db-tables-list').html('<div class="alert alert-danger">Erreur de chargement</div>');
            });
    }

    function loadTableData(tableName) {
        currentTable = tableName;
        $('#db-content').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/' + appName + '/db/data/' + tableName + '?limit=100')
            .done(function(resp) {
                if (resp.success && resp.results) {
                    var html = '<h4><i class="fa fa-table"></i> Table: ' + tableName + '</h4>';
                    html += '<p class="text-muted">' + resp.results.length + ' ligne(s)</p>';
                    
                    if (resp.results.length > 0) {
                        // Créer le tableau
                        html += '<div style="overflow-x: auto;">';
                        html += '<table class="table table-striped table-condensed table-bordered">';
                        
                        // En-têtes
                        html += '<thead><tr>';
                        var columns = Object.keys(resp.results[0]);
                        columns.forEach(function(col) {
                            html += '<th>' + col + '</th>';
                        });
                        html += '</tr></thead>';
                        
                        // Données
                        html += '<tbody>';
                        resp.results.forEach(function(row) {
                            html += '<tr>';
                            columns.forEach(function(col) {
                                var value = row[col];
                                if (value === null) {
                                    value = '<em class="text-muted">NULL</em>';
                                } else if (typeof value === 'string' && value.length > 100) {
                                    value = value.substring(0, 100) + '...';
                                }
                                html += '<td>' + value + '</td>';
                            });
                            html += '</tr>';
                        });
                        html += '</tbody>';
                        
                        html += '</table>';
                        html += '</div>';
                    } else {
                        html += '<div class="alert alert-info">Table vide</div>';
                    }
                    
                    $('#db-content').html(html);
                } else {
                    $('#db-content').html('<div class="alert alert-danger">' + (resp.message || 'Erreur') + '</div>');
                }
            })
            .fail(function() {
                $('#db-content').html('<div class="alert alert-danger">Erreur lors du chargement des données</div>');
            });
    }

    function showQueryModal() {
        $('#sqlQueryModal').modal('show');
        $('#sql-query-results').empty();
        $('.sql-query-msg').empty();
    }

    function executeQuery(query) {
        var $btn = $('#sql-query-form button[type="submit"]');
        $btn.prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Exécution...');
        
        $('#sql-query-results').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Exécution...</p>');
        
        $.post('/' + appName + '/db/query', {
            query: query
        })
        .done(function(resp) {
            if (resp.success) {
                $('.sql-query-msg').html('<div class="alert alert-success">' + (resp.message || 'Requête exécutée') + '</div>');
                
                if (resp.results && resp.results.length > 0) {
                    // Afficher les résultats
                    var html = '<h5>Résultats (' + resp.results.length + ' ligne(s))</h5>';
                    html += '<div style="overflow-x: auto;">';
                    html += '<table class="table table-striped table-condensed table-bordered">';
                    
                    // En-têtes
                    html += '<thead><tr>';
                    var columns = Object.keys(resp.results[0]);
                    columns.forEach(function(col) {
                        html += '<th>' + col + '</th>';
                    });
                    html += '</tr></thead>';
                    
                    // Données
                    html += '<tbody>';
                    resp.results.forEach(function(row) {
                        html += '<tr>';
                        columns.forEach(function(col) {
                            var value = row[col];
                            if (value === null) {
                                value = '<em class="text-muted">NULL</em>';
                            }
                            html += '<td>' + value + '</td>';
                        });
                        html += '</tr>';
                    });
                    html += '</tbody>';
                    
                    html += '</table>';
                    html += '</div>';
                    
                    $('#sql-query-results').html(html);
                } else if (resp.rowcount !== undefined) {
                    $('#sql-query-results').html('<div class="alert alert-info">' + resp.rowcount + ' ligne(s) affectée(s)</div>');
                } else {
                    $('#sql-query-results').empty();
                }
                
                // Recharger les tables si nécessaire
                if (query.trim().toUpperCase().startsWith('CREATE') || 
                    query.trim().toUpperCase().startsWith('DROP') ||
                    query.trim().toUpperCase().startsWith('ALTER')) {
                    setTimeout(function() {
                        loadTables();
                    }, 1000);
                }
            } else {
                $('.sql-query-msg').html('<div class="alert alert-danger">' + resp.message + '</div>');
                $('#sql-query-results').empty();
            }
        })
        .fail(function() {
            $('.sql-query-msg').html('<div class="alert alert-danger">Erreur lors de l\'exécution de la requête</div>');
            $('#sql-query-results').empty();
        })
        .always(function() {
            $btn.prop('disabled', false).html('<i class="fa fa-play"></i> Exécuter');
        });
    }

    function showStats() {
        $('#db-content').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/' + appName + '/db/stats')
            .done(function(resp) {
                if (resp.success) {
                    var html = '<h4><i class="fa fa-bar-chart"></i> Statistiques de la Base de Données</h4>';
                    
                    html += '<div class="row">';
                    html += '<div class="col-md-6">';
                    html += '<div class="panel panel-default">';
                    html += '<div class="panel-heading"><strong>Informations Générales</strong></div>';
                    html += '<div class="panel-body">';
                    html += '<p><strong>Taille du fichier:</strong> ' + resp.file_size_mb + ' MB</p>';
                    html += '<p><strong>Nombre de tables:</strong> ' + resp.table_count + '</p>';
                    html += '</div>';
                    html += '</div>';
                    html += '</div>';
                    
                    html += '<div class="col-md-6">';
                    html += '<div class="panel panel-default">';
                    html += '<div class="panel-heading"><strong>Tables</strong></div>';
                    html += '<div class="panel-body">';
                    
                    if (resp.tables && resp.tables.length > 0) {
                        html += '<table class="table table-condensed">';
                        html += '<thead><tr><th>Table</th><th>Lignes</th></tr></thead>';
                        html += '<tbody>';
                        
                        resp.tables.forEach(function(table) {
                            html += '<tr>';
                            html += '<td><i class="fa fa-table"></i> ' + table.name + '</td>';
                            html += '<td>' + table.rows + '</td>';
                            html += '</tr>';
                        });
                        
                        html += '</tbody></table>';
                    }
                    
                    html += '</div>';
                    html += '</div>';
                    html += '</div>';
                    html += '</div>';
                    
                    $('#db-content').html(html);
                } else {
                    $('#db-content').html('<div class="alert alert-danger">' + resp.message + '</div>');
                }
            })
            .fail(function() {
                $('#db-content').html('<div class="alert alert-danger">Erreur lors de la récupération des statistiques</div>');
            });
    }

    return {
        init: init,
        loadTables: loadTables,
        loadTableData: loadTableData,
        showQueryModal: showQueryModal,
        executeQuery: executeQuery,
        showStats: showStats
    };
})();

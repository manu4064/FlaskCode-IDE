/* Gestionnaire Git pour FlaskCode */
'use strict';

var GitManager = (function() {
    var appName = null;
    var isInitialized = false;

    function init(app) {
        appName = app;
        checkGitStatus();
    }

    function checkGitStatus() {
        $.get('/' + appName + '/git/status')
            .done(function(resp) {
                if (resp.success) {
                    isInitialized = true;
                    $('#git-not-initialized').hide();
                    $('#git-initialized').show();
                    $('#git-init-btn').hide();
                } else {
                    isInitialized = false;
                    $('#git-not-initialized').show();
                    $('#git-initialized').hide();
                    $('#git-init-btn').show();
                }
            })
            .fail(function() {
                isInitialized = false;
                $('#git-not-initialized').show();
                $('#git-initialized').hide();
                $('#git-init-btn').show();
            });
    }

    function initializeGit() {
        $.post('/' + appName + '/git/init')
            .done(function(resp) {
                if (resp.success) {
                    alert('✓ ' + resp.message);
                    checkGitStatus();
                } else {
                    alert('✗ ' + resp.message);
                }
            })
            .fail(function() {
                alert('✗ Erreur lors de l\'initialisation de Git');
            });
    }

    function showStatus() {
        $('#git-content').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/' + appName + '/git/status')
            .done(function(resp) {
                if (resp.success) {
                    var html = '<h4><i class="fa fa-info-circle"></i> Statut Git</h4>';
                    
                    if (resp.files && resp.files.length > 0) {
                        html += '<table class="table table-condensed">';
                        html += '<thead><tr><th>Statut</th><th>Fichier</th></tr></thead><tbody>';
                        
                        resp.files.forEach(function(file) {
                            var statusLabel = '';
                            var statusClass = '';
                            
                            if (file.status === 'M') {
                                statusLabel = 'Modifié';
                                statusClass = 'warning';
                            } else if (file.status === 'A') {
                                statusLabel = 'Ajouté';
                                statusClass = 'success';
                            } else if (file.status === 'D') {
                                statusLabel = 'Supprimé';
                                statusClass = 'danger';
                            } else if (file.status === '??') {
                                statusLabel = 'Non suivi';
                                statusClass = 'info';
                            } else {
                                statusLabel = file.status;
                                statusClass = 'default';
                            }
                            
                            html += '<tr>';
                            html += '<td><span class="label label-' + statusClass + '">' + statusLabel + '</span></td>';
                            html += '<td><code>' + file.file + '</code></td>';
                            html += '</tr>';
                        });
                        
                        html += '</tbody></table>';
                    } else {
                        html += '<div class="alert alert-success">';
                        html += '<i class="fa fa-check"></i> Aucune modification en attente';
                        html += '</div>';
                    }
                    
                    $('#git-content').html(html);
                } else {
                    $('#git-content').html('<div class="alert alert-danger">' + resp.message + '</div>');
                }
            })
            .fail(function() {
                $('#git-content').html('<div class="alert alert-danger">Erreur lors de la récupération du statut</div>');
            });
    }

    function showCommitModal() {
        $('#gitCommitModal').modal('show');
    }

    function createCommit(message, author) {
        var $btn = $('#git-commit-form button[type="submit"]');
        $btn.prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Création...');
        
        $.post('/' + appName + '/git/commit', {
            message: message,
            author: author
        })
        .done(function(resp) {
            if (resp.success) {
                $('.git-commit-msg').html('<div class="alert alert-success">' + resp.message + '</div>');
                setTimeout(function() {
                    $('#gitCommitModal').modal('hide');
                    $('#git-commit-message').val('');
                    $('.git-commit-msg').empty();
                    showStatus();
                }, 1500);
            } else {
                $('.git-commit-msg').html('<div class="alert alert-danger">' + resp.message + '</div>');
            }
        })
        .fail(function() {
            $('.git-commit-msg').html('<div class="alert alert-danger">Erreur lors de la création du commit</div>');
        })
        .always(function() {
            $btn.prop('disabled', false).html('<i class="fa fa-check"></i> Créer le Commit');
        });
    }

    function showLog() {
        $('#git-content').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/' + appName + '/git/log?limit=20')
            .done(function(resp) {
                if (resp.success && resp.commits) {
                    var html = '<h4><i class="fa fa-history"></i> Historique des Commits</h4>';
                    
                    if (resp.commits.length > 0) {
                        html += '<div class="list-group">';
                        
                        resp.commits.forEach(function(commit) {
                            html += '<div class="list-group-item">';
                            html += '<h5 class="list-group-item-heading">';
                            html += '<i class="fa fa-code-fork"></i> ' + commit.message;
                            html += '</h5>';
                            html += '<p class="list-group-item-text">';
                            html += '<small>';
                            html += '<strong>' + commit.author + '</strong> ';
                            html += '(' + commit.email + ')<br>';
                            html += '<i class="fa fa-clock-o"></i> ' + commit.date + '<br>';
                            html += '<code>' + commit.hash.substring(0, 8) + '</code>';
                            html += '</small>';
                            html += '</p>';
                            html += '</div>';
                        });
                        
                        html += '</div>';
                    } else {
                        html += '<div class="alert alert-info">Aucun commit pour le moment</div>';
                    }
                    
                    $('#git-content').html(html);
                } else {
                    $('#git-content').html('<div class="alert alert-danger">' + (resp.message || 'Erreur') + '</div>');
                }
            })
            .fail(function() {
                $('#git-content').html('<div class="alert alert-danger">Erreur lors de la récupération de l\'historique</div>');
            });
    }

    function showBranches() {
        $('#git-content').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/' + appName + '/git/branches')
            .done(function(resp) {
                if (resp.success && resp.branches) {
                    var html = '<h4><i class="fa fa-code-fork"></i> Branches</h4>';
                    html += '<button class="btn btn-sm btn-primary" id="create-branch-btn" style="margin-bottom: 15px;">';
                    html += '<i class="fa fa-plus"></i> Nouvelle Branche';
                    html += '</button>';
                    
                    if (resp.branches.length > 0) {
                        html += '<div class="list-group">';
                        
                        resp.branches.forEach(function(branch) {
                            var activeClass = branch.current ? ' list-group-item-success' : '';
                            html += '<div class="list-group-item' + activeClass + '">';
                            html += '<i class="fa fa-code-fork"></i> ' + branch.name;
                            
                            if (branch.current) {
                                html += ' <span class="label label-success">Actuelle</span>';
                            } else {
                                html += ' <button class="btn btn-xs btn-default pull-right checkout-branch" data-branch="' + branch.name + '">';
                                html += '<i class="fa fa-check"></i> Activer';
                                html += '</button>';
                            }
                            
                            html += '</div>';
                        });
                        
                        html += '</div>';
                    }
                    
                    $('#git-content').html(html);
                    
                    // Event handlers
                    $('#create-branch-btn').on('click', function() {
                        $('#gitBranchModal').modal('show');
                    });
                    
                    $('.checkout-branch').on('click', function() {
                        var branchName = $(this).data('branch');
                        checkoutBranch(branchName);
                    });
                } else {
                    $('#git-content').html('<div class="alert alert-danger">' + (resp.message || 'Erreur') + '</div>');
                }
            })
            .fail(function() {
                $('#git-content').html('<div class="alert alert-danger">Erreur lors de la récupération des branches</div>');
            });
    }

    function checkoutBranch(branchName) {
        if (!confirm('Changer vers la branche "' + branchName + '" ?')) {
            return;
        }
        
        $.post('/' + appName + '/git/checkout', {
            branch: branchName,
            create: 'false'
        })
        .done(function(resp) {
            if (resp.success) {
                alert('✓ ' + resp.message);
                showBranches();
            } else {
                alert('✗ ' + resp.message);
            }
        })
        .fail(function() {
            alert('✗ Erreur lors du changement de branche');
        });
    }

    function createBranch(branchName) {
        var $btn = $('#git-branch-form button[type="submit"]');
        $btn.prop('disabled', true).html('<i class="fa fa-spinner fa-spin"></i> Création...');
        
        $.post('/' + appName + '/git/checkout', {
            branch: branchName,
            create: 'true'
        })
        .done(function(resp) {
            if (resp.success) {
                $('.git-branch-msg').html('<div class="alert alert-success">' + resp.message + '</div>');
                setTimeout(function() {
                    $('#gitBranchModal').modal('hide');
                    $('#git-branch-name').val('');
                    $('.git-branch-msg').empty();
                    showBranches();
                }, 1500);
            } else {
                $('.git-branch-msg').html('<div class="alert alert-danger">' + resp.message + '</div>');
            }
        })
        .fail(function() {
            $('.git-branch-msg').html('<div class="alert alert-danger">Erreur lors de la création de la branche</div>');
        })
        .always(function() {
            $btn.prop('disabled', false).html('<i class="fa fa-plus"></i> Créer la Branche');
        });
    }

    function showDiff() {
        $('#git-content').html('<p class="text-center"><i class="fa fa-spinner fa-spin"></i> Chargement...</p>');
        
        $.get('/' + appName + '/git/diff')
            .done(function(resp) {
                if (resp.success) {
                    var html = '<h4><i class="fa fa-exchange"></i> Différences</h4>';
                    
                    if (resp.diff && resp.diff.trim()) {
                        html += '<pre style="background: white; border: 1px solid var(--color-gray); padding: 15px; max-height: 500px; overflow: auto;">';
                        html += resp.diff;
                        html += '</pre>';
                    } else {
                        html += '<div class="alert alert-info">Aucune différence</div>';
                    }
                    
                    $('#git-content').html(html);
                } else {
                    $('#git-content').html('<div class="alert alert-danger">' + resp.message + '</div>');
                }
            })
            .fail(function() {
                $('#git-content').html('<div class="alert alert-danger">Erreur lors de la récupération des différences</div>');
            });
    }

    return {
        init: init,
        initializeGit: initializeGit,
        showStatus: showStatus,
        showCommitModal: showCommitModal,
        createCommit: createCommit,
        showLog: showLog,
        showBranches: showBranches,
        createBranch: createBranch,
        showDiff: showDiff
    };
})();

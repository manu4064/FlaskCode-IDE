/* FlaskCode - Autocomplétion Python */
'use strict';

var pythonAutocomplete = window.pythonAutocomplete || {};

pythonAutocomplete.init = function(editor) {
    if (!editor || !monaco) return;
    
    // Enregistrer le provider d'autocomplétion pour Python
    monaco.languages.registerCompletionItemProvider('python', {
        provideCompletionItems: function(model, position) {
            var code = model.getValue();
            var cursorPosition = model.getOffsetAt(position);
            
            return pythonAutocomplete.getSuggestions(code, cursorPosition)
                .then(function(suggestions) {
                    return {
                        suggestions: suggestions.map(function(item) {
                            return {
                                label: item.label,
                                kind: pythonAutocomplete.getMonacoKind(item.kind),
                                detail: item.detail,
                                documentation: item.documentation,
                                insertText: item.insertText,
                                range: {
                                    startLineNumber: position.lineNumber,
                                    endLineNumber: position.lineNumber,
                                    startColumn: position.column,
                                    endColumn: position.column
                                }
                            };
                        })
                    };
                });
        }
    });
    
    console.log('✅ Autocomplétion Python activée');
};

pythonAutocomplete.getSuggestions = function(code, cursorPosition) {
    return new Promise(function(resolve, reject) {
        $.ajax({
            type: 'POST',
            url: '/python/suggestions',
            data: {
                code: code,
                cursor_position: cursorPosition
            },
            dataType: 'json'
        })
        .done(function(resp) {
            if (resp.success && resp.suggestions) {
                resolve(resp.suggestions);
            } else {
                resolve([]);
            }
        })
        .fail(function() {
            resolve([]);
        });
    });
};

pythonAutocomplete.getMonacoKind = function(kind) {
    var kinds = {
        'module': monaco.languages.CompletionItemKind.Module,
        'function': monaco.languages.CompletionItemKind.Function,
        'class': monaco.languages.CompletionItemKind.Class,
        'variable': monaco.languages.CompletionItemKind.Variable,
        'keyword': monaco.languages.CompletionItemKind.Keyword,
        'method': monaco.languages.CompletionItemKind.Method,
        'property': monaco.languages.CompletionItemKind.Property
    };
    
    return kinds[kind] || monaco.languages.CompletionItemKind.Text;
};

// Analyser les imports
pythonAutocomplete.analyzeImports = function(code) {
    return $.ajax({
        type: 'POST',
        url: '/python/analyze',
        data: {
            code: code,
            action: 'imports'
        },
        dataType: 'json'
    });
};

// Extraire les définitions (fonctions et classes)
pythonAutocomplete.extractDefinitions = function(code) {
    return $.ajax({
        type: 'POST',
        url: '/python/analyze',
        data: {
            code: code,
            action: 'definitions'
        },
        dataType: 'json'
    });
};

// Afficher les définitions dans un panneau
pythonAutocomplete.showDefinitions = function(code) {
    pythonAutocomplete.extractDefinitions(code)
        .done(function(resp) {
            if (resp.success && resp.definitions) {
                var html = '<div class="panel panel-default" style="margin-top: 10px;">';
                html += '<div class="panel-heading"><i class="fa fa-list"></i> <strong>Définitions</strong></div>';
                html += '<div class="panel-body" style="max-height: 300px; overflow-y: auto;">';
                
                if (resp.definitions.length === 0) {
                    html += '<p class="text-muted">Aucune définition trouvée</p>';
                } else {
                    html += '<ul class="list-unstyled">';
                    resp.definitions.forEach(function(def) {
                        var icon = def.type === 'function' ? 'fa-code' : 'fa-cube';
                        html += '<li style="padding: 5px; border-bottom: 1px solid #eee;">';
                        html += '<i class="fa ' + icon + '"></i> ';
                        html += '<strong>' + def.name + '</strong> ';
                        
                        if (def.type === 'function') {
                            html += '<code>(' + def.args.join(', ') + ')</code>';
                        } else if (def.type === 'class') {
                            html += '<small>(' + def.methods.length + ' méthodes)</small>';
                        }
                        
                        html += ' <span class="text-muted">ligne ' + def.lineno + '</span>';
                        html += '</li>';
                    });
                    html += '</ul>';
                }
                
                html += '</div></div>';
                
                // Afficher dans un conteneur (à définir dans l'interface)
                if ($('#python-definitions').length) {
                    $('#python-definitions').html(html);
                }
            }
        });
};

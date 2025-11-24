/* FlaskCode - Viewers pour différents formats de fichiers */
'use strict';

var flaskcodeViewers = window.flaskcodeViewers || {};

// Détection du type de fichier
flaskcodeViewers.getFileType = function(filename) {
    var ext = filename.split('.').pop().toLowerCase();
    
    // Images
    if (['png', 'jpg', 'jpeg', 'gif', 'svg', 'bmp', 'webp', 'ico'].indexOf(ext) !== -1) {
        return 'image';
    }
    
    // Tableurs
    if (['csv', 'tsv'].indexOf(ext) !== -1) {
        return 'spreadsheet';
    }
    
    // Markdown
    if (['md', 'markdown'].indexOf(ext) !== -1) {
        return 'markdown';
    }
    
    // Documents (nécessite conversion serveur)
    if (['docx', 'doc'].indexOf(ext) !== -1) {
        return 'document';
    }
    
    // Code par défaut
    return 'code';
};

// Viewer d'images
flaskcodeViewers.imageViewer = {
    show: function(url, filename) {
        var html = '<div class="image-viewer">';
        html += '<h4><i class="fa fa-picture-o"></i> ' + filename + '</h4>';
        html += '<div style="margin: 20px 0;">';
        html += '<img src="' + url + '" alt="' + filename + '" />';
        html += '</div>';
        html += '<div class="btn-group">';
        html += '<button class="btn btn-default" onclick="flaskcodeViewers.imageViewer.download(\'' + url + '\', \'' + filename + '\')">';
        html += '<i class="fa fa-download"></i> Télécharger</button>';
        html += '</div>';
        html += '</div>';
        
        return html;
    },
    
    download: function(url, filename) {
        var a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
    }
};

// Viewer CSV
flaskcodeViewers.csvViewer = {
    show: function(content, filename) {
        var lines = content.split('\n').filter(function(line) { return line.trim(); });
        if (lines.length === 0) {
            return '<div class="alert alert-info">Fichier CSV vide</div>';
        }
        
        // Détecter le séparateur
        var separator = this.detectSeparator(lines[0]);
        
        // Parser le CSV
        var rows = lines.map(function(line) {
            return line.split(separator).map(function(cell) {
                return cell.trim().replace(/^"|"$/g, '');
            });
        });
        
        var html = '<div class="debug-panel">';
        html += '<div class="debug-panel-header">';
        html += '<div class="debug-panel-title"><i class="fa fa-table"></i> ' + filename + '</div>';
        html += '<div>';
        html += '<button class="btn btn-xs btn-default" onclick="flaskcodeViewers.csvViewer.exportToExcel()">';
        html += '<i class="fa fa-file-excel-o"></i> Export Excel</button>';
        html += '</div>';
        html += '</div>';
        html += '<div class="spreadsheet-container">';
        html += '<table class="spreadsheet-table">';
        
        // En-têtes
        html += '<thead><tr>';
        rows[0].forEach(function(header) {
            html += '<th>' + header + '</th>';
        });
        html += '</tr></thead>';
        
        // Données
        html += '<tbody>';
        for (var i = 1; i < rows.length; i++) {
            html += '<tr>';
            rows[i].forEach(function(cell) {
                html += '<td>' + cell + '</td>';
            });
            html += '</tr>';
        }
        html += '</tbody>';
        
        html += '</table>';
        html += '</div>';
        html += '<div style="margin-top: 10px; color: #6b7280; font-size: 12px;">';
        html += '<i class="fa fa-info-circle"></i> ' + (rows.length - 1) + ' lignes, ' + rows[0].length + ' colonnes';
        html += '</div>';
        html += '</div>';
        
        return html;
    },
    
    detectSeparator: function(line) {
        var separators = [',', ';', '\t', '|'];
        var counts = separators.map(function(sep) {
            return line.split(sep).length;
        });
        var maxIndex = counts.indexOf(Math.max.apply(null, counts));
        return separators[maxIndex];
    },
    
    exportToExcel: function() {
        alert('Export Excel - Fonctionnalité à implémenter');
    }
};

// Éditeur Markdown
flaskcodeViewers.markdownEditor = {
    editor: null,
    
    show: function(content, filename) {
        var html = '<div class="debug-panel">';
        html += '<div class="debug-panel-header">';
        html += '<div class="debug-panel-title"><i class="fa fa-file-text-o"></i> ' + filename + '</div>';
        html += '<div>';
        html += '<button class="btn btn-xs btn-primary" onclick="flaskcodeViewers.markdownEditor.save()">';
        html += '<i class="fa fa-save"></i> Sauvegarder</button>';
        html += '</div>';
        html += '</div>';
        html += '<div class="markdown-editor">';
        html += '<div class="markdown-editor-pane">';
        html += '<h5>Édition</h5>';
        html += '<textarea id="markdown-source" class="form-control" rows="20" style="font-family: monospace;">' + content + '</textarea>';
        html += '</div>';
        html += '<div class="markdown-editor-pane">';
        html += '<h5>Prévisualisation</h5>';
        html += '<div id="markdown-preview" class="markdown-preview"></div>';
        html += '</div>';
        html += '</div>';
        html += '</div>';
        
        setTimeout(function() {
            flaskcodeViewers.markdownEditor.initPreview();
        }, 100);
        
        return html;
    },
    
    initPreview: function() {
        var $source = $('#markdown-source');
        var $preview = $('#markdown-preview');
        
        // Mise à jour initiale
        this.updatePreview();
        
        // Mise à jour en temps réel
        $source.on('input', function() {
            flaskcodeViewers.markdownEditor.updatePreview();
        });
    },
    
    updatePreview: function() {
        var source = $('#markdown-source').val();
        var html = this.parseMarkdown(source);
        $('#markdown-preview').html(html);
    },
    
    parseMarkdown: function(text) {
        // Conversion Markdown basique (à améliorer avec une vraie lib)
        var html = text;
        
        // Titres
        html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
        html = html.replace(/^## (.*$)/gim, '<h2>$1</h2>');
        html = html.replace(/^# (.*$)/gim, '<h1>$1</h1>');
        
        // Gras et italique
        html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
        html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');
        
        // Code inline
        html = html.replace(/`(.+?)`/g, '<code>$1</code>');
        
        // Liens
        html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>');
        
        // Listes
        html = html.replace(/^\* (.+)$/gim, '<li>$1</li>');
        html = html.replace(/(<li>.*<\/li>)/s, '<ul>$1</ul>');
        
        // Paragraphes
        html = html.replace(/\n\n/g, '</p><p>');
        html = '<p>' + html + '</p>';
        
        return html;
    },
    
    save: function() {
        var content = $('#markdown-source').val();
        // Utiliser la fonction de sauvegarde de flaskcode
        if (flaskcode && flaskcode.editorWidget && flaskcode.editorWidget.editor) {
            flaskcode.editorWidget.editor.setValue(content);
            flaskcode.onEditorSave(flaskcode.editorWidget.editor);
        }
    }
};

// Intégration avec flaskcode
flaskcodeViewers.openFile = function(url, filename, content) {
    var fileType = this.getFileType(filename);
    var $editorBody = $('.editor-body');
    
    switch(fileType) {
        case 'image':
            $editorBody.html(this.imageViewer.show(url, filename));
            break;
        case 'spreadsheet':
            $editorBody.html(this.csvViewer.show(content, filename));
            break;
        case 'markdown':
            $editorBody.html(this.markdownEditor.show(content, filename));
            break;
        default:
            // Utiliser Monaco Editor par défaut
            return false;
    }
    
    return true;
};

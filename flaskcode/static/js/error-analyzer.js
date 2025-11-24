/**
 * Analyseur d'erreurs Python pour l'éditeur
 */

class ErrorAnalyzer {
    constructor(editor, appName) {
        this.editor = editor;
        this.appName = appName;
        this.errors = [];
        this.warnings = [];
        this.markers = [];
        this.decorations = [];
        this.analyzeTimeout = null;
        this.analyzeDelay = 1000; // 1 seconde de délai
        
        this.init();
    }
    
    init() {
        // Écouter les changements dans l'éditeur
        if (this.editor && this.editor.onDidChangeModelContent) {
            this.editor.onDidChangeModelContent(() => {
                this.scheduleAnalysis();
            });
        }
        
        // Ajouter le gestionnaire pour le bouton actualiser
        const refreshBtn = document.getElementById('refresh-errors');
        if (refreshBtn) {
            refreshBtn.addEventListener('click', () => {
                this.analyze();
            });
        }
        
        // Analyser immédiatement
        this.analyze();
    }
    
    scheduleAnalysis() {
        // Annuler l'analyse précédente
        if (this.analyzeTimeout) {
            clearTimeout(this.analyzeTimeout);
        }
        
        // Planifier une nouvelle analyse
        this.analyzeTimeout = setTimeout(() => {
            this.analyze();
        }, this.analyzeDelay);
    }
    
    async analyze() {
        if (!this.editor) {
            console.log('Pas d\'éditeur disponible');
            return;
        }
        
        const code = this.editor.getValue();
        const model = this.editor.getModel();
        
        if (!code || !model) {
            console.log('Pas de code ou de modèle');
            return;
        }
        
        console.log('Analyse du code...', code.length, 'caractères');
        
        try {
            const url = `/flaskcode/${this.appName}/python/errors/analyze`;
            console.log('URL API:', url);
            
            const response = await fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: new URLSearchParams({
                    code: code,
                    filename: model.uri.path || '<editor>'
                })
            });
            
            console.log('Réponse reçue:', response.status);
            const result = await response.json();
            console.log('Résultat:', result);
            
            if (result.success) {
                this.errors = result.errors || [];
                this.warnings = result.warnings || [];
                console.log('Erreurs:', this.errors.length, 'Avertissements:', this.warnings.length);
                this.updateEditor();
                this.updateErrorPanel();
            } else {
                console.error('Échec de l\'analyse:', result.message);
            }
        } catch (error) {
            console.error('Erreur lors de l\'analyse:', error);
            // Afficher l'erreur dans le panneau
            const errorList = document.getElementById('errors-list');
            if (errorList) {
                errorList.innerHTML = `
                    <div class="alert alert-danger">
                        <i class="fa fa-exclamation-circle"></i> Erreur lors de l'analyse: ${error.message}
                    </div>
                `;
            }
        }
    }
    
    updateEditor() {
        if (!this.editor) return;
        
        const model = this.editor.getModel();
        if (!model) return;
        
        // Effacer les anciens markers
        if (window.monaco) {
            window.monaco.editor.setModelMarkers(model, 'errorAnalyzer', []);
        }
        
        // Créer les nouveaux markers
        const markers = [];
        
        // Ajouter les erreurs
        this.errors.forEach(error => {
            markers.push({
                severity: window.monaco.MarkerSeverity.Error,
                message: error.message,
                startLineNumber: error.line,
                startColumn: error.column || 1,
                endLineNumber: error.line,
                endColumn: error.column + 100 || 100
            });
        });
        
        // Ajouter les avertissements
        this.warnings.forEach(warning => {
            const severity = warning.severity === 'warning' 
                ? window.monaco.MarkerSeverity.Warning 
                : window.monaco.MarkerSeverity.Info;
            
            markers.push({
                severity: severity,
                message: warning.message,
                startLineNumber: warning.line,
                startColumn: warning.column || 1,
                endLineNumber: warning.line,
                endColumn: warning.column + 100 || 100
            });
        });
        
        // Appliquer les markers
        if (window.monaco) {
            window.monaco.editor.setModelMarkers(model, 'errorAnalyzer', markers);
        }
        
        this.markers = markers;
    }
    
    updateErrorPanel() {
        // Mettre à jour le panneau d'erreurs
        const errorPanel = document.getElementById('errors-panel');
        if (!errorPanel) {
            console.warn('Panneau d\'erreurs non trouvé');
            return;
        }
        
        // Afficher le panneau
        errorPanel.style.display = 'block';
        
        const errorList = document.getElementById('errors-list');
        if (!errorList) {
            console.warn('Liste d\'erreurs non trouvée');
            return;
        }
        
        // Effacer la liste
        errorList.innerHTML = '';
        
        // Ajouter les erreurs
        if (this.errors.length === 0 && this.warnings.length === 0) {
            errorList.innerHTML = `
                <div class="alert alert-success">
                    <i class="fa fa-check-circle"></i> Aucune erreur détectée
                </div>
            `;
            return;
        }
        
        // Ajouter un résumé
        const summary = document.createElement('div');
        summary.className = 'alert alert-info';
        summary.innerHTML = `
            <strong><i class="fa fa-info-circle"></i> Résumé:</strong> 
            ${this.errors.length} erreur(s), ${this.warnings.length} avertissement(s)
        `;
        errorList.appendChild(summary);
        
        // Grouper par type
        const errorsByType = this.groupByType(this.errors, this.warnings);
        
        // Afficher les erreurs
        Object.keys(errorsByType).forEach(type => {
            const group = document.createElement('div');
            group.style.marginBottom = '15px';
            
            const groupTitle = document.createElement('h5');
            groupTitle.innerHTML = `<i class="fa fa-folder-open"></i> ${type} (${errorsByType[type].length})`;
            groupTitle.style.color = '#10b981';
            groupTitle.style.borderBottom = '2px solid #10b981';
            groupTitle.style.paddingBottom = '5px';
            group.appendChild(groupTitle);
            
            errorsByType[type].forEach(item => {
                const errorItem = document.createElement('div');
                errorItem.className = 'error-item';
                errorItem.style.cursor = 'pointer';
                errorItem.innerHTML = `
                    <div class="error-type">${item.type || 'Error'}</div>
                    <div class="error-message">${this.escapeHtml(item.message)}</div>
                    <div class="error-time">Ligne ${item.line}, Colonne ${item.column || 1}</div>
                    ${item.text ? `<div class="error-details">${this.escapeHtml(item.text)}</div>` : ''}
                `;
                
                // Cliquer pour aller à la ligne
                errorItem.addEventListener('click', () => {
                    this.goToLine(item.line, item.column || 1);
                });
                
                group.appendChild(errorItem);
            });
            
            errorList.appendChild(group);
        });
    }
    
    groupByType(errors, warnings) {
        const groups = {};
        
        [...errors, ...warnings].forEach(item => {
            const type = item.type || 'Unknown';
            if (!groups[type]) {
                groups[type] = [];
            }
            groups[type].push(item);
        });
        
        return groups;
    }
    
    getIcon(severity) {
        switch (severity) {
            case 'error':
                return 'fa-times-circle';
            case 'warning':
                return 'fa-exclamation-triangle';
            case 'info':
                return 'fa-info-circle';
            default:
                return 'fa-question-circle';
        }
    }
    
    goToLine(line, column) {
        if (!this.editor) return;
        
        this.editor.revealLineInCenter(line);
        this.editor.setPosition({ lineNumber: line, column: column });
        this.editor.focus();
    }
    
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    clear() {
        this.errors = [];
        this.warnings = [];
        this.markers = [];
        this.updateEditor();
        this.updateErrorPanel();
    }
    
    destroy() {
        if (this.analyzeTimeout) {
            clearTimeout(this.analyzeTimeout);
        }
        this.clear();
    }
}

// Export pour utilisation globale
window.ErrorAnalyzer = ErrorAnalyzer;

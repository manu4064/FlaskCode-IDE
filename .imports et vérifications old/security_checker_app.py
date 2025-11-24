#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Security Checker Web App - Application Web de Vérification de Sécurité
Interface web pour analyser les fichiers et voir les résultats
"""

from flask import Flask, render_template_string, request, jsonify, send_file
import os
import json
from security_checker import SecurityChecker
from datetime import datetime
import io

app = Flask(__name__)
checker = SecurityChecker()

# Template HTML
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Security Checker - Vérification de Sécurité</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        .header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        .content {
            padding: 30px;
        }
        .upload-section {
            background: #f9fafb;
            border: 2px dashed #cbd5e1;
            border-radius: 8px;
            padding: 40px;
            text-align: center;
            margin-bottom: 30px;
            transition: all 0.3s;
        }
        .upload-section:hover {
            border-color: #667eea;
            background: #f0f4ff;
        }
        .upload-section.dragover {
            border-color: #667eea;
            background: #e0e7ff;
        }
        .file-input-wrapper {
            position: relative;
            display: inline-block;
        }
        .file-input {
            display: none;
        }
        .file-input-button {
            background: #667eea;
            color: white;
            padding: 15px 30px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 1.1em;
            transition: all 0.3s;
            display: inline-block;
        }
        .file-input-button:hover {
            background: #5568d3;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }
        .path-input-section {
            margin-bottom: 30px;
        }
        .path-input {
            width: 100%;
            padding: 15px;
            border: 2px solid #e5e7eb;
            border-radius: 8px;
            font-size: 1em;
            margin-bottom: 15px;
        }
        .path-input:focus {
            outline: none;
            border-color: #667eea;
        }
        .analyze-button {
            background: #10b981;
            color: white;
            padding: 15px 40px;
            border: none;
            border-radius: 8px;
            font-size: 1.1em;
            cursor: pointer;
            transition: all 0.3s;
        }
        .analyze-button:hover {
            background: #059669;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.4);
        }
        .analyze-button:disabled {
            background: #9ca3af;
            cursor: not-allowed;
            transform: none;
        }
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .stat-box {
            padding: 20px;
            border-radius: 8px;
            text-align: center;
            color: white;
        }
        .stat-critical { background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%); }
        .stat-high { background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%); }
        .stat-medium { background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%); }
        .stat-low { background: linear-gradient(135deg, #10b981 0%, #059669 100%); }
        .stat-total { background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%); }
        .stat-box h3 {
            font-size: 2.5em;
            margin-bottom: 5px;
        }
        .stat-box p {
            font-size: 1em;
            opacity: 0.9;
        }
        .results-section {
            margin-top: 30px;
        }
        .file-result {
            background: #f9fafb;
            border-left: 4px solid #667eea;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
        }
        .file-result h3 {
            color: #1f2937;
            margin-bottom: 15px;
            font-size: 1.3em;
        }
        .issue {
            background: white;
            border-left: 4px solid #cbd5e1;
            border-radius: 6px;
            padding: 15px;
            margin-bottom: 10px;
        }
        .issue-critical { border-left-color: #ef4444; }
        .issue-high { border-left-color: #f59e0b; }
        .issue-medium { border-left-color: #3b82f6; }
        .issue-low { border-left-color: #10b981; }
        .issue-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }
        .issue-title {
            font-weight: bold;
            color: #1f2937;
        }
        .badge {
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 0.85em;
            font-weight: bold;
            text-transform: uppercase;
        }
        .badge-critical { background: #fee2e2; color: #991b1b; }
        .badge-high { background: #fef3c7; color: #92400e; }
        .badge-medium { background: #dbeafe; color: #1e40af; }
        .badge-low { background: #d1fae5; color: #065f46; }
        .code-block {
            background: #1f2937;
            color: #f3f4f6;
            padding: 12px;
            border-radius: 6px;
            font-family: 'Courier New', monospace;
            margin: 10px 0;
            overflow-x: auto;
        }
        .recommendation {
            background: #f0fdf4;
            border-left: 3px solid #10b981;
            padding: 12px;
            border-radius: 6px;
            margin-top: 10px;
        }
        .loading {
            text-align: center;
            padding: 40px;
        }
        .spinner {
            border: 4px solid #f3f4f6;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        .export-buttons {
            margin: 20px 0;
            text-align: center;
        }
        .export-button {
            background: #6366f1;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 6px;
            margin: 0 10px;
            cursor: pointer;
            transition: all 0.3s;
        }
        .export-button:hover {
            background: #4f46e5;
            transform: translateY(-2px);
        }
        .no-issues {
            text-align: center;
            padding: 40px;
            color: #10b981;
            font-size: 1.2em;
        }
        .no-issues i {
            font-size: 3em;
            display: block;
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ Security Checker</h1>
            <p>Vérification Complète des Règles de Sécurité</p>
            <p style="font-size: 0.9em; margin-top: 10px;">
                {{ rules_count }} règles de sécurité | {{ patterns_count }} patterns d'analyse
            </p>
        </div>
        
        <div class="content">
            <!-- Upload de fichier -->
            <div class="upload-section" id="dropZone">
                <h2 style="margin-bottom: 20px;">📁 Analyser un Fichier</h2>
                <div class="file-input-wrapper">
                    <label for="fileInput" class="file-input-button">
                        📤 Choisir un fichier Python
                    </label>
                    <input type="file" id="fileInput" class="file-input" accept=".py">
                </div>
                <p style="margin-top: 15px; color: #6b7280;">
                    ou glissez-déposez un fichier .py ici
                </p>
            </div>
            
            <!-- Analyse de répertoire -->
            <div class="path-input-section">
                <h2 style="margin-bottom: 15px;">📂 Analyser un Répertoire</h2>
                <input type="text" id="pathInput" class="path-input" 
                       placeholder="Chemin du répertoire (ex: ./src ou C:\projet\src)">
                <label style="display: block; margin-bottom: 15px;">
                    <input type="checkbox" id="recursiveCheck" checked>
                    Analyser récursivement les sous-répertoires
                </label>
                <button class="analyze-button" id="analyzeButton">
                    🔍 Analyser le Répertoire
                </button>
            </div>
            
            <!-- Résultats -->
            <div id="results" style="display: none;">
                <div class="export-buttons">
                    <button class="export-button" onclick="exportReport('json')">
                        📄 Exporter JSON
                    </button>
                    <button class="export-button" onclick="exportReport('html')">
                        🌐 Exporter HTML
                    </button>
                </div>
                
                <div class="stats" id="stats"></div>
                <div class="results-section" id="resultsContent"></div>
            </div>
            
            <div id="loading" class="loading" style="display: none;">
                <div class="spinner"></div>
                <p>Analyse en cours...</p>
            </div>
        </div>
    </div>
    
    <script>
        let currentResults = null;
        
        // Upload de fichier
        document.getElementById('fileInput').addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                analyzeFile(file);
            }
        });
        
        // Drag & Drop
        const dropZone = document.getElementById('dropZone');
        
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.classList.add('dragover');
        });
        
        dropZone.addEventListener('dragleave', () => {
            dropZone.classList.remove('dragover');
        });
        
        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropZone.classList.remove('dragover');
            
            const file = e.dataTransfer.files[0];
            if (file && file.name.endsWith('.py')) {
                analyzeFile(file);
            } else {
                alert('Veuillez déposer un fichier Python (.py)');
            }
        });
        
        // Analyse de répertoire
        document.getElementById('analyzeButton').addEventListener('click', function() {
            const path = document.getElementById('pathInput').value;
            const recursive = document.getElementById('recursiveCheck').checked;
            
            if (!path) {
                alert('Veuillez entrer un chemin de répertoire');
                return;
            }
            
            analyzeDirectory(path, recursive);
        });
        
        function analyzeFile(file) {
            const formData = new FormData();
            formData.append('file', file);
            
            showLoading();
            
            fetch('/analyze-file', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                hideLoading();
                if (data.success) {
                    currentResults = [data.result];
                    displayResults(currentResults);
                } else {
                    alert('Erreur: ' + data.message);
                }
            })
            .catch(error => {
                hideLoading();
                alert('Erreur: ' + error);
            });
        }
        
        function analyzeDirectory(path, recursive) {
            showLoading();
            
            fetch('/analyze-directory', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({path: path, recursive: recursive})
            })
            .then(response => response.json())
            .then(data => {
                hideLoading();
                if (data.success) {
                    currentResults = data.results;
                    displayResults(currentResults);
                } else {
                    alert('Erreur: ' + data.message);
                }
            })
            .catch(error => {
                hideLoading();
                alert('Erreur: ' + error);
            });
        }
        
        function displayResults(results) {
            document.getElementById('results').style.display = 'block';
            
            // Calculer les statistiques
            const stats = {
                critical: 0,
                high: 0,
                medium: 0,
                low: 0,
                total: 0
            };
            
            results.forEach(r => {
                stats.critical += r.stats.critical || 0;
                stats.high += r.stats.high || 0;
                stats.medium += r.stats.medium || 0;
                stats.low += r.stats.low || 0;
                stats.total += r.stats.total || 0;
            });
            
            // Afficher les statistiques
            document.getElementById('stats').innerHTML = `
                <div class="stat-box stat-critical">
                    <h3>${stats.critical}</h3>
                    <p>Critique</p>
                </div>
                <div class="stat-box stat-high">
                    <h3>${stats.high}</h3>
                    <p>Élevé</p>
                </div>
                <div class="stat-box stat-medium">
                    <h3>${stats.medium}</h3>
                    <p>Moyen</p>
                </div>
                <div class="stat-box stat-low">
                    <h3>${stats.low}</h3>
                    <p>Bas</p>
                </div>
                <div class="stat-box stat-total">
                    <h3>${stats.total}</h3>
                    <p>Total</p>
                </div>
            `;
            
            // Afficher les résultats
            let html = '';
            
            if (stats.total === 0) {
                html = `
                    <div class="no-issues">
                        <i>✅</i>
                        <p>Aucune vulnérabilité détectée!</p>
                        <p style="font-size: 0.9em; color: #6b7280; margin-top: 10px;">
                            Votre code respecte toutes les règles de sécurité.
                        </p>
                    </div>
                `;
            } else {
                results.forEach(result => {
                    if (result.stats.total > 0) {
                        html += `
                            <div class="file-result">
                                <h3>📁 ${result.file}</h3>
                                <p style="color: #6b7280; margin-bottom: 15px;">
                                    ${result.stats.total} issue(s) trouvée(s)
                                </p>
                        `;
                        
                        result.security_issues.forEach(issue => {
                            html += `
                                <div class="issue issue-${issue.severity}">
                                    <div class="issue-header">
                                        <span class="issue-title">
                                            Ligne ${issue.line}: ${issue.rule_name}
                                        </span>
                                        <span class="badge badge-${issue.severity}">
                                            ${issue.severity}
                                        </span>
                                    </div>
                                    <div class="code-block">${escapeHtml(issue.code)}</div>
                                    <p style="margin: 10px 0;"><strong>Description:</strong> ${issue.description}</p>
                                    <div class="recommendation">
                                        <strong>💡 Recommandation:</strong> ${issue.recommendation}
                                    </div>
                                    <p style="margin-top: 10px; font-size: 0.9em; color: #6b7280;">
                                        <strong>Source:</strong> ${issue.source} | 
                                        <strong>ID:</strong> ${issue.rule_id}
                                    </p>
                                </div>
                            `;
                        });
                        
                        html += '</div>';
                    }
                });
            }
            
            document.getElementById('resultsContent').innerHTML = html;
        }
        
        function showLoading() {
            document.getElementById('loading').style.display = 'block';
            document.getElementById('results').style.display = 'none';
        }
        
        function hideLoading() {
            document.getElementById('loading').style.display = 'none';
        }
        
        function escapeHtml(text) {
            const map = {
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                '"': '&quot;',
                "'": '&#039;'
            };
            return text.replace(/[&<>"']/g, m => map[m]);
        }
        
        function exportReport(format) {
            if (!currentResults) return;
            
            fetch('/export-report', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({results: currentResults, format: format})
            })
            .then(response => response.blob())
            .then(blob => {
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = `security-report-${Date.now()}.${format}`;
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);
            });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Page d'accueil"""
    return render_template_string(HTML_TEMPLATE, 
                                 rules_count=len(checker.rules),
                                 patterns_count=len(checker.analysis_patterns))

@app.route('/analyze-file', methods=['POST'])
def analyze_file():
    """Analyse un fichier uploadé"""
    try:
        file = request.files['file']
        if file and file.filename.endswith('.py'):
            # Sauvegarder temporairement
            temp_path = f'/tmp/{file.filename}'
            file.save(temp_path)
            
            # Analyser
            result = checker.analyze_file(temp_path)
            
            # Nettoyer
            os.remove(temp_path)
            
            return jsonify({'success': True, 'result': result})
        else:
            return jsonify({'success': False, 'message': 'Fichier invalide'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/analyze-directory', methods=['POST'])
def analyze_directory():
    """Analyse un répertoire"""
    try:
        data = request.get_json()
        path = data.get('path')
        recursive = data.get('recursive', True)
        
        if not os.path.exists(path):
            return jsonify({'success': False, 'message': 'Chemin inexistant'})
        
        results = checker.analyze_directory(path, recursive)
        
        return jsonify({'success': True, 'results': results})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/export-report', methods=['POST'])
def export_report():
    """Exporte le rapport"""
    try:
        data = request.get_json()
        results = data.get('results', [])
        format = data.get('format', 'json')
        
        report = checker.generate_report(results, format)
        
        if format == 'json':
            return send_file(
                io.BytesIO(report.encode()),
                mimetype='application/json',
                as_attachment=True,
                download_name=f'security-report-{datetime.now().strftime("%Y%m%d-%H%M%S")}.json'
            )
        elif format == 'html':
            return send_file(
                io.BytesIO(report.encode()),
                mimetype='text/html',
                as_attachment=True,
                download_name=f'security-report-{datetime.now().strftime("%Y%m%d-%H%M%S")}.html'
            )
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

if __name__ == '__main__':
    print("=" * 70)
    print("🛡️  SECURITY CHECKER WEB APP")
    print("=" * 70)
    print()
    print(f"📊 Règles chargées: {len(checker.rules)}")
    print(f"📋 Patterns chargés: {len(checker.analysis_patterns)}")
    print()
    print("🌐 Serveur démarré sur: http://localhost:5002")
    print()
    print("=" * 70)
    app.run(debug=True, port=5002)

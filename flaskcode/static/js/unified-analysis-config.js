/**
 * Configuration Unifiée d'Analyse
 * Gère la configuration pour l'éditeur, les scripts et le security-manager
 */

(function() {
    'use strict';

    // Configuration globale partagée
    window.UnifiedAnalysisConfig = {
        // Configuration actuelle
        current: {
            security: {
                enabled: true,
                severity: {
                    critical: true,
                    high: true,
                    medium: true,
                    low: false,
                    info: false
                },
                categories: {
                    injection: true,
                    authentication: true,
                    cryptography: true,
                    xss: true,
                    'access-control': true,
                    configuration: false
                },
                standards: {
                    owasp: true,
                    'owasp-complete': true,
                    sans: true,
                    'sans-complete': false,
                    cert: true,
                    'cert-complete': false,
                    'pci-dss': false,
                    cwe: false
                }
            },
            errors: {
                enabled: true,
                types: {
                    syntax: true,
                    runtime: true,
                    logic: true,
                    import: true,
                    undefined: true
                },
                severity: {
                    error: true,
                    warning: true,
                    info: false
                }
            },
            quality: {
                enabled: true,
                checks: {
                    pep8: true,
                    complexity: true,
                    documentation: false,
                    naming: true,
                    unused: true
                }
            },
            options: {
                depth: 'standard',
                stopOnCritical: true,
                includeRecommendations: true,
                includeStatistics: true,
                includeCodeSnippets: false,
                groupBySeverity: true,
                realTimeAnalysis: true
            },
            fileTypes: {
                python: true,
                javascript: true,
                html: false,
                css: false
            }
        },

        // Charger la configuration depuis localStorage
        load: function() {
            const saved = localStorage.getItem('unifiedAnalysisConfig');
            if (saved) {
                try {
                    const config = JSON.parse(saved);
                    this.current = $.extend(true, this.current, config);
                    console.log('✅ Configuration unifiée chargée');
                } catch (e) {
                    console.error('❌ Erreur lors du chargement de la configuration:', e);
                }
            }
            return this.current;
        },

        // Sauvegarder la configuration
        save: function() {
            localStorage.setItem('unifiedAnalysisConfig', JSON.stringify(this.current));
            console.log('💾 Configuration unifiée sauvegardée');
            
            // Notifier tous les composants
            $(document).trigger('analysisConfigChanged', [this.current]);
        },

        // Obtenir la configuration pour l'analyse de sécurité
        getSecurityConfig: function() {
            return {
                enabled: this.current.security.enabled,
                severity: this.current.security.severity,
                categories: this.current.security.categories,
                standards: this.current.security.standards,
                options: this.current.options
            };
        },

        // Obtenir la configuration pour l'analyse d'erreurs
        getErrorsConfig: function() {
            return {
                enabled: this.current.errors.enabled,
                types: this.current.errors.types,
                severity: this.current.errors.severity,
                options: this.current.options
            };
        },

        // Obtenir la configuration pour l'analyse de qualité
        getQualityConfig: function() {
            return {
                enabled: this.current.quality.enabled,
                checks: this.current.quality.checks,
                options: this.current.options
            };
        },

        // Filtrer les résultats selon la configuration
        filterResults: function(results) {
            if (!results || !Array.isArray(results)) {
                console.log('⚠️ filterResults: pas de résultats ou pas un tableau');
                return [];
            }

            console.log(`🔍 Filtrage de ${results.length} résultats...`);
            
            const filtered = results.filter(result => {
                if (!result) return false;
                
                // Déterminer le type si non spécifié
                const type = result.type || (result.severity ? 'security' : 'error');
                
                // Filtrer par type d'analyse
                if (type === 'security') {
                    // Vérifier si l'analyse de sécurité est activée
                    if (!this.current.security.enabled) {
                        console.log('❌ Sécurité désactivée, filtrage de:', result.id || result.name);
                        return false;
                    }
                    
                    // Vérifier la sévérité
                    const severity = (result.severity || 'low').toLowerCase();
                    if (!this.current.security.severity[severity]) {
                        console.log(`❌ Sévérité ${severity} désactivée, filtrage de:`, result.id || result.name);
                        return false;
                    }
                    
                    // Vérifier la catégorie si présente
                    if (result.category) {
                        const category = result.category.toLowerCase();
                        if (!this.current.security.categories[category]) {
                            console.log(`❌ Catégorie ${category} désactivée, filtrage de:`, result.id || result.name);
                            return false;
                        }
                    }
                    
                    // Vérifier le standard si présent
                    if (result.standard) {
                        const standard = result.standard.toLowerCase();
                        if (!this.current.security.standards[standard]) {
                            console.log(`❌ Standard ${standard} désactivé, filtrage de:`, result.id || result.name);
                            return false;
                        }
                    }
                }
                
                if (type === 'error') {
                    // Vérifier si l'analyse d'erreurs est activée
                    if (!this.current.errors.enabled) {
                        console.log('❌ Erreurs désactivées, filtrage de:', result.message);
                        return false;
                    }
                    
                    // Vérifier le type d'erreur
                    const errorType = result.errorType || 'syntax';
                    if (!this.current.errors.types[errorType]) {
                        console.log(`❌ Type d'erreur ${errorType} désactivé, filtrage de:`, result.message);
                        return false;
                    }
                    
                    // Vérifier la sévérité
                    const severity = (result.severity || 'error').toLowerCase();
                    if (!this.current.errors.severity[severity]) {
                        console.log(`❌ Sévérité ${severity} désactivée, filtrage de:`, result.message);
                        return false;
                    }
                }
                
                if (type === 'quality') {
                    // Vérifier si l'analyse de qualité est activée
                    if (!this.current.quality.enabled) {
                        console.log('❌ Qualité désactivée, filtrage de:', result.message);
                        return false;
                    }
                    
                    // Vérifier le type de vérification
                    if (result.check && !this.current.quality.checks[result.check]) {
                        console.log(`❌ Vérification ${result.check} désactivée, filtrage de:`, result.message);
                        return false;
                    }
                }

                return true;
            });
            
            console.log(`✅ ${filtered.length} résultats après filtrage (${results.length - filtered.length} filtrés)`);
            return filtered;
        },

        // Appliquer un profil prédéfini
        applyPreset: function(presetName) {
            const presets = {
                development: {
                    security: {
                        enabled: true,
                        severity: { critical: true, high: true, medium: false, low: false, info: false }
                    },
                    errors: {
                        enabled: true,
                        severity: { error: true, warning: true, info: false }
                    },
                    quality: {
                        enabled: false
                    },
                    options: {
                        depth: 'fast',
                        stopOnCritical: false,
                        realTimeAnalysis: true
                    }
                },
                production: {
                    security: {
                        enabled: true,
                        severity: { critical: true, high: false, medium: false, low: false, info: false }
                    },
                    errors: {
                        enabled: true,
                        severity: { error: true, warning: false, info: false }
                    },
                    quality: {
                        enabled: false
                    },
                    options: {
                        depth: 'fast',
                        stopOnCritical: true,
                        realTimeAnalysis: false
                    }
                },
                'security-audit': {
                    security: {
                        enabled: true,
                        severity: { critical: true, high: true, medium: true, low: true, info: true }
                    },
                    errors: {
                        enabled: true,
                        severity: { error: true, warning: true, info: true }
                    },
                    quality: {
                        enabled: true
                    },
                    options: {
                        depth: 'thorough',
                        stopOnCritical: false,
                        includeCodeSnippets: true,
                        realTimeAnalysis: false
                    }
                },
                complete: {
                    security: {
                        enabled: true,
                        severity: { critical: true, high: true, medium: true, low: true, info: true }
                    },
                    errors: {
                        enabled: true,
                        severity: { error: true, warning: true, info: true }
                    },
                    quality: {
                        enabled: true
                    },
                    options: {
                        depth: 'thorough',
                        stopOnCritical: false,
                        includeRecommendations: true,
                        includeStatistics: true,
                        includeCodeSnippets: true,
                        realTimeAnalysis: true
                    }
                }
            };

            const preset = presets[presetName];
            if (preset) {
                this.current = $.extend(true, this.current, preset);
                this.save();
                console.log(`✅ Profil "${presetName}" appliqué`);
                return true;
            }
            return false;
        },

        // Obtenir un résumé de la configuration
        getSummary: function() {
            const securityCount = Object.values(this.current.security.severity).filter(v => v).length;
            const errorsCount = Object.values(this.current.errors.types).filter(v => v).length;
            const qualityCount = Object.values(this.current.quality.checks).filter(v => v).length;

            return {
                security: {
                    enabled: this.current.security.enabled,
                    severityCount: securityCount,
                    categoriesCount: Object.values(this.current.security.categories).filter(v => v).length,
                    standardsCount: Object.values(this.current.security.standards).filter(v => v).length
                },
                errors: {
                    enabled: this.current.errors.enabled,
                    typesCount: errorsCount,
                    severityCount: Object.values(this.current.errors.severity).filter(v => v).length
                },
                quality: {
                    enabled: this.current.quality.enabled,
                    checksCount: qualityCount
                },
                total: {
                    enabled: [
                        this.current.security.enabled,
                        this.current.errors.enabled,
                        this.current.quality.enabled
                    ].filter(v => v).length,
                    checks: securityCount + errorsCount + qualityCount
                }
            };
        }
    };

    // Charger la configuration au démarrage
    $(document).ready(function() {
        window.UnifiedAnalysisConfig.load();
        console.log('🔧 Configuration unifiée d\'analyse initialisée');
    });

})();

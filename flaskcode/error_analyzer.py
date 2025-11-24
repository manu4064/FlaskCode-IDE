"""
Analyseur d'erreurs Python
Détecte les erreurs de syntaxe, les erreurs de logique et les mauvaises pratiques
"""

import ast
import re
import sys
from typing import Dict, List, Any

class ErrorAnalyzer:
    """Analyseur d'erreurs Python"""

    def __init__(self, config: Dict = None):
        self.errors = []
        self.warnings = []
        self.config = config or self._get_default_config()

    def _get_default_config(self):
        """Retourne la configuration par défaut"""
        return {
            'enabled': True,
            'check_syntax': True,
            'check_ast': True,
            'check_patterns': True,
            'check_imports': True,
            'severity': ['error', 'warning'],
        }

    def analyze_code(self, code: str, filename: str = '<string>') -> Dict[str, Any]:
        """
        Analyse le code Python et retourne les erreurs et avertissements

        Args:
            code: Code Python à analyser
            filename: Nom du fichier (optionnel)

        Returns:
            Dict avec les erreurs et avertissements
        """
        self.errors = []
        self.warnings = []

        if not self.config.get('enabled', True):
            return {
                'success': True,
                'errors': [],
                'warnings': [],
                'error_count': 0,
                'warning_count': 0
            }

        # 1. Vérifier les erreurs de syntaxe
        if self.config.get('check_syntax', True):
            self._check_syntax(code, filename)

        # 2. Analyser avec AST si pas d'erreur de syntaxe
        if self.config.get('check_ast', True) and not self.errors:
            try:
                tree = ast.parse(code, filename)
                self._analyze_ast(tree, code)
            except SyntaxError:
                pass  # Déjà géré dans _check_syntax

        # 3. Vérifier les patterns problématiques
        if self.config.get('check_patterns', True):
            self._check_patterns(code)

        # 4. Vérifier les imports
        if self.config.get('check_imports', True):
            self._check_imports(code)

        # 5. Filtrer les résultats par sévérité
        enabled_severity = self.config.get('severity', ['error', 'warning'])
        self.errors = [e for e in self.errors if e.get('severity') in enabled_severity]
        self.warnings = [w for w in self.warnings if w.get('severity') in enabled_severity]

        return {
            'success': True,
            'errors': self.errors,
            'warnings': self.warnings,
            'error_count': len(self.errors),
            'warning_count': len(self.warnings)
        }

    def _check_syntax(self, code: str, filename: str):
        """Vérifie les erreurs de syntaxe"""
        try:
            compile(code, filename, 'exec')
        except SyntaxError as e:
            self.errors.append({
                'type': 'SyntaxError',
                'message': str(e.msg),
                'line': e.lineno,
                'column': e.offset or 0,
                'severity': 'error',
                'text': e.text.strip() if e.text else ''
            })
        except IndentationError as e:
            self.errors.append({
                'type': 'IndentationError',
                'message': str(e.msg),
                'line': e.lineno,
                'column': e.offset or 0,
                'severity': 'error',
                'text': e.text.strip() if e.text else ''
            })
        except Exception as e:
            self.errors.append({
                'type': 'CompileError',
                'message': str(e),
                'line': 1,
                'column': 0,
                'severity': 'error',
                'text': ''
            })

    def _analyze_ast(self, tree: ast.AST, code: str):
        """Analyse l'arbre syntaxique abstrait"""
        lines = code.split('\n')

        for node in ast.walk(tree):
            # Vérifier les variables non définies
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                # Note: Détection basique, peut avoir des faux positifs
                pass

            # Vérifier les fonctions sans return
            if isinstance(node, ast.FunctionDef):
                self._check_function(node, lines)

            # Vérifier les classes
            if isinstance(node, ast.ClassDef):
                self._check_class(node, lines)

            # Vérifier les try/except
            if isinstance(node, ast.Try):
                self._check_try_except(node, lines)

            # Vérifier les comparaisons
            if isinstance(node, ast.Compare):
                self._check_comparison(node, lines)

    def _check_function(self, node: ast.FunctionDef, lines: List[str]):
        """Vérifie les problèmes dans les fonctions"""
        # Vérifier les arguments mutables par défaut
        for default in node.args.defaults:
            if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                self.warnings.append({
                    'type': 'MutableDefaultArgument',
                    'message': 'Argument par défaut mutable (liste, dict, set)',
                    'line': node.lineno,
                    'column': node.col_offset,
                    'severity': 'warning',
                    'text': lines[node.lineno - 1] if node.lineno <= len(lines) else ''
                })

        # Vérifier si la fonction est vide
        if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
            self.warnings.append({
                'type': 'EmptyFunction',
                'message': f'Fonction "{node.name}" vide',
                'line': node.lineno,
                'column': node.col_offset,
                'severity': 'info',
                'text': lines[node.lineno - 1] if node.lineno <= len(lines) else ''
            })

    def _check_class(self, node: ast.ClassDef, lines: List[str]):
        """Vérifie les problèmes dans les classes"""
        # Vérifier si la classe est vide
        if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
            self.warnings.append({
                'type': 'EmptyClass',
                'message': f'Classe "{node.name}" vide',
                'line': node.lineno,
                'column': node.col_offset,
                'severity': 'info',
                'text': lines[node.lineno - 1] if node.lineno <= len(lines) else ''
            })

    def _check_try_except(self, node: ast.Try, lines: List[str]):
        """Vérifie les blocs try/except"""
        for handler in node.handlers:
            # Bare except
            if handler.type is None:
                self.warnings.append({
                    'type': 'BareExcept',
                    'message': 'Utilisation de "except:" sans type d\'exception',
                    'line': handler.lineno,
                    'column': handler.col_offset,
                    'severity': 'warning',
                    'text': lines[handler.lineno - 1] if handler.lineno <= len(lines) else ''
                })

            # Except vide avec pass
            if len(handler.body) == 1 and isinstance(handler.body[0], ast.Pass):
                self.warnings.append({
                    'type': 'SilentException',
                    'message': 'Exception silencieuse (except avec pass)',
                    'line': handler.lineno,
                    'column': handler.col_offset,
                    'severity': 'warning',
                    'text': lines[handler.lineno - 1] if handler.lineno <= len(lines) else ''
                })

    def _check_comparison(self, node: ast.Compare, lines: List[str]):
        """Vérifie les comparaisons"""
        # Vérifier "is" avec des littéraux
        for op, comparator in zip(node.ops, node.comparators):
            if isinstance(op, (ast.Is, ast.IsNot)):
                if isinstance(comparator, ast.Constant):
                    if not (isinstance(comparator, ast.Constant) and comparator.value is None):
                        self.warnings.append({
                            'type': 'IsWithLiteral',
                            'message': 'Utilisation de "is" avec un littéral (utilisez ==)',
                            'line': node.lineno,
                            'column': node.col_offset,
                            'severity': 'warning',
                            'text': lines[node.lineno - 1] if node.lineno <= len(lines) else ''
                        })

    def _check_patterns(self, code: str):
        """Vérifie les patterns problématiques avec regex"""
        lines = code.split('\n')

        patterns = [
            # eval, exec, compile
            (r'\beval\s*\(', 'eval()', 'Utilisation de eval() - Risque de sécurité', 'error'),
            (r'\bexec\s*\(', 'exec()', 'Utilisation de exec() - Risque de sécurité', 'error'),

            # Comparaison avec None
            (r'==\s*None|None\s*==', '== None', 'Utilisez "is None" au lieu de "== None"', 'warning'),
            (r'!=\s*None|None\s*!=', '!= None', 'Utilisez "is not None" au lieu de "!= None"', 'warning'),

            # Print sans parenthèses (Python 2)
            (r'^\s*print\s+[^(]', 'print', 'print sans parenthèses (Python 2)', 'error'),

            # Import *
            (r'from\s+\w+\s+import\s+\*', 'import *', 'Import * déconseillé', 'warning'),

            # Variables non utilisées (basique)
            (r'^\s*_\w+\s*=', 'Variable _', 'Variable privée non utilisée?', 'info'),
        ]

        for i, line in enumerate(lines, 1):
            for pattern, name, message, severity in patterns:
                if re.search(pattern, line):
                    self.warnings.append({
                        'type': 'Pattern',
                        'message': message,
                        'line': i,
                        'column': 0,
                        'severity': severity,
                        'text': line.strip()
                    })

    def _check_imports(self, code: str):
        """Vérifie les imports"""
        lines = code.split('\n')

        for i, line in enumerate(lines, 1):
            # Import non standard en début de ligne
            if re.match(r'^\s*import\s+', line) or re.match(r'^\s*from\s+\w+\s+import', line):
                # Vérifier si l'import est dans une fonction (indentation)
                if line.startswith('    ') or line.startswith('\t'):
                    self.warnings.append({
                        'type': 'ImportInFunction',
                        'message': 'Import dans une fonction (devrait être en haut du fichier)',
                        'line': i,
                        'column': 0,
                        'severity': 'info',
                        'text': line.strip()
                    })


def analyze_file(file_path: str) -> Dict[str, Any]:
    """
    Analyse un fichier Python

    Args:
        file_path: Chemin du fichier

    Returns:
        Dict avec les erreurs et avertissements
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()

        analyzer = ErrorAnalyzer()
        return analyzer.analyze_code(code, file_path)
    except FileNotFoundError:
        return {
            'success': False,
            'message': f'Fichier non trouvé: {file_path}',
            'errors': [],
            'warnings': []
        }
    except Exception as e:
        return {
            'success': False,
            'message': f'Erreur lors de l\'analyse: {str(e)}',
            'errors': [],
            'warnings': []
        }


def get_error_summary(errors: List[Dict], warnings: List[Dict]) -> Dict[str, Any]:
    """
    Génère un résumé des erreurs et avertissements

    Args:
        errors: Liste des erreurs
        warnings: Liste des avertissements

    Returns:
        Dict avec le résumé
    """
    error_types = {}
    warning_types = {}

    for error in errors:
        error_type = error.get('type', 'Unknown')
        error_types[error_type] = error_types.get(error_type, 0) + 1

    for warning in warnings:
        warning_type = warning.get('type', 'Unknown')
        warning_types[warning_type] = warning_types.get(warning_type, 0) + 1

    return {
        'total_errors': len(errors),
        'total_warnings': len(warnings),
        'error_types': error_types,
        'warning_types': warning_types,
        'has_syntax_errors': any(e.get('type') in ['SyntaxError', 'IndentationError'] for e in errors),
        'has_security_issues': any(e.get('type') == 'Pattern' and 'eval' in e.get('message', '') for e in errors)
    }

"""
Système d'autocomplétion Python basé sur l'analyse des imports
"""
import ast
import os
import sys
import importlib
import inspect

def analyze_imports(code):
    """Analyse les imports dans un code Python"""
    try:
        tree = ast.parse(code)
        imports = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append({
                        'type': 'import',
                        'module': alias.name,
                        'alias': alias.asname
                    })
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ''
                for alias in node.names:
                    imports.append({
                        'type': 'from',
                        'module': module,
                        'name': alias.name,
                        'alias': alias.asname
                    })
        
        return {'success': True, 'imports': imports}
    except SyntaxError as e:
        return {'success': False, 'message': f'Erreur de syntaxe: {str(e)}'}
    except Exception as e:
        return {'success': False, 'message': str(e)}

def get_module_members(module_name):
    """Récupère les membres d'un module"""
    try:
        module = importlib.import_module(module_name)
        members = []
        
        for name in dir(module):
            if not name.startswith('_'):
                try:
                    obj = getattr(module, name)
                    member_type = 'function' if callable(obj) else 'variable'
                    
                    # Récupérer la signature pour les fonctions
                    signature = None
                    doc = None
                    if callable(obj):
                        try:
                            signature = str(inspect.signature(obj))
                            doc = inspect.getdoc(obj)
                        except:
                            pass
                    
                    members.append({
                        'name': name,
                        'type': member_type,
                        'signature': signature,
                        'doc': doc
                    })
                except:
                    pass
        
        return {'success': True, 'members': members}
    except ImportError:
        return {'success': False, 'message': f'Module {module_name} non trouvé'}
    except Exception as e:
        return {'success': False, 'message': str(e)}

def get_suggestions(code, cursor_position):
    """Génère des suggestions d'autocomplétion"""
    # Analyser les imports
    imports_result = analyze_imports(code)
    if not imports_result['success']:
        return {'success': True, 'suggestions': []}
    
    suggestions = []
    
    # Ajouter les modules importés
    for imp in imports_result['imports']:
        if imp['type'] == 'import':
            module_name = imp['alias'] or imp['module']
            suggestions.append({
                'label': module_name,
                'kind': 'module',
                'detail': f"Module: {imp['module']}",
                'insertText': module_name
            })
            
            # Ajouter les membres du module
            members_result = get_module_members(imp['module'])
            if members_result['success']:
                for member in members_result['members']:
                    suggestions.append({
                        'label': f"{module_name}.{member['name']}",
                        'kind': member['type'],
                        'detail': member.get('signature') or member['type'],
                        'documentation': member.get('doc'),
                        'insertText': f"{module_name}.{member['name']}"
                    })
        
        elif imp['type'] == 'from':
            name = imp['alias'] or imp['name']
            suggestions.append({
                'label': name,
                'kind': 'function',
                'detail': f"From {imp['module']}",
                'insertText': name
            })
    
    # Ajouter les mots-clés Python
    python_keywords = [
        'def', 'class', 'if', 'elif', 'else', 'for', 'while', 'try', 'except',
        'finally', 'with', 'as', 'import', 'from', 'return', 'yield', 'pass',
        'break', 'continue', 'raise', 'assert', 'lambda', 'global', 'nonlocal'
    ]
    
    for keyword in python_keywords:
        suggestions.append({
            'label': keyword,
            'kind': 'keyword',
            'detail': 'Python keyword',
            'insertText': keyword
        })
    
    # Ajouter les built-ins Python
    builtins = [
        'print', 'len', 'range', 'str', 'int', 'float', 'list', 'dict', 'set',
        'tuple', 'bool', 'type', 'isinstance', 'hasattr', 'getattr', 'setattr',
        'open', 'input', 'enumerate', 'zip', 'map', 'filter', 'sorted', 'sum',
        'min', 'max', 'abs', 'round', 'all', 'any'
    ]
    
    for builtin in builtins:
        suggestions.append({
            'label': builtin,
            'kind': 'function',
            'detail': 'Built-in function',
            'insertText': builtin
        })
    
    return {'success': True, 'suggestions': suggestions}

def extract_functions_and_classes(code):
    """Extrait les fonctions et classes définies dans le code"""
    try:
        tree = ast.parse(code)
        definitions = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Extraire les arguments
                args = [arg.arg for arg in node.args.args]
                definitions.append({
                    'type': 'function',
                    'name': node.name,
                    'args': args,
                    'lineno': node.lineno
                })
            elif isinstance(node, ast.ClassDef):
                # Extraire les méthodes
                methods = []
                for item in node.body:
                    if isinstance(item, ast.FunctionDef):
                        methods.append(item.name)
                
                definitions.append({
                    'type': 'class',
                    'name': node.name,
                    'methods': methods,
                    'lineno': node.lineno
                })
        
        return {'success': True, 'definitions': definitions}
    except SyntaxError as e:
        return {'success': False, 'message': f'Erreur de syntaxe: {str(e)}'}
    except Exception as e:
        return {'success': False, 'message': str(e)}

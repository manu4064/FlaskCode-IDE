"""
Gestion de versions Git pour les applications Flask
"""
import os
import subprocess
from datetime import datetime

class GitManager:
    """Gestionnaire Git pour une application"""
    
    def __init__(self, app_path):
        self.app_path = app_path
        self.git_dir = os.path.join(app_path, '.git')
    
    def is_initialized(self):
        """Vérifie si Git est initialisé"""
        return os.path.isdir(self.git_dir)
    
    def init(self):
        """Initialise un dépôt Git"""
        if self.is_initialized():
            return {'success': False, 'message': 'Git déjà initialisé'}
        
        try:
            result = subprocess.run(
                ['git', 'init'],
                cwd=self.app_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            # Créer .gitignore par défaut
            gitignore_path = os.path.join(self.app_path, '.gitignore')
            if not os.path.exists(gitignore_path):
                with open(gitignore_path, 'w') as f:
                    f.write('__pycache__/\n*.pyc\n*.pyo\n*.pyd\n.Python\n')
                    f.write('env/\nvenv/\n*.db\n*.log\n.DS_Store\n')
            
            return {'success': True, 'message': 'Dépôt Git initialisé'}
        except subprocess.CalledProcessError as e:
            return {'success': False, 'message': f'Erreur: {e.stderr}'}
        except FileNotFoundError:
            return {'success': False, 'message': 'Git n\'est pas installé'}
    
    def status(self):
        """Récupère le statut Git"""
        if not self.is_initialized():
            return {'success': False, 'message': 'Git non initialisé'}
        
        try:
            result = subprocess.run(
                ['git', 'status', '--porcelain'],
                cwd=self.app_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            files = []
            for line in result.stdout.strip().split('\n'):
                if line:
                    status = line[:2].strip()
                    filepath = line[3:]
                    files.append({'status': status, 'file': filepath})
            
            return {'success': True, 'files': files}
        except subprocess.CalledProcessError as e:
            return {'success': False, 'message': f'Erreur: {e.stderr}'}
    
    def commit(self, message, author='FlaskCode User <user@flaskcode.local>'):
        """Crée un commit"""
        if not self.is_initialized():
            return {'success': False, 'message': 'Git non initialisé'}
        
        try:
            # Ajouter tous les fichiers
            subprocess.run(
                ['git', 'add', '.'],
                cwd=self.app_path,
                capture_output=True,
                check=True
            )
            
            # Créer le commit
            result = subprocess.run(
                ['git', 'commit', '-m', message, '--author', author],
                cwd=self.app_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            return {'success': True, 'message': 'Commit créé avec succès'}
        except subprocess.CalledProcessError as e:
            error_msg = e.stderr if e.stderr else 'Aucun changement à commiter'
            return {'success': False, 'message': error_msg}
    
    def log(self, limit=20):
        """Récupère l'historique des commits"""
        if not self.is_initialized():
            return {'success': False, 'message': 'Git non initialisé'}
        
        try:
            result = subprocess.run(
                ['git', 'log', f'--max-count={limit}', '--pretty=format:%H|%an|%ae|%ad|%s', '--date=iso'],
                cwd=self.app_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            commits = []
            for line in result.stdout.strip().split('\n'):
                if line:
                    parts = line.split('|')
                    if len(parts) == 5:
                        commits.append({
                            'hash': parts[0],
                            'author': parts[1],
                            'email': parts[2],
                            'date': parts[3],
                            'message': parts[4]
                        })
            
            return {'success': True, 'commits': commits}
        except subprocess.CalledProcessError as e:
            return {'success': False, 'message': f'Erreur: {e.stderr}'}
    
    def diff(self, commit_hash=None):
        """Récupère les différences"""
        if not self.is_initialized():
            return {'success': False, 'message': 'Git non initialisé'}
        
        try:
            cmd = ['git', 'diff']
            if commit_hash:
                cmd.append(commit_hash)
            
            result = subprocess.run(
                cmd,
                cwd=self.app_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            return {'success': True, 'diff': result.stdout}
        except subprocess.CalledProcessError as e:
            return {'success': False, 'message': f'Erreur: {e.stderr}'}
    
    def branches(self):
        """Liste les branches"""
        if not self.is_initialized():
            return {'success': False, 'message': 'Git non initialisé'}
        
        try:
            result = subprocess.run(
                ['git', 'branch', '-a'],
                cwd=self.app_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            branches = []
            current = None
            for line in result.stdout.strip().split('\n'):
                if line:
                    is_current = line.startswith('*')
                    branch_name = line.replace('*', '').strip()
                    branches.append({
                        'name': branch_name,
                        'current': is_current
                    })
                    if is_current:
                        current = branch_name
            
            return {'success': True, 'branches': branches, 'current': current}
        except subprocess.CalledProcessError as e:
            return {'success': False, 'message': f'Erreur: {e.stderr}'}
    
    def checkout(self, branch_name, create=False):
        """Change de branche"""
        if not self.is_initialized():
            return {'success': False, 'message': 'Git non initialisé'}
        
        try:
            cmd = ['git', 'checkout']
            if create:
                cmd.append('-b')
            cmd.append(branch_name)
            
            result = subprocess.run(
                cmd,
                cwd=self.app_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            return {'success': True, 'message': f'Branche {branch_name} activée'}
        except subprocess.CalledProcessError as e:
            return {'success': False, 'message': f'Erreur: {e.stderr}'}
    
    def revert(self, commit_hash):
        """Annule un commit"""
        if not self.is_initialized():
            return {'success': False, 'message': 'Git non initialisé'}
        
        try:
            result = subprocess.run(
                ['git', 'revert', commit_hash, '--no-edit'],
                cwd=self.app_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            return {'success': True, 'message': 'Commit annulé'}
        except subprocess.CalledProcessError as e:
            return {'success': False, 'message': f'Erreur: {e.stderr}'}

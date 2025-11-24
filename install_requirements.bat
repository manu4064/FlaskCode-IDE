REM Charger les variables d'environnement depuis var_env.txt
call var_env.bat

REM Vérifie si pip est disponible
%PYTHON_EXE% -m pip --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo [ERREUR] pip n'est pas installé. Veuillez exécuter get-pip.py avec %PYTHON_EXE%
    exit /b 1
)

REM Installation des dépendances
echo [INFO] Installation des dépendances depuis requirements.txt...
%PYTHON_EXE% -m pip install --upgrade pip
%PYTHON_EXE% -m pip install -r requirements.txt

echo [SUCCÈS] Installation terminée.
pause
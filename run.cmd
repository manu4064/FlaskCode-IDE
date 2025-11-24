
@echo off
REM Charger les variables d'environnement depuis var_env.txt
call var_env.bat

REM Exécuter le script principal
%PYTHON_EXE% %MAIN_SCRIPT%

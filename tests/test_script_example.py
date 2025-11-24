#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de test pour l'analyseur dans le gestionnaire de scripts
Ce script contient intentionnellement des erreurs et problèmes de sécurité
"""

import os
import subprocess

# Problème de sécurité : mot de passe en dur
password = "secret123"
api_key = "sk-1234567890abcdef"

def process_data(user_input):
    """Fonction avec plusieurs problèmes"""
    
    # Problème de sécurité : eval
    result = eval(user_input)
    
    # Problème de sécurité : subprocess avec shell=True
    subprocess.run(user_input, shell=True)
    
    # Mauvaise pratique : comparaison avec None
    if result == None:
        return False
    
    return result

# Fonction vide (avertissement)
def empty_function():
    pass

# Classe vide (avertissement)
class EmptyClass:
    pass

# Try/except vide (avertissement)
try:
    x = 1 / 0
except:
    pass

# Import * (avertissement)
from os import *

def main():
    """Fonction principale"""
    print("Script de test pour l'analyseur")
    
    # Utilisation de la fonction problématique
    data = process_data("test")
    print(f"Résultat: {data}")

if __name__ == "__main__":
    main()

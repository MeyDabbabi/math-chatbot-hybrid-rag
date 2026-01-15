# Script pour collecter des données mathématiques

import os
import requests

# Créer un dossier pour stocker les données
os.makedirs("data/math_documents", exist_ok=True)

print("🎓 Collecte de données mathématiques...")

# Sources de données gratuites
sources = [
    {
        "name": "Algèbre Linéaire",
        "url": "https://raw.githubusercontent.com/rossant/awesome-math/master/README.md",
        "filename": "algebre_lineaire.md"
    }
]

print("✅ Dossier 'data' créé!")
print("📝 Prêt à collecter des documents mathématiques")

import json


# 1. Fonction pour lire les personnages dans un fichier JSON
def _lire_personnages(nom_fichier):
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        personnages = json.load(fichier)

    resultat = []

    for personnage in personnages:
        resultat.append((
            personnage["code"],
            personnage["nom"],
            personnage["role"]
        ))

    return tuple(resultat)


# 2. Structures de données globales

# Chargement des visiteurs
VISITEURS = _lire_personnages("visiteurs.json")

# Chargement des employés
EMPLOYES = _lire_personnages("employes.json")

# Dictionnaire associant chaque code à son nom
CODES = {}

for personnage in VISITEURS + EMPLOYES:
    CODES[personnage[0]] = personnage[1]

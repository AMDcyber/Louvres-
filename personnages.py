
import json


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


VISITEURS = _lire_personnages("data/visiteurs.json")

EMPLOYES = _lire_personnages("data/employes.json")

CODES = {}

for personnage in VISITEURS + EMPLOYES:
    CODES[personnage[0]] = personnage[1]

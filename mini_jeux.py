import json
import unicodedata


def _charger_enigme(identifiant):
    with open("data/enigmes.json", "r", encoding="utf-8") as f:
        donnees = json.load(f)
    enigmes = donnees.get("enigmes", []) if isinstance(donnees, dict) else donnees
    for enigme in enigmes:
        if enigme.get("id") == identifiant:
            return enigme
    return {}


def _normaliser(texte):
    sans_accents = unicodedata.normalize("NFD", texte)
    epure = "".join(c for c in sans_accents if unicodedata.category(c) != "Mn")
    return epure.strip().lower()

import copy
import json
import os
import shutil
import time


CHEMIN_SAUVEGARDE = "data/sauvegarde.json"


def verifier():
    if not os.path.exists(CHEMIN_SAUVEGARDE) or os.path.getsize(CHEMIN_SAUVEGARDE) == 0:
        return None, None, None
    with open(CHEMIN_SAUVEGARDE, "r", encoding="utf-8") as f:
        donnees = json.load(f)
    if not isinstance(donnees, dict):
        return None, None, None
    return (
        donnees.get("detective"),
        donnees.get("contexte"),
        donnees.get("verite"),
    )


def charger():
    return verifier()


def sauvegarder(detective, contexte, verite):
    dossier = os.path.dirname(CHEMIN_SAUVEGARDE)
    if dossier:
        os.makedirs(dossier, exist_ok=True)
    payload = {
        "detective": copy.deepcopy(detective),
        "contexte": copy.deepcopy(contexte),
        "verite": copy.deepcopy(verite),
        "sauvegarde_le": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    tmp_path = CHEMIN_SAUVEGARDE + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=4)
    shutil.move(tmp_path, CHEMIN_SAUVEGARDE)


def effacer():
    dossier = os.path.dirname(CHEMIN_SAUVEGARDE)
    if dossier:
        os.makedirs(dossier, exist_ok=True)
    payload = {
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarde_le": None,
    }
    with open(CHEMIN_SAUVEGARDE, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=4)
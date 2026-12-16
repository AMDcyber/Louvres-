def creer_detective(nom):
    detective = {
        "nom": nom,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }

    return detective
import random

verite = {
    "coupable_principal": random.choice(["V01", "V02", "V03", "V04", "V05", "V06", "V07"]),
    "complice": random.choice(["E01", "E02", "E03", "E04", "E05"]),
    "type_affaire": random.choice(["voleur_complice", "faux_vol"]),
    "innocente": None,
    "vol_au_depart": 20600000,
    "scores_de_base": {
        "V01": random.randint(0, 30),
        "V02": random.randint(0, 30),
        "V03": random.randint(0, 30),
        "V04": random.randint(0, 30),
        "V05": random.randint(0, 30),
        "V06": random.randint(0, 30),
        "V07": random.randint(0, 30),
        "E01": random.randint(0, 30),
        "E02": random.randint(0, 30),
        "E03": random.randint(0, 30),
        "E04": random.randint(0, 30),
        "E05": random.randint(0, 30)
    }
}

contexte = {
    "interroges": []
}
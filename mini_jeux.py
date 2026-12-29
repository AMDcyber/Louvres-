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

def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    if not enigme:
        return False
    print(enigme.get("titre", ""))
    print(enigme.get("question", ""))
    attendu = _normaliser(str(enigme.get("reponse", "")))
    tentatives = 0
    while tentatives < 3:
        saisie = input("Code : ").strip()
        if not saisie:
            continue
        tentatives += 1
        if _normaliser(saisie) == attendu:
            score = detective.get("score", 0) + 10
            detective["score"] = max(0, min(100, score))
            return True
    score = detective.get("score", 0) - 10
    detective["score"] = max(0, min(100, score))
    return False

from collections import Counter


def mots_cles(detective):
    enigme = _charger_enigme("E02")
    if not enigme:
        return False
    print(enigme.get("titre", ""))
    print(enigme.get("question", ""))
    attendu = _normaliser(str(enigme.get("reponse", "")))
    if not attendu:
        registre = str(enigme.get("registre", ""))
        mots = [_normaliser(m) for m in registre.split() if m.strip()]
        if mots:
            attendu = Counter(mots).most_common(1)[0][0]
    tentatives = 0
    while tentatives < 3:
        saisie = input("Mot-clé : ").strip()
        if not saisie:
            continue
        tentatives += 1
        if _normaliser(saisie) == attendu:
            score = detective.get("score", 0) + 10
            detective["score"] = max(0, min(100, score))
            return True
        score = detective.get("score", 0) - 2
        detective["score"] = max(0, min(100, score))
    if attendu:
        print(attendu)
    return False

import string


def _borner_score(detective, delta):
    score = detective.get("score", 0) + delta
    detective["score"] = max(0, min(100, score))


def incoherence(detective, verite):
    enigme = _charger_enigme("E03")
    if not isinstance(enigme, dict) or not enigme:
        return False
    versions = enigme.get("versions", {})
    type_affaire = verite.get("type_affaire") if isinstance(verite, dict) else None
    version = versions.get(type_affaire) if isinstance(versions, dict) else None
    if not isinstance(version, dict):
        return False
    question = str(version.get("question", enigme.get("question", "")))
    choix = list(version.get("choix", []))
    attendu = _normaliser(str(version.get("reponse", "")))
    lettres = list(string.ascii_lowercase[: len(choix)])
    mapping = {}
    for idx, c in enumerate(choix):
        mapping[_normaliser(str(c))] = _normaliser(str(c))
        if idx < len(lettres):
            mapping[lettres[idx]] = _normaliser(str(c))
    tentatives = 0
    while tentatives < 3:
        if question:
            print(question)
        for idx, c in enumerate(choix):
            prefix = f"{lettres[idx]}) " if idx < len(lettres) else ""
            print(f"{prefix}{c}")
        saisie = _normaliser(input("Choix : "))
        if not saisie or saisie not in mapping:
            continue
        tentatives += 1
        if mapping[saisie] == attendu:
            _borner_score(detective, 10)
            return True
        _borner_score(detective, -3)
    if version.get("reponse"):
        print(version.get("reponse"))
    return False


def horaires(detective):
    enigme = _charger_enigme("E04")
    if not isinstance(enigme, dict) or not enigme:
        return False
    evenements = list(enigme.get("evenements", enigme.get("chronologie", [])))
    ordre_attendu = list(enigme.get("ordre_correct", enigme.get("ordre", evenements)))
    for e in evenements:
        print(e)
    attendu_norm = [_normaliser(str(x)) for x in ordre_attendu]
    for _ in range(3):
        saisie = input("Ordre (séparé par des virgules) : ").strip()
        if not saisie:
            continue
        propose = [_normaliser(x) for x in saisie.split(",")]
        if propose == attendu_norm:
            _borner_score(detective, 10)
            for e in ordre_attendu:
                print(e)
            return True
        _borner_score(detective, -3)
    for e in ordre_attendu:
        print(e)
    return False
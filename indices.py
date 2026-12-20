def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        indices = ["I01", "I07", "I09", "I10"]
    else:
        indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        indices.append("I08")
    return indices


def _cibles(role, verite):
    implique = []
    innocente = []

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if verite["complice"] is not None:
            implique.append(verite["complice"])
        elif verite["coupable_principal"] is not None:
            implique.append(verite["coupable_principal"])

    elif role == "empreinte_gants" or role == "chronologie_trou":
        if verite["coupable_principal"] is not None:
            implique.append(verite["coupable_principal"])

    elif role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            if verite["visiteur_piege"] is not None:
                implique.append(verite["visiteur_piege"])
        else:
            if verite["coupable_principal"] is not None:
                implique.append(verite["coupable_principal"])

    elif role == "mise_en_scene":
        if verite["visiteur_piege"] is not None:
            implique.append(verite["visiteur_piege"])

    elif role == "alibi_solide":
        for visiteur in verite["visiteurs"]:
            if visiteur is not None:
                if visiteur != verite["coupable_principal"] and visiteur != verite["visiteur_piege"]:
                    innocente.append(visiteur)

    elif role == "faux_vol":
        for visiteur in verite["visiteurs"]:
            if visiteur is not None:
                innocente.append(visiteur)

    return implique, innocente


import json

def cartes_trouvees(detective, verite):
    # 1. Charger les cartes depuis indices.json
    with open("indices.json", "r", encoding="utf-8") as fichier:
        cartes = json.load(fichier)

    cartes_trouvees = []

    # 2. Parcourir les cartes
    for carte in cartes:
        # Vérifier si l'indice a été trouvé
        if carte["code"] in detective["indices_trouves"]:

            # 3. Récupérer les personnes impliquées et innocentées
            implique, innocente = _cibles(carte["role"], verite)

            # Ajouter les informations à la carte
            carte["implique"] = implique
            carte["innocente"] = innocente

            cartes_trouvees.append(carte)

    # 4. Retourner les cartes enrichies
    return cartes_trouvees


def analyser(detective, verite):

    # 1. Copier les scores de base
    scores = verite["scores_de_base"].copy()

    # 2. Récupérer les cartes trouvées
    cartes = cartes_trouvees(detective, verite)

    # 3. Parcourir les cartes
    for carte in cartes:

        # Augmenter le score des personnes impliquées
        for personne in carte["implique"]:
            scores[personne] += 15

        # Diminuer le score des personnes innocentées
        for personne in carte["innocente"]:
            scores[personne] -= 20

    # 4. Garder les scores entre 0 et 100
    for personne in scores:
        scores[personne] = max(0, min(100, scores[personne]))

    # 5. Créer les hypothèses
    hypotheses = {}

    for personne in scores:

        score = scores[personne]

        if score >= 70:
            hypotheses[personne] = "Très suspect : il faut concentrer les recherches sur lui."

        elif score >= 45:
            hypotheses[personne] = "Suspect : il doit être interrogé en priorité."

        elif score <= 10:
            hypotheses[personne] = "Personnage quasiment innocenté."

    # 6. Enregistrer les hypothèses dans le détective
    detective["hypotheses"] = hypotheses

    # 7. Retourner les scores
    return scores


def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)

    if len(cartes) == 0:
        print("Vous n'avez trouvé aucune carte d'indice.")

    else:
        for carte in cartes:
            print("------------------------------")
            print("Code :", carte["code"])
            print("Nom :", carte["nom"])
            print("Description :", carte["description"])
            print("Personnes impliquées :", carte["implique"])
            print("Personnes innocentées :", carte["innocente"])

        print("------------------------------")



def afficher_scores(scores):

    # Trier les personnages du plus suspect au moins suspect
    classement = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    # Afficher le classement
    for personne, score in classement:
        print(personne, ":", score, "/100")


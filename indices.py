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


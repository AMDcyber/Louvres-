from time import sleep

def titre():
    print("==============================")
    print("       ENQUÊTE MYSTÈRE DU LOUVRE")
    print("==============================")
    print("Une enquête pleine de mystères...")
    sleep(1)


def main():
    nom_saisi = ""

    while nom_saisi == "":
        nom_saisi = input("Entrez le nom du détective : ")

    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }

    titre()

    sleep(1)

    print("Bienvenue détective", detective["nom"])
    print("Votre enquête commence...")

    sleep(1)


main()

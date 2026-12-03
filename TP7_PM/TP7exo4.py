from datetime import datetime


def assurance(age, annee_permis, nb_accidents, anciennete):
    annee_courante = datetime.now().year


    if (nb_accidents < 0 or anciennete < 0 or age < 16 or annee_permis > annee_courante or (annee_courante - anciennete) < annee_permis):
        return "Anomalie"

    tarifs_base = {
        "jeune": ["Rouge", "Refus", "Refus"],
        "intermediaire": ["Orange", "Rouge", "Refus"],
        "experimente": ["Vert", "Orange", "Rouge"],
    }
    fidelite = {
        "Rouge": "Orange",
        "Orange": "Vert",
        "Vert": "Bleu",
        "Bleu": "Bleu",
        "Refus": "Refus",
    }

    anciennete_permis = annee_courante - annee_permis
    if age < 25 and anciennete_permis < 2:
        profil = "jeune"
    elif age >= 25 and anciennete_permis >= 2:
        profil = "experimente"
    else:
        profil = "intermediaire"

    if nb_accidents > 2:
        tarif = "Refus"
    else:
        tarif = tarifs_base[profil][nb_accidents]

    if anciennete > 1:
        tarif = fidelite[tarif]

    return tarif


resultats_conducteurs = {}

while True:
    nom = input("\nNom du conducteur (ou taper 'stop' pour finir) : ")
    if nom.lower() == "stop":
        break

    age = int(input("Âge : "))
    annee_permis = int(input("Année d'obtention du permis : "))
    nb_accidents = int(input("Nombre d'accidents : "))
    anciennete = int(input("Ancienneté chez l'assureur (en années) : "))

    tarif_obtenu = assurance(age, annee_permis, nb_accidents, anciennete)
    resultats_conducteurs[nom] = tarif_obtenu
    print(f"Tarif attribué à {nom} : {tarif_obtenu}")

print("\nRécapitulatif des tarifs :", resultats_conducteurs)

chaine_etudiants = """213615200;BESNIER;JEAN 
213565488;DUPOND;MARC 
214665555;DURAND;JULIE"""

def dico_etu(chaine):
    dico = {}
    for ligne in chaine.strip().splitlines():
        num, nom, prenom = ligne.strip().split(";")
        dico[num] = (f"{prenom} {nom}")
    return dico

resultat = dico_etu(chaine_etudiants)
print(resultat)

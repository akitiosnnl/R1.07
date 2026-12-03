def compter_lettres(liste_noms):
    dico = {}
    for nom in liste_noms:
        for lettre in nom.lower():
            if lettre.isalpha():
                if lettre in dico:
                    dico[lettre] += 1
                else:
                    dico[lettre] = 1
    return dict(sorted(dico.items()))

noms = ["Alice", "Bob", "Charlie"]
print(compter_lettres(noms))

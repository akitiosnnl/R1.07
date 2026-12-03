def vente_tot (dico):
    return sum(ventes.values())

ventes={"Dupont":14, "Hervy":19, "Geoffroy":15, "Layec":21}

print(f"Nombre de ventes : {vente_tot(ventes)}")

def meilleurs_vendeurs (dico):
    max_ventes = max(dico.values())
    return [nom for nom, nb in dico.items() if nb == max_ventes]

print(f"Meilleur vendeur : {meilleurs_vendeurs(ventes)}")

ventes_egalite = {"Dupont": 14, "Hervy": 21, "Geoffroy": 15, "Layec": 21}
print("Avec ex-aequo :", meilleurs_vendeurs(ventes_egalite))
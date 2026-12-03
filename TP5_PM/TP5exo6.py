T = input("Entrez une phrase ou un texte : ")
mot_cherche = input("Entrez le mot à rechercher : ")

taille_T = 0
for caractere in T:
    taille_T += 1

print(f"1. Taille du texte : {taille_T}")

voyelles = "aeiouyAEIOUY"
nb_voyelles = 0

for caractere in T:
    if caractere in voyelles:
        nb_voyelles += 1

if taille_T > 0:
    pourcentage = (nb_voyelles / taille_T) * 100
else:
    pourcentage = 0

print(f"2. Pourcentage de voyelles : {pourcentage:.2f}%")

taille_mot = 0
for caractere in mot_cherche:
    taille_mot += 1

premiere_position = -1
nb_occurrences = 0


if taille_mot > 0 and taille_mot <= taille_T:
    for i in range(taille_T - taille_mot + 1):
        correspondance = True
        for j in range(taille_mot):
            if T[i + j] != mot_cherche[j]:
                correspondance = False
                break

        if correspondance:
            nb_occurrences += 1
            if premiere_position == -1:
                premiere_position = i

if premiere_position != -1:
    print(f"3. Le mot '{mot_cherche}' existe et commence à l'indice : {premiere_position}")
else:
    print(f"3. Le mot '{mot_cherche} n'est pas présent.")

print(f"4. Nombre d'occurrences de '{mot_cherche}' : {nb_occurrences}")

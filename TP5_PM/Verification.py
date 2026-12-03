import os
import datetime

fichier1 = input("entrer le nom du fichier1 a verifier :")
test1 = os.path.isfile(fichier1)
fichier2 = input("entrer le nom du fichier2 a verifier :")
test2 = os.path.isfile(fichier2)

if test1:
    time1 = os.path.getmtime(fichier1)
    time1 = datetime.datetime.fromtimestamp(time1)
    taille1 = os.path.getsize(fichier1)
    print(f'le fichier {fichier1} existe et il a etait cree a {time1} et il fait {taille1} octets')
else:
    print(f"le fichier {fichier1} n'existe pas")

if test2:
    time2 = os.path.getmtime(fichier2)
    time2 = datetime.datetime.fromtimestamp(time2)
    taille2 = os.path.getsize(fichier2)
    print(f'le fichier {fichier2} existe et il a etait cree a {time2} et il fait {taille2} octets')
else:
    print(f"le fichier {fichier1} n'existe pas")

if test1 and test2:
    if time1 > time2:
        print(f"Le fichier {fichier1} est plus récent que {fichier2}.")
    elif time2 > time1:
        print(f"Le fichier {fichier2} est plus récent que {fichier1}.")
    else:
        print(f"les fichiers {fichier1} et {fichier2} on la meme date de derniére modifications")

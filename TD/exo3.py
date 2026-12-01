liste = ['a', 450, 3.14, True, "Hello World!"]
#         1    2     3    4           5
#        -5   -4    -3   -2          -1
print(liste)
print(liste[3])
print(liste[-2])
#print(liste[-6]) <----- erreur

liste[3] = False
print(liste[3])
i = liste.index(450)
print(i)
#i = liste.index(200)  <--- erreur car pas dans la liste
#print(i)

if 200 in liste:
    print('Dans la liste')
else :
    print('Non dans la liste')

if 200 not in liste:
    print('Non dans la liste')
else :
    print('Dans la liste')

print(f'Longueur : {len(liste)}')

liste2 = [1, 4, 6, 3, 1, 9, 4, 3, 1]
print(f'Nb de 1 : {liste2.count(1)}')
print(f'Nb de 4 : {liste2.count(4)}')
print(f'Nb de 2 : {liste2.count(2)}')

liste3 = [10, 20, 30]
print(liste3)
liste.append(40)
print(liste3)
liste.extend([50, 60])
print(liste3)
liste.insert(2, 25)
print(liste)

liste4 = [10, 20, 30, 40, 50, 60]
print(liste4)
liste4.remove(20)
print(liste4)
el_sup = liste4.pop(3)
print(el_sup)
print(liste4)

liste4.clear()
print(liste4)
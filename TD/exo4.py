# #dico = {'cle1': 10, 'cle2': 20}
# #val = dico['cle2']
# #dico['cle1'] = 99
# #val = dico['cle3'] # Erreur
# #dico['cle3'] = 30
#
# #del dico['cle2']
# #val_sup = dico.pop('cle1')
#
# dico = {'cle1': 10, 'cle2': 20, 'cle3': 30}
# # clés :
# for cle in dico.keys():
#     print(cle)
#
# #Valeurs :
# for val in dico.values():
#     print(val)
#
# #Clés + Valeurs :
# for cle, val in dico.items():
#     print(f"la cle : {cle} a pour valeur : {val}")
#
# #Enumération :
# for i, (cle, val) in enumerate(dico.items()):
#     print(f"la cle numero {i} : {cle} a pour valeur : {val}")
#
# if 'cpt' not in dico :
#     dico['cpt'] = 0
# dico['cpt'] += 1

dico = {}
print(dico)
dico['cpt'] = dico.get('cpt', 0) + 1
print(dico)
dico['cpt'] = dico.get('cpt', 0) + 1
print(dico)
dico['cpt'] = dico.get('cpt', 0) + 1
print(dico)
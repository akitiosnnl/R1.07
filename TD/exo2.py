equipement = "SW_01"
debit = 987.654321
nb_paquet = 123456789
taux_perte = 0.0369258

print(f'Equipement: {equipement}')
print(f'Debit: {debit:.2f}')
print(f'Taux de perte: {taux_perte:.2%}')
print(f'Nb Paquets: {nb_paquet}')
print(f'Nb Paquets: {nb_paquet:,}')
print(f'Nb Paquets: {nb_paquet:_}')
print(f'Nb Paquets: {nb_paquet:>20}*')
print(f'Nb Paquets: {nb_paquet:^20}*')
print(f'Nb Paquets: {nb_paquet:<20}*')
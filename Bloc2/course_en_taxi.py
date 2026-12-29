prix_compte = float(input('Prix au compteur : '))
print(type(prix_compte))
heur = float(input('Heure (0 à 23) : '))
if heur<0 or heur>23 :
    print('erreur,heur entre 00h et 23h')
elif prix_compte <0 :
    print('erreur,prix dois > 0')
elif heur<6 or heur>20:
    prix_compte*=1.5
    print(f'À payer : {prix_compte:.2f} DH')
else:
    print(f'À payer : {prix_compte:.2f} DH')
 
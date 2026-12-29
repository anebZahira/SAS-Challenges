
montant = int(input(" Monnaie à rendre : "))
list_money = [50,20,10,5,2,1]
rest = 0
for i in list_money:
    rest = montant // i
    montant -= rest * i
    if i >=20:
        print(f"Billets de {i} : {rest}")
    else :
        print(f"Pièces de {i} : {rest}")
    


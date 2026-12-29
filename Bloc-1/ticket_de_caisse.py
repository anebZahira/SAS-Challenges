""" Article : Cahier
Prix : 12.5
Quantité : 3
Remise en % : 10
3 x Cahier
Total   : 37.50 DH
Remise  : 3.75 DH 
À payer : 33.75 DH
"""
article = input("Article : ")
price = float(input("Prix : "))
quatity = int(input("Quantité :  "))
remise = float(input("Remise en % : "))
total = price * quatity
remise_donne = total * (remise/100)
total_paye = total -  remise_donne
print(f"{quatity} x {article}")
print(f"Total  : {total:.2f} DH")
print(f"Remise : {remise_donne:.2f} DH")
print(f"À payer :{total_paye:.2f}")

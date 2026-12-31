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

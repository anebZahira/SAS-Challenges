def calcul_total(prix, remise=0, frais=5):
    if remise != 0:
        prix = prix + (1-remise/100)
    if frais != 0:
        prix = prix +5
    return f"{prix:.2f}"
        
print(calcul_total(100))

#2eme methode

def calcul_total(prix, remise=0, frais=5):
    prix_remise = prix * (1-remise/100)
    return prix_remise + frais
print(calcul_total(100,remise=10))
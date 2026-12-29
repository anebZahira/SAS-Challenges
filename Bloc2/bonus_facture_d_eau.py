volume = float(input('donner le Volume en m³ : '))
while volume < 0 :
    print("volume est negatif")
    volume = float(input('donner un nombre positif'))
if volume<=6:
    prix_paye = volume * 2
    print(f"A payer : {prix_paye:.2f} DH")
elif volume<=20:
    second_M = volume - 6
    first_M = volume - second_M
    prix_paye = second_M *5   + first_M * 2  
    print(f"A payer : {prix_paye:.2f} DH")
else:
    rest_from_6M = volume - 6
    rest_from_14M = rest_from_6M - 14
    #6*2 + 14*5 = 82
    prix_paye =  rest_from_14M * 8 + 82
    print(f"A payer : {prix_paye:.2f} DH")
    


num1= float(input('donner le 1er nombre: '))
num2= float(input('donner le 2eme nombre: '))
num3= float(input('donner le 3eme nombre: '))
if num1 == 0 or num2 ==0 or num3 ==0:
    print('Produit nul')
else:
    negative_sign=0
    if num1<0:
        negative_sign +=1
    if num2<0:
        negative_sign +=1
    if num3<0:
        negative_sign +=1
    if negative_sign%2 == 0:
        print('Produit positif')
    else:
        print('Produit negatif')


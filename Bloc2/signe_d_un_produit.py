num1= float(input('donner le 1er nombre: '))
num2= float(input('donner le 2eme nombre: '))
if num1 == 0 or num2 ==0:
    print('Produit nul')
elif (num1 <0 and num2 >0) or (num1>0 and num2<0):
    print('Produit négatif')
else:
    print('Produit positif')
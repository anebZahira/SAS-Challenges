""" 
On les fait ensemble pendant le bloc. Tu peux aussi les faire seul, dans un fichier essais.py.

1.Demande un nombre et dis s’il est pair ou impair, avec %. Essaie 0, 7 et -4.
2.Reprends le premier exemple avec 17, 18 et 19. Prévois la réponse avant de lancer.
3.Écris le test note >= 10 avant le test note >= 14. Que donne 16 ? Pourquoi ?
4.Écris la condition « la note est entre 0 et 20 », puis la condition contraire. """

#exercice1 :nombre pair/impaire
number = input("donnee un nombre : ")
if int(number)%2 == 0:
    print(f'{number} est pair')
else:
    print(f'{number } est impair')

#exercice 2: 
age_list =[17,18,19]
for age in age_list:
    if age >= 18:
        print("majeur")
    else:
        print("mineur")
"""
output:
mineur
majeur
majeur 
 """
note = 16
""" if note >= 14:
    print("bien") """
if note >= 10:
    print("passable")
else:
    print("non admis")
""" 
=> passaple parceque  16 > 10 (la 1er condition est note>=10)
 """
print(note>0 and note<20)
print(note<0 or note>20 )
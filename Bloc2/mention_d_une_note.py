#1er methode
dict_notes={
            16:'Très bien',
            14:'Bien',
            12:'Assez bein',
            10 :'Passable',
            0:'Non admis' }


note = float(input('Note sur 20 : '))
while note<0 or note>20:
    note=float(input('entrer une note entre 0 et 20 : '))


for x in sorted(dict_notes.keys(),reverse=True):
    if note >= x:
        print(dict_notes[x])
        break

#2eme methode
""" if note>=0 and note<=20:
    if note >=16:
        print('Très bien')
        
    elif note>=14:
        print('Bein')
        
    elif note >= 13:
        print('Assez bein')
        
    elif note >= 10:
        print('Passable')
        
    else:
        print('Non admis')
else:
    print('Note invalide') """
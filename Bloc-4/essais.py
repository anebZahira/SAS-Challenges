def montion(note):
    dict_notes={
            16:'Très bien',
            14:'Bien',
            12:'Assez bein',
            10 :'Passable',
            0:'Non admis' }
    if note < 0 or note > 20:
        return False
    else:
        for i in sorted(dict_notes.keys(),reverse=True):
            if note>= i:
                return dict_notes[i]
print(montion(-8))

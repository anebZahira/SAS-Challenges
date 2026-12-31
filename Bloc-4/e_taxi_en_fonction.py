def prix_course(compteur, heure):
    
    if heure > 6 and heure<20:
        return compteur
    else :
        return compteur * 1.5

print(prix_course(10,19))
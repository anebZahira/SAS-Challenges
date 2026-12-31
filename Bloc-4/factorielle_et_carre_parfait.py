def factorielle(n):
    if n == 0:
        return 1
    else :
        return factorielle(n-1) * n
    
print(factorielle(5))


""" def fact(n):
    
    if n == 0:
        return 1
    else:
        #for i in range(n,1,-1):
        fact = 1
        for i in range(1,n+1):
            
            fact=fact*i
            
        return fact       
print(fact(5))
 """

def est_carre_parfait(nombre):
    for i in range(1,nombre+1):
        if i*i ==nombre :
            return True
    
    return False
print(est_carre_parfait(50))



  


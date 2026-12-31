import math
def is_premier(n):
    divise_list =[n]
    #if len of list >2 donc  nombre n'est pas premier
    if n<2:
        return False
    for i in range(1,n):
        if n%i ==0:
            divise_list.append(i)
            #print(divise_list)
            if len(divise_list)>2:
                return False
    
    return True

#for big numbers using racine checking from 1 -> sqrt(n)
def is_it_premier(n):
    if n<2:
        return False
    m = math.isqrt(n)
    for i in range(2,m+1):
        if n % i == 0:
            return False
    return True
print(is_it_premier(1000000007))
print(is_it_premier(2))


      

print(is_premier(1000005))
print('------------------------') 

def compter_premiers(limite):
    count=0
    for i in range(1,limite):
        if  is_premier(i):
            count+=1
    return count
    

print(compter_premiers(100))
    

            
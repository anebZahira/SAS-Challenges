h = int(input('enter un hauteur : '))
star =1

for i in range(1,h+1):
    print("{:^{}}".format("*" * star,h+h) )#    space(h-1) * space(h-1) ;h-- 
    star =star+2
    

    



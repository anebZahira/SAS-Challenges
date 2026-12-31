n = int(input('enter un nombre : '))
print('depart :', n)
count=0
maxumum = [n]
while n != 1:
    count+=1
    if n %2 == 0:
        n = n // 2
        print(n)
        #continue
    else:
        n = n*3 +1
        print(n)
        #continue
    maxumum.append(n)
print(maxumum)
print(f'steps : {count},max : {max(maxumum)}')

print('--------recursive---------')
def syracuse(n):
    if n == 1 :
        return [1]
    if n%2 == 0:
        return [n] + syracuse(n//2)
    else:
        return [n] + syracuse(n*3 +1)
print(syracuse(6))





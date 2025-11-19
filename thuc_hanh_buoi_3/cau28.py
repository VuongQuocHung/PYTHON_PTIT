
def doben(n):
    if n < 10: return 0
    else:
        tich = 1
        for i in str(n):
            tich *= int(i)
        return doben(tich) + 1
   
for _ in range(int(input())):
    print(doben(int(input())))
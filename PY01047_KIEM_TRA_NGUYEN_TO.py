import math

t = int(input())

def isPrime(n):
    if n < 2 : return False
    if n < 4: return False
    if n % 2 == 0 or n % 3 == 0: return False
    sqr = int(math.sqrt(n))
    for i in range(5, sqr + 1, 6):
        if n % i == 0 or n % (i + 2) == 0: return False
    return True

def check(s):
    l = int(len(s))
    if l <= 3 : return False
    x = s[l-4:l]
    n = int(x)
    return isPrime(n)
    
while t > 0 :
    s = input()
    if check(s) : print("YES")
    else: print("NO")
    t -= 1
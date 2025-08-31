import math

def isPrime(n):
    if n < 2: return False
    if n % 2 == 0 or n % 3 == 0: return False
    sqr = int(math.sqrt(n))
    for i in range(5, sqr + 1, 6):
        if n % i == 0 or n % (i + 2) == 0: return False
    return True

def check(n):
    tcs = 0
    for i in range(len(n)):
        if i % 2 == 0 and int(n[i]) % 2 == 1: return False
        elif i % 2 == 1 and int(n[i]) % 2 == 0: return False
        tcs += int(n[i])
    
    return isPrime(tcs)

for _ in range(int(input())):
    n = input()
    if check(n):
        print("YES")
    else:
        print("NO")
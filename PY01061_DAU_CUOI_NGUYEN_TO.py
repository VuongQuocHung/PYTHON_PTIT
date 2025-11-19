import math


def isPrime(n):
    if n < 2: return False
    if n % 2 == 0 or n % 3 == 0: return False
    sqr = int(math.sqrt(n))
    for i in range(5, sqr + 1, 6):
        if n % i == 0 or n % (i + 2) == 0: return False
    return True

def check(n):
    l = len(n)
    dau = n[0:3]
    cuoi = n[l - 3: l]
    return isPrime(int(dau)) and isPrime(int(cuoi))

for _ in range(int(input())):
    n = input()
    if check(n): print("YES")
    else: print("NO")

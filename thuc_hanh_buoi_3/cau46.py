import math


def isPrime(n):
    if n < 2 : return False
    if n < 4: return True
    if n % 2 == 0 or n % 3 == 0: return False
    sqr = int(math.sqrt(n))
    for i in range(5, sqr + 1, 6):
        if n % i == 0 or n % (i + 2) == 0: return False
    return True

n = int(input())
sqr = int(math.sqrt(n))

if sqr * sqr == n and isPrime(sqr): print("YES")
else: print("NO")
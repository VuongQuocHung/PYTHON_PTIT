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
    if l <= 3: return False
    m = n[l-4 : l]
    num = int(m)
    return isPrime(num)

for _ in range(int(input())):
    n = input()
    if check(n): print("YES")
    else: print("NO")
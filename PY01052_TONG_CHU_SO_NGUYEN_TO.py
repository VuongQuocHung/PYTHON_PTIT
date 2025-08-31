import math


t = int(input())

def isPrime(n):
    if n < 2: return False
    if n % 2 == 0 or n % 3 == 0: return False
    sqr = int(math.sqrt(n))
    for i in range(5, sqr + 1, 6):
        if n % i == 0 or n % (i + 2) == 0: return False
    return True

def sumDigit(s):
    ans = 0
    for i in s: ans += int(i)
    return ans

def check(s):
    return isPrime(sumDigit(s))

while t > 0 :
    s = input()
    if check(s): print("YES")
    else: print("NO")
    t -= 1
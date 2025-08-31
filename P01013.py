import math

t = int(input())

def tongcs(n) :
    ans = 0
    while(n > 0) :
        ans += n % 10
        n //= 10 
    return ans

def isPrime(n) :
    if n == 2 or n == 3: return True
    if n < 2 or n % 2 == 0 or n % 3 == 0: return False
    sqr = int(math.sqrt(n)) + 1
    for i in range(5, sqr, 6) :
        if n % i == 0 or n % (i + 2) == 0: return False
    return True

while t > 0 :
    s = input().split()
    a = int(s[0])
    b = int(s[1])
    n = math.gcd(a, b)
    if(isPrime(tongcs(n))) : print("YES")
    else: print("NO")
    t -= 1

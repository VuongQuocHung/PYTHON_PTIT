import math


t = int(input())

def isPrime(n):
    if n < 2: return False
    if n % 2 == 0 or n % 3 == 0: return False
    sqr = int(math.sqrt(n))
    for i in range(5, sqr + 1, 6):
        if n % i == 0 or n % (i+ 2) == 0: return False
    return True

def check(s):
    l = int(len(s))
    if isPrime(l) == False: return False
    cnt1 = 0
    cnt2 = 0
    for i in s:
        if i == '2' or i == '3' or i == '5' or i == '7': cnt1 += 1
        else: cnt2 += 1
    return cnt1 > cnt2

while t > 0 :
    s = input()
    if check(s): print("YES")
    else: print("NO")
    t -= 1
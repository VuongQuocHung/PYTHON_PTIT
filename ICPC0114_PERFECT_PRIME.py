
import math

def isPrime(n):
    if n < 2: return False
    if n % 2 == 0 or n % 3 == 0: return False
    sqr = int(math.sqrt(n))
    for i in range(5, sqr + 1, 6):
        if n % i == 0 or n % (i + 2) == 0: return False
    return True

def check(n):
    tcs=0
    for i in n:
        if i not in ('2', '3', '5', '7'): return False
        tcs += int(i)
    return isPrime(tcs)

if __name__=="__main__":
    t=int(input())
    for _ in range(t):
        n = input()
        if isPrime(int(n)) and isPrime(int(n[::-1])) and check(n):
            print("Yes")
        else:
            print("No")






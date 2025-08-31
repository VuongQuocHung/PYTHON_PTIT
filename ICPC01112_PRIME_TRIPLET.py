
import math

N = 1000005
isPrime = [1] * N
primes = []
def sangto():
    isPrime[0] = isPrime[1] = 0
    
    for i in range(2, int(math.sqrt(N) + 1)):
        if isPrime[i] == 1:
            for j in range(i * i, N, i): isPrime[j] = 0

    for i in range(2, N):
         if isPrime[i]: primes.append(i)

sangto()
    
for _ in range(int(input())):
    n = int(input())
    cnt = 0
    for i in range(2, n - 5):
        if isPrime[i] and isPrime[i + 2] and isPrime[i + 6]: 
            cnt += 1
        if isPrime[i] and isPrime[i + 4] and isPrime[i + 6]:
            cnt += 1
    print(cnt)
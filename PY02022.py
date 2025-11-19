import math


n = int(input())
a = list(map(int, input().split()))
N = 1000005
isPrime = [1] * N
primes = []
def sang():
    isPrime[0] = isPrime[1] = 0
    for i in range(2, int(math.sqrt(N) + 1)):
        if isPrime[i] == 1:
            for j in range(i * i, N, i): isPrime[j] = 0
    for i in range(2, N):
        if isPrime[i]: primes.append(i)

sang()

f = [0] * 1000005

for i in a:
    if isPrime[i]:
        f[i] += 1

for i in a :
    if isPrime[i]:
        print(i, f[i])
        isPrime[i] = 0
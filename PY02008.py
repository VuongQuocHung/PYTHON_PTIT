import math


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
n, x = map(int, input().split())
cnt = 0
while cnt <= n:
    print(x, end = ' ')
    x += primes[cnt]
    cnt += 1
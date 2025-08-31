
from math import sqrt

N = 10005
isPrime, primes = [1] * N, []
isPrime[0] = isPrime[1] = 0

for i in range(2, int(sqrt(N) + 1)):
    if isPrime[i]:
        for j in range(i, N, i): isPrime[j] = 0;
for i in range(N):
    if isPrime[i]: primes.append(i);

n, a = int(input()), list(map(int, input().split()))

res = 0
for i in a:
    m = primes[-1]
    for j in primes: 
        m = min(m, abs(i - j))
    res = max(res, m)
print(res)


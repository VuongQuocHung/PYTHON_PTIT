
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
n, m = map(int, input().split())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))

for i in range(n):
    for j in range(m):
        if isPrime[a[i][j]]:
            a[i][j] = 1
        else:
            a[i][j] = 0
        print(a[i][j], end = ' ')
    print()
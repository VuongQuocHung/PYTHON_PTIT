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
for _ in range(int(input())):
    n = int(input())
    used = {}
    for i in range(13, n):
        num = int(str(i)[::-1])
        if isPrime[i] == 0 or isPrime[num] == 0 or num >= n or num in used or i == num:
            continue
        print(i, num, end = ' ')
        used[num] = used[i] = 1
    print()
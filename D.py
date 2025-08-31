import math


for _ in range(int(input())):
    n = int(input())
    sum = 0
    k = int(math.log(n, 2)) + 1
    s = 2**k - 1
    sum = n * (n + 1)//2 - 2 * s
    print(sum)
import math


for _ in range(int(input())):
    n = int(input())
    k1 = int(math.log(n, 2))
    k2 = int(math.log(n/3, 2))
    print(max(2**k1, 3 * 2**k2))
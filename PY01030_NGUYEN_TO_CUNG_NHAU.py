import math

s = input().split()
n = int(s[0])
k = int(s[1])

cnt = 0
for i in range(10 ** (k - 1), 10 ** k):
    if math.gcd(n, i) == 1: 
        print(i, end = ' ')
        cnt += 1
        if(cnt == 10):
            print()
            cnt = 0
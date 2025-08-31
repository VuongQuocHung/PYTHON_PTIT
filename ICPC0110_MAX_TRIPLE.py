import sys

t = int(sys.stdin.readline())

for _ in range(t):
    n = int(sys.stdin.readline())
    a = map(int, sys.stdin.readline().split())
    max1 = max2 = max3 = -10**9
    for i in a:
        if i > max1:
            max3 = max2
            max2 = max1
            max1 = i
        elif i > max2:
            max3 = max2
            max2 = i
        elif i > max3:
            max3 = i
    print(max3 + max2 + max1)
import sys

t = int(sys.stdin.readline())

for _ in range(t):
    n = int(sys.stdin.readline())
    a = map(int, sys.stdin.readline().split())
    min1 = min2 = min3 = 10**8 + 1
    for i in a:
        if i < min1:
            min3 = min2
            min2 = min1
            min1 = i
        elif i < min2:
            min3 = min2
            min2 = i
        elif i < min3:
            min3 = i
    print(min1 + min2 + min3)
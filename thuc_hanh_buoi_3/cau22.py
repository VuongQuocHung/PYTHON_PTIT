from math import log

a, b = map(int, input().split())
if b < a * 1.5: print(1)
elif b == a * 1.5: print(2)
else:
    n = int(log(b/a, 1.5)) + 1
    print(n)
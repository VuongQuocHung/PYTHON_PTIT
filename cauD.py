mod = 10**9+7
n = int(input())
if n == 0:
    print(0)
elif n == 1:
    print(1)
else:
    f1, f2 = 0, 1
    f3 = 0
    for _ in range(2, n + 1):
        f3 = (f1 + f2) % mod
        f1 = f2
        f2 = f3
    print(f3)

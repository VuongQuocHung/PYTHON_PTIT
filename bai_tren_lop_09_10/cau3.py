n, q = map(int, input().split())
a = list(map(int, input().split()))
f = [0] * (n + 5)
for i in range(n):
    f[i + 1] = f[i] + a[i]

for _ in range(q):
    l, r = map(int, input().split())
    print(f[r] - f[l - 1])
         
n = int(input())
f = [0] * 100005
a = list(map(int, input().split()))
d = {}
for i in range(n):
    f[i + 1] = f[i] + a[i]
    d[a[i]] = i

for _ in range(int(input())):
    u, v = map(int, input().split())
    l = d[u]
    r = d[v]
    print(f[r + 1] - f[l])
n, m, k = map(int, input().split())
a = []
for i in range(n):
    a.append(list(map(int, input().split())))
b = []
for i in range(k):
    b.append(list(map(int, input().split())))

c = [[0] * (m - k + 1) for _ in range(n - k + 1)]

for i in range(n - k + 1):
    for j in range(m - k + 1):
        total = 0
        for u in range(k):
            for v in range(k):
                total += a[i + u][j + v] * b[u][v]
        c[i][j] = total

for i in range(n - k + 1):
    for j in range(m - k + 1):
        print(c[i][j], end = ' ')
    print()
for _ in range(int(input())):
    a = []
    n, m = list(map(int, input().split()))
    for _ in range(n):
        arr = list(map(int, input().split()))
        a.append(arr)
    f = [[0]*m for i in range(n)]
    for i in range(n):
        for j in range(m):
            if i == 0 and j == 0:
                f[i][j] = a[i][j]
            elif i == 0:
                f[i][j] = f[i][j - 1] +  abs(a[i][j] - a[i][j - 1])
            elif j == 0:
                f[i][j] = f[i - 1][j] +  abs(a[i][j] - a[i - 1][j])
            else:
                f[i][j] = min(f[i - 1][j] + abs(a[i][j] - a[i - 1][j]), f[i][j - 1] + abs(a[i][j] - a[i][j - 1]), f[i - 1][j - 1] + abs(a[i][j] - a[i - 1][j - 1]))
    if f[n - 1][m - 1] : print(f[n - 1][m - 1])
    else: print(-1)
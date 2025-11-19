t = int(input())
for _ in range(t):
    a = list(map(int, input().split()))
    n = a[0]
    cnt = 0
    for i in range(1, n + 1):
        if a[i] % 2 == 0: cnt += 1
    print(cnt, n - cnt)
for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    f = [0] * 1000006
    max_freq = -1
    for i in a:
        f[i] += 1
        max_freq = max(f[i], max_freq)
    if max_freq <= n/2:
        print("NO")
    else:
        ans = 1000006
        for i in a:
            if f[i] == max_freq: ans = min(i, ans)
        print(ans)

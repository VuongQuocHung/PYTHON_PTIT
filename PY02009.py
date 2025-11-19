for _ in range(int(input())):
    n = int(input())
    dd = [0] * 1005
    max_cnt = -1
    ans = 0
    for _ in range(n):
        x = int(input())
        dd[x] += 1
        if dd[x] > max_cnt:
            ans = x
            max_cnt = dd[x]
        elif dd[x] == max_cnt and x < ans:
            ans = x
    print(ans)
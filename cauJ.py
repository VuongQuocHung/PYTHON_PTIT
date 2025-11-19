def solve(n, k, a):
    l = 0
    cur = 0
    ans = 0
    for r in range(n):
        cur += a[r]
        while cur > k and l <= r:
            cur -= a[l]
            l += 1
        ans = max(ans, r - l + 1)
    return ans

n, k = map(int, input().split())
a = list(map(int, input().split()))
print(solve(n, k, a))

import bisect

n, k = map(int, input().split())
mp = {}
arr = []
for _ in range(n):
    ai, bi = map(int, input().split())
    mp[ai] = mp.get(ai, 0) + bi
    arr.append(ai)

# lấy danh sách GPA duy nhất
arr = sorted(mp.keys())

f = [0] * (len(arr) + 1)
for i in range(1, len(arr) + 1):
    f[i] = f[i - 1] + mp[arr[i - 1]]

ans = 0
for i in range(len(arr)):
    pos = bisect.bisect_left(arr, arr[i] + k)
    total = f[pos] - f[i]
    ans = max(ans, total)

print(ans)

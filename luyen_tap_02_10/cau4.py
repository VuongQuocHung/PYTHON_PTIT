def check(x, sx):
    tcs = 0
    s = str(x)
    for ch in s: tcs += int(ch)
    return tcs == sx

arr = []
a, b, c = map(int, input().split())
for sx in range(0, 82):
    x = (sx ** a) * b + c
    if x < 0 or x > 10**9: continue
    if check(x, sx): arr.append(x)

print(len(arr))
arr.sort()
for i in arr: print(i, end = ' ')

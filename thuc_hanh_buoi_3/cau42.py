def check(x, sx):
    tongcs = 0
    for i in str(x):
        tongcs += int(i)
    return tongcs == sx

arr = []
a, b, c = map(int, input().split())

for sx in range(0, 82):
    x = (sx ** a) * b + c
    if x  < 0 or x > 10**9: break
    if check(x, sx): arr.append(x)

arr.sort()
print(len(arr))
for i in arr:
    print(i, end = ' ')

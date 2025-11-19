import math

a, b = map(int, input().split())
ans = 0
if b/a < 1.5:
    ans = 1
else: 
    ans = int(math.log(b/a, 1.5)) + 1
print(ans)
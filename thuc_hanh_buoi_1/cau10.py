from math import comb

n = int(input())
a = list(map(int, input().split()))
m1 = m2 = m3 = 10**18
c1 = c2 = c3 = 0
for i in a:
    if i < m1:
        m3, c3 = m2, c2
        m2, c2 = m1, c1
        m1, c1 = i, 1
    elif i == m1:
        c1 += 1
    elif i < m2:
        m3, c3 = m2, c2
        m2, c2 = i, 1
    elif i == m2:
        c2 += 1
    elif i < m3:
        m3, c3 = i, 1
    elif i == m3:
        c3 += 1

ans = 0
if c1 >= 3:
    ans = comb(c1, 3)
elif c1 == 2:
    ans = comb(c1, 2) * c2
else:
    ans = c1 * c2 * c3
print(ans)

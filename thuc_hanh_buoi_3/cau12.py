m, n = map(int, input().split())
a = b = c = d = 0
if n % 2 != 0:
    a = m * (n//2) + m//2
else:
    b = m * (n//2)

if m % 2 != 0:
    c = n * (m//2) + n//2
else:
    d = n * (m//2)

print(max({a, b, c, d}))
n = int(input())
l = 1
if n % 2 == 0: r = n - 1
else: r = n
cnt = (r - l)//2 + 1

print((l + r) * cnt // 2)
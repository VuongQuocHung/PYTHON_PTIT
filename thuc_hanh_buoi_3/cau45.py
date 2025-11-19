n = int(input())
se = set()
for i in range(n):
    x = int(input())
    se.add(x)

for i in range(1, 10**7 + 1):
    if i not in se:
        print(i)
        break
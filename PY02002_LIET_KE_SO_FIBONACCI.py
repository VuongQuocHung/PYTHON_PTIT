
f = [0] * 100

f[1] = f[2] = 1

for i in range(3, 93): f[i] = f[i - 1] + f[i - 2]

for _ in range(int(input())):
    l, r = list(map(int, input().split()))
    for j in range(l, r + 1):
        print(f[j], end = ' ')
    print()

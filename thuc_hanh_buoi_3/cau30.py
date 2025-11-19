f = [0] * (10**6 + 5)
f[0] = 0
f[1] = 1
n = int(input())
for i in range(2, n + 1):
    f[i] = f[i - 1] + f[i - 2]
    f[i] %= 1000000007

print(f[n])
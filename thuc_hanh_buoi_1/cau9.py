f = [0] * 100005
n = int(input())
dict = {}
ip = list(map(int, input().split()))
a = [0]
for i in range(n):
    a.append(ip[i])
    dict[ip[i]] = i + 1
for i in range(1, n + 1):
    f[i] = f[i - 1] + a[i]
    
for _ in range(int(input())):
    l, r = map(int, input().split())
    print(f[dict[r]] - f[dict[l] - 1])
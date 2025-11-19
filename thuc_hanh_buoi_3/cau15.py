n = int(input())
a = list(map(int, input().split()))
a.sort()
cnt = 3
for i in range(3, len(a)):
    if a[i] == a[2]: cnt += 1

print(cnt * (cnt - 1) * (cnt - 2) // 6)
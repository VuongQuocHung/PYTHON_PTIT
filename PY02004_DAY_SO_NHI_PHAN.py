n = int(input())
lst = list(map(int, input().split()))
cnt = 0
for i in range(1, n):
    if lst[i] != lst[i - 1]: cnt += 1
print(cnt)
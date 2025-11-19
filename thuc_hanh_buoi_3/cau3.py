n = int(input())
cnt = 0
for _ in range(n):
    dem = 0
    arr = list(map(int, input().split()))
    for i in arr:
        if(i == 1): dem+=1
    if(dem >= 2): cnt += 1
print(cnt)



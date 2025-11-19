ans = 0
for _ in range(int(input())):
    a = list(map(int, input().split()))
    cnt = 0
    for i in a:
        if i == 1: cnt += 1
    if cnt >= 2: ans +=1
print(ans)

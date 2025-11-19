n = int(input())
cnt2 = cnt5 = 0
for i in range(1, n + 1):
    x = i
    while(x % 2 == 0):
        cnt2 += 1
        x /= 2
    while(x % 5 == 0):
        cnt5 += 1
        x /= 5

print(min(cnt2, cnt5))
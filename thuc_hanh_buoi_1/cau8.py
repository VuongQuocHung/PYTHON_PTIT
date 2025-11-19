a = []
x = y = 0
for i in range(5):
    hang = list(map(int, input().split()))
    for j in range(5):
        if hang[j] == 1:
            x = i + 1
            y = j + 1
            
ans = abs(x - 3) + abs(y - 3)
print(ans)
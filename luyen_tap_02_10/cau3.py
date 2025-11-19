a = []
for i in range(4):
    a.append(list(input()))

ok = 0
for i in range(3):
    for j in range(3):
        cnt = 0
        for x in range(2):
            for y in range(2):
                if a[i + x][j + y] == '#':
                    cnt += 1
        if cnt != 2: ok = 1

if ok: print("YES")
else: print("NO")
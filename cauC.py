for _ in range(int(input())):
    n = int(input())
    ok = 0
    for y in range(n // 2021 + 1):
        if(n - 2021 * y) % 2020 == 0: 
            ok = 1
            break
    if ok : print("YES")
    else: print("NO")
    
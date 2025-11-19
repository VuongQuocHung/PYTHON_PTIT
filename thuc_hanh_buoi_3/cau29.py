for _ in range(int(input())):
    n = int(input())
    x = n // 2020
    y = n % 2020
    if(x >= y): print("YES")
    else: print("NO")
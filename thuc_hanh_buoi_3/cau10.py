for _ in range(int(input())):
    n, k = map(int, input().split())
    if k >= 63: 
        print(n + 1)
    else: print(min(2 ** k, n + 1))

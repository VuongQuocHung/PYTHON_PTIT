for _ in range(int(input())):
    n, a, b = map(int, input().split())
    if a * 2 <= b:
        print(a * n)
    else:
        m = n//2
        print(m * b + (n - m * 2) * a)
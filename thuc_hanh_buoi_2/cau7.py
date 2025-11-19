for _ in range(int(input())):
    x, b, y = input().split(" ")
    a = int(x)
    c = int(y)
    if b == '>':
        if a < c : print(c - a)
        else: print(8 - (a - c))
    else:
        if a < c : print(8 - (c - a))
        else: print(a - c)
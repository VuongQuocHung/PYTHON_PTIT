for _ in range(int(input())):
    arr = input().split()
    a = int(arr[0])
    b = int(arr[2])
    c = arr[1]
    if c == '>':
        if a < b: print(abs(a - b))
        else: print(8 - abs(a - b))
    else:
        if a < b: print(8 - abs(a - b))
        else: print(abs(a - b))
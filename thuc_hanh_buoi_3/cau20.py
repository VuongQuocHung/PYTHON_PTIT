n = int(input())
a = list(map(int, input().split()))
for i in a:
    if i == 0: print(0, end = ' ')
    elif i == 1: print(4, end = ' ')
    elif i == 2: print(6, end = ' ')
    elif i == 3: print(8, end = ' ')
    elif i == 4: print(9, end = ' ')
    elif i == 5: print(10, end = ' ')


n = int(input())


for i in range(1, n + 1):
    if(i == 1 or i == n):
        for j in range(1, n + 1): print("*", end = '')
    else:
        for j in range(1, n - i + 1): print('',end = ' ')
        print("*")
        for j in range(n - i + 3, n + 1): print('',end = ' ')
    print()
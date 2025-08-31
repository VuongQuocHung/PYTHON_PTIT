n = int(input())
for i in range(1, n + 1):
    # if(i != n):
    #     for j in range(1, n + 1):
    #         if(j == 1 or j == n): print("*", end = '')
    #         else: print('', end = ' ')
    # else:
    #     for j in range(1, n + 1): print("*", end = '')

    if(i == n):
        for j in range(1, n + 1): print("*", end = '')
    else:
        for j in range(1, n + 1):
            if(j == 1 or j == n): print("*", end = '')
            else: print('', end = ' ')
    print()    
            
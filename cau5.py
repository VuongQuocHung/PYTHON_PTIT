n = int(input())
mid = n//2 + 1
for i in range(1, n + 1):
    if i == mid :
        for j in range(1, n + 1): 
            print("*", end = '')
    else:
        for j in range(1, mid + 1): 
            if j == 1 or j == mid: print("*", end = ' ')
    print()
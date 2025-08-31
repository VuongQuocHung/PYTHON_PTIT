n = int(input())

mid = n//2 + 1

for i in range(1, n + 1):
    if i == 1 or i == mid:
        for j in range(1, n + 1): print("*", end = '')
        print()
    else:
        print("*")
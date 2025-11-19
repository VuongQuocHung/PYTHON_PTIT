def nen(n):
    sum = 0
    for i in str(n):
        sum += int(i)
    return sum

for _ in range(int(input())):
    n = int(input())
    cnt = 0
    while n >= 10:
        n = nen(n)
    print(n)
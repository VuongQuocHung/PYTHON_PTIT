def tongcs(n):
    sum = 0
    for i in str(n):
        sum += int(i)
    return sum

for _ in range(int(input())):
    n = int(input())
    while n >= 10:
        n = tongcs(n)
    print(n)
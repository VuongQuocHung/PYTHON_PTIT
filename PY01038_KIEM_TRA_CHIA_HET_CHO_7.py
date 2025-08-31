t = int(input())

def solve(n):
    if(n % 7 == 0): return n
    for i in range(0, 1000):
        s = str(n)
        sum = n + int(s[::-1])
        if sum % 7 == 0 : return sum
        n = sum
    return -1

while t > 0:
    n = int(input())
    print(solve(n))
    t -= 1
    
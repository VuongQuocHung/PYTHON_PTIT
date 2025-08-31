import math

t = int(input())

def solve(n):
    print(1, end = ' ')
    lim =int(math.sqrt(n))
    for i in range(2, lim + 1):
        if(n % i == 0):
            cnt = 0
            while(n % i == 0):
                cnt += 1
                n //= i

            print(f"* {i}^{cnt}", end = ' ')
    if(n > 1) : print(f"* {n}^{1}", end = '')
    print()
    
while t > 0 :
    n = int(input())
    solve(n)
    t -= 1
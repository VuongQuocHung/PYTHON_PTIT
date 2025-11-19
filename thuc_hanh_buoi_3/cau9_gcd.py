from math import gcd

while(1 > 0):
    a, b = map(int, input().split())
    if(a == b and a == 0): break
    if(a < b): print(1)
    else: print(a)
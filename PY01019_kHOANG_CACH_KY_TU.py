import math
t = int(input())

def solve(s1, s2) :
    l = len(s1)
    for i in range(1, l) :
        if abs(ord(s1[i]) - ord(s1[i - 1])) != abs(ord(s2[i]) - ord(s2[i - 1])) : return False
    return True

while t > 0 :
    s1 = input()
    s2 = s1[::-1]
    if(solve(s1, s2)) : print("YES")
    else : print("NO")
    t -= 1
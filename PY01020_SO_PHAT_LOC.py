t = int(input())

def check(s):
    if(len(s) < 2): return False
    if(s[-1] == '6' and s[-2] == '8') : return True
    return False
 
while t > 0 :
    s = input()
    if(check(s)) : print("YES")
    else: print("NO")

    t -= 1
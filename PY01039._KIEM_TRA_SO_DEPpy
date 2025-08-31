t = int(input())

def check(s):
    for i in range(0, len(s)):
       if(i + 2 < len(s) and s[i] != s[i + 2]): return False
       if(i + 1 < len(s) and s[i] == s[i + 1]): return False
    return True

while t > 0 :
    s = input()
    if(check(s)): print("YES")
    else: print("NO")
    t -= 1
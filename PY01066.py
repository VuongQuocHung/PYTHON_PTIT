def check(s):
    l = 1
    r = len(s) - 1
    while(l < r):
        if abs(ord(s[l]) - ord(s[l - 1])) != abs(ord(s[r]) - ord(s[r - 1])): return False
        l += 1
        r -= 1
    return True

for _ in range(int(input())):
    s = input()
    if check(s): print("YES")
    else: print("NO")


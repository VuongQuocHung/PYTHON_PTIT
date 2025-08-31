t = int(input())

def check(s):
    ans = 0
    for i in s : ans += int(i)
    return ans % 3 == 0

while t > 0 :
    s = input()
    if check(s): print("YES")
    else: print("NO")
    t -= 1
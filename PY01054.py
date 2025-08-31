t = int(input())

def check(s):
    ans = 0
    for i in s : ans += int(i)
    return ans % 3 == 0

while t > 0 :
    s = input()
    ans = 1
    for i in s:
        if i  != '0': ans *= int(i)
    print(ans)
    
    t -= 1
t = int(input())

def sumDigit(s):
    ans = 0
    for i in s: ans += int(i)
    return ans

def check(s):
    sum = str(sumDigit(s))
    if len(sum) <= 1: return False
    return sum == sum[::-1]

while t > 0 :
    s = input()
    if check(s): print("YES")
    else: print("NO")
    t -= 1
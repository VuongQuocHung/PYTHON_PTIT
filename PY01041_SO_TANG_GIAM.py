t = int(input())

def check(s):
    if(len(s) < 3): return False
    i = 0
    j = len(s) - 1
    while i < len(s) - 1 and s[i] < s[i + 1]: i += 1
    while j > 0 and s[j] < s[j - 1]: j -= 1
    # print(i, j)
    return i == j

while t > 0 :
    n = input()
    if(check(n)): print("YES")
    else: print("NO")
    t -= 1
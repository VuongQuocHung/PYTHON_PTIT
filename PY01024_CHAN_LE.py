t = int(input())

def check(n):
    tongcs = 0
    for i in range(0, len(n) - 1):
        tongcs += int(n[i])
        if abs(ord(n[i]) - ord(n[i + 1])) != 2: return False
    if (tongcs + int(n[-1])) % 10 != 0 : return False
    return True

while t > 0 :
    n = input()
    if check(n): print("YES")
    else: print("NO")
    t -= 1

t = int(input())

def check(s):
    if int(len(s)) % 2 == 1: return False
    if s != s[::-1]: return False
    for i in s :
        if i == '1' or i == '3' or i == '5' or i == '7' or i == '9': return False
    return True

arr = []
def init():
    for i in range(1, 1000001):
        if check(str(i)): arr.append(i)

init()

while t > 0 :
    n = int(input())
    for i in arr: 
        if i >= n : break
        print(i, end = ' ')
    print()
    t -= 1
    
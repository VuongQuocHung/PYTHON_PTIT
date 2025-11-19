
class number:
    def __init__(self, val):
        self.val = val
        self.tichcs = 1
        while val > 0:
            self.tichcs *= val % 10
            val //= 10

def cmp(a):
    return (a.tichcs, a.val)

for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    l = []
    for i in a:
        l.append(number(i))
    l.sort(key = cmp)
    for i in l:
        print(i.val, end = ' ')
    print()

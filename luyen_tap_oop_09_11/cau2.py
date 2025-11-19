
class cl:
    def __init__(self, ip):
        self.ip = ip
        
n = int(input())
a = []
for i in range(n):
    ip = input()
    a.append(cl(ip))

b = set()
for i in a:
    b.add(i.ip)

for i in range(1, 10000001):
    if str(i) not in b:
        print(i)
        break



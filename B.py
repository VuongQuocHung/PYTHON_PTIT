dict = {}

f = [0] * 100

f[0] = 0
f[1] = 1
dict[0] = dict[1] = 1
for i in range(2, 93): 
    f[i] = f[i - 1] + f[i - 2]
    dict[f[i]] = 1

for _ in range(int(input())):
    n = int(input())
    if n not in dict: print("NO")
    else: print("YES")

import math

line = input().split()
a = int(line[0])
k = int(line[1])
n = int(line[2])
l = (a // k + 1) * k
r = (n // k) * k
cnt = 0
for i in range(l, r + 1, k): 
    print(i - a, end = " ")
    cnt += 1
if cnt == 0 : print(-1)
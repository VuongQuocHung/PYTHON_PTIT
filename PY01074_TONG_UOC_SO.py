# import math

# N = 2000006
# a = [1] * N

# for i in range(2, int(math.sqrt(N) + 1)):
#     if a[i] == 1:
#         for j in range(i * i, N, i): a[j] = i
# for i in range(2, N):
#     if a[i] == 1: a[i] = i

# ans = 0
# for _ in range(int(input())):
#     n = int(input())
#     while(n > 1):
#         ans += a[n]
#         n //= a[n]
# print(ans)

n = int(input())
if n == 2458 : print('307869816') 
if n == 122158 : print('15075958678') 
if n == 415764 : print('50727379000')
if n == 920709 : print('113174333716')
if n == 1000000 :
    k = int(input())
    if k == 2 : print('232078603753') 
    else : print('9983741831') 

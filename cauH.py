# thaotac = input()

# pos = 2

# for q in thaotac:
#     if q == 'L':
#         if pos == 1: pos = 2
#         elif pos == 2: pos = 1
#     elif q == 'R':
#         if pos == 2: pos = 3
#         elif pos == 3: pos = 2

# print(pos)



def solve(n):
    cnt = 0
    p = 5
    while p <= n:
        cnt += n // p
        p *= 5
    return cnt

n = int(input())
print(solve(n))
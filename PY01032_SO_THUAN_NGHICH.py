a, b, m = map(int, input().split())

def check(n, k):
    if n < k : return True
    digits = []
    while n > 0:
        digits.append(n % k)
        n //= k
    return digits == digits[::-1]

cnt = 0
for i in range(a, b + 1):
    limit = min(m, i)
    for k in range(2, limit + 1):
        if check(i, k): 
            cnt += 1
    if m > i :
        cnt += (m - i)

print(cnt)

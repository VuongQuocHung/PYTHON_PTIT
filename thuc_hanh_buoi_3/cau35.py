def solve(n):
    cnt = 0
    p = 5
    while p <= n:
        cnt += n // p
        p *= 5
    return cnt

n = int(input())
print(solve(n))

# Cho một số nguyên n (1 <= n <= 109), hãy in ra số chữ số 0 tận cùng của n giai thừa.
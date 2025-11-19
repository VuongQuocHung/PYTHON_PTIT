# Một dãy số được gọi là đẹp nếu nó là dãy số tăng dần (tức là với mọi i, j mà i < j thì ai  < aj). Cho một dãy số a có n phần tử. Trong mỗi lượt bạn có thể chọn bất kì phần tử nào trong dãy và tăng hoặc giảm nó đi 1 đơn vị. Mục đích là làm cho dãy số trở nên đẹp. Bạn được phép thay đổi các phần tử thành bất kì giá trị nào, kể cả thành âm hoặc bằng 0. Nhiệm vụ của bạn là tìm ra số lượt tối thiểu để biến đổi dãy số đã cho thành dãy đẹp.
# Input
# Dòng đầu tiên chứa số nguyên n – độ dài của dãy số (1 ≤ n ≤ 3000).
# Dòng tiếp theo chứa n số nguyên ai (1 ≤ ai  ≤ 109).

# Output
# Số nguyên duy nhất – đáp án bài toán.

# Ví dụ
# Input
# 2
# 1 10000

# Output
# 0

# Input
# 5
# 1 1 1 2 3

# Output
# 3
# Giải thích test 2: cần tối thiếu 3 lần để biến đổi thành dãy số đẹp -1, 0, 1, 2, 3


# def min_moves_to_beautiful_array(a):
#     n = len(a)
#     vals = sorted(set(a[i] - i for i in range(n)))
#     m = len(vals)

#     dp = [abs(a[0] - (vals[j] + 0)) for j in range(m)]

#     for i in range(1, n):
#         new_dp = [0] * m
#         prefix_min = [0] * m
#         prefix_min[0] = dp[0]
#         for j in range(1, m):
#             prefix_min[j] = min(prefix_min[j - 1], dp[j])
#         for j in range(m):
#             new_dp[j] = prefix_min[j] + abs(a[i] - (vals[j] + i))
#         dp = new_dp

#     return min(dp)

# n = int(input())
# a = list(map(int, input().split()))
# print(min_moves_to_beautiful_array(a))

import sys

def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1:]

    # Biến đổi: c[i] = a[i] - i
    c = [a[i] - i for i in range(n)]
    sorted_vals = sorted(c)

    # Khởi tạo dp cho phần tử đầu tiên
    dp = [abs(c[0] - v) for v in sorted_vals]

    # Duyệt các phần tử còn lại
    for i in range(1, n):
        prefix_min = [0] * n
        prefix_min[0] = dp[0]
        for j in range(1, n):
            prefix_min[j] = min(prefix_min[j-1], dp[j])
        new_dp = [0] * n
        ci = c[i]
        for j in range(n):
            new_dp[j] = prefix_min[j] + abs(ci - sorted_vals[j])
        dp = new_dp

    print(min(dp))

if __name__ == "__main__":
    solve()

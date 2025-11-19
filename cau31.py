def min_moves_to_beautiful_array(a):
    n = len(a)
    vals = sorted(set(a[i] - i for i in range(n)))
    m = len(vals)

    # Khởi tạo dp hàng đầu tiên
    dp = [abs(a[0] - (vals[j] + 0)) for j in range(m)]

    for i in range(1, n):
        new_dp = [0] * m
        prefix_min = [0] * m
        prefix_min[0] = dp[0]
        for j in range(1, m):
            prefix_min[j] = min(prefix_min[j - 1], dp[j])
        for j in range(m):
            new_dp[j] = prefix_min[j] + abs(a[i] - (vals[j] + i))
        dp = new_dp

    return min(dp)

# Đọc input từ bàn phím
n = int(input())
a = list(map(int, input().split()))
print(min_moves_to_beautiful_array(a))

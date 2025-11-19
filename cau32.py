MOD = 10**9 + 9

def min_score(n, m, k):
    times = m // k
    remain = m % k

    # Tính điểm từ các lần nhân đôi
    # Mỗi lần nhân đôi: (1 điểm + điểm hiện tại) * 2
    # Tổng điểm sau times lần: (2^times - 1) * k
    doubled_score = (pow(2, times, MOD) - 1) * k % MOD

    # Cộng thêm các câu đúng còn lại không gây nhân đôi
    total_score = (doubled_score + remain) % MOD
    return total_score


n, m, k = map(int, input().split())
print(min_score(n, m, k))  # In ra điểm số tối thiểu

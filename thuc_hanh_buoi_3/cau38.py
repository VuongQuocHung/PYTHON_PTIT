# Luffy đang tham gia một trò chơi trí tuệ. Trò chơi gồm n câu hỏi. Mỗi câu trả lời đúng người chơi sẽ được thêm 1 điểm. Trò chơi cũng có bộ đếm các câu trả lời đúng liên tiếp. Mỗi khi người chơi trả lời đúng 1 câu, bộ đếm này tăng lên 1. Nếu người chơi trả lời sai, bộ đếm sẽ được đặt lại về 0. Nếu sau câu trả lời, bộ đếm này có giá trị k, nó sẽ được đặt lại và điểm số của người chơi sẽ được nhân đôi. Lưu ý trong trường hợp này, điểm của câu trả lời đúng sẽ được cộng vào điểm của người chơi rồi mới được nhân đôi. Khi bắt đầu trò chơi, điểm của người chơi và bộ đếm được đặt về 0.

# Luffy nhớ rằng cậu đã trả lời đúng m câu hỏi. Nhưng cậu không nhớ trật tự đúng sai các câu hỏi của mình. Cậu đang cố gắng tìm ra điểm số tối thiểu mình có thể đạt được. Các bạn sinh viên PTIT hãy trợ giúp Luffy tìm ra nhé! Kết quả được lấy modulo 1000000009 (109  + 9) .

# Input
# Dòng duy nhất chứa 3 số nguyên n, m và k (2 ≤  k ≤ n ≤ 109; 0 ≤ m ≤ n).

# Output
# Số nguyên duy nhất - điểm tối thiểu của Luffy đạt được trong trò chơi, sau khi lấy modulo cho 1000000009

MOD = 1000000009

def mod_pow(base, exp, mod):
    """Tính (base^exp) % mod bằng lũy thừa nhanh"""
    result = 1
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            result = (result * b) % mod
        b = (b * b) % mod
        e >>= 1
    return result

def min_score(n, m, k):
    # số câu sai
    w = n - m
    # số câu đúng tối đa có thể sắp xếp an toàn (không kích hoạt nhân đôi)
    safe = (k - 1) * (w + 1)

    if m <= safe:
        return m % MOD
    else:
        # số khối k đúng liên tiếp bắt buộc
        x = (m - safe + k - 1) // k
        t = mod_pow(2, x, MOD)
        ans = (2 * k * (t - 1) + (m - x * k)) % MOD
        return ans

# Đọc input
if __name__ == "__main__":
    import sys
    data = sys.stdin.read().strip().split()
    n, m, k = map(int, data)
    print(min_score(n, m, k))



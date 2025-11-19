def solve(n, k, a):
    l = 0
    cur = 0
    ans = 0
    for r in range(n):
        cur += a[r]
        while cur > k and l <= r:
            cur -= a[l]
            l += 1
        ans = max(ans, r - l + 1)
    return ans

n, k = map(int, input().split())
a = list(map(int, input().split()))
print(solve(n, k, a))

# Luffy rất thích đọc truyện của Oda nên cậu rất hay chạy sang nhà bạn của mình để mượn truyện đọc. Nhưng bạn của Luffy có một nguyên tắc là chỉ cho cậu đọc trong nhiều nhất là K phút, và cậu chỉ được đọc các quyển truyện theo thứ tự đã được cho sẵn, dễ hiểu thì nếu Luffy chọn đọc từ quyển thứ i thì cậu sẽ tiếp tục đọc các quyển thứ i+1, i+2,.. cho đến khi hết K phút. Hãy hãy đếm giúp Luffy xem trong K phút thì cậu có thể đọc được nhiều nhất bao nhiêu quyển truyện.
# Input
# Dòng đầu gồm 2 số N và K (1 <= N <= 105, 1 <= K <= 109).
# Tiếp theo n phần tử, phần tử thứ i là thời gian đọc quyển thứ i.
# Output
# Số quyển truyện nhiều nhất Luffy có thể đọc được.


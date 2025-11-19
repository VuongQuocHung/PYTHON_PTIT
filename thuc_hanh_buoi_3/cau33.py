n = int(input())
cnt = 9
sotrang = 0
chuso = 1

while n > chuso * cnt:
    n -= chuso * cnt
    sotrang += cnt
    chuso += 1
    cnt *= 10

sotrang += n// chuso
print(sotrang)

# Bạn Tuấn đang đánh số trang cho một cuốn sách của mình bằng các số tự nhiên liên tiếp bắt đầu từ trang số 1.
# Tuy nhiên, trong lúc đang viết, bút của Tuấn bị hết mực giữa chừng, và Tuấn chỉ nhớ rằng mình đã viết ra đúng N chữ số.
# Bây giờ, Tuấn muốn biết là mình đã đánh số được bao nhiêu trang, các bạn hãy giúp Tuấn nhé!
# Input
# Một dòng duy nhất chứa số nguyên N — số lượng chữ số bạn Tuấn đã viết ra (1 ≤ N ≤ 107).
# Output
# In ra một số nguyên duy nhất là số lượng trang mà Tuấn đã đánh số được.

# Ví dụ
# Input
# 5	5
# Output
# 10	9
# Giải thích

# Test #2: Các chữ số Tuấn đã ghi ra được là: 1 - 2 - 3 - 4 - 5 - 6 - 7 - 8 - 9 - 1 
# → Tuấn đã đánh số được 9 trang (trang số 10 còn thiếu chữ số 0) 
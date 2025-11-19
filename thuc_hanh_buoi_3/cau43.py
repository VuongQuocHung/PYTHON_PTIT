# Trong thời buổi hiện nay, có rất nhiều thanh niên phải làm anh trai mưa. Yasuo cũng vậy, hơn thế nữa cậu có tận 3 cô em gái nuôi. Yasuo hay đi chơi cùng 3 em gái nuôi, mỗi lần đi chơi cậu đều mang một túi kẹo để chia cho các em ăn trên đường đi. Có n cái kẹo trong túi. Cậu muốn chia kẹo cho cả 3 cô nhưng vì ba em gái rất ngốc nên Yasuo muốn dạy cho họ chút toán. Cậu đưa ra quy tắc chia kẹo đơn giản: mỗi em gái nuôi lấy một phần số kẹo trong túi. Nói cách khác, lượng kẹo mà mỗi em nhận được cần phải là ước của n. 

# Tóm lại, để được kẹo, các em gái nuôi ngốc nghếch của Yasuo phải tìm được ba số nguyên dương a1, a2, a3 sao cho n = a1 + a2 + a3 và n chia hết cho cả ba số a1, a2, a3. Vì 3 cô gái không muốn ganh tị nhau nên hãy tìm cách chia sao cho chênh lệch của a1, a2, a3 là nhỏ nhất.
# Hãy giúp 3 cô em gái nuôi của Yasuo giải bài toán này nhé.

# Input
# Dòng đầu tiên chứa một số nguyên t (1 ≤ t ≤ 10) — số lượng bộ test. Sau đó t bộ test sẽ theo sau.
# Mỗi bộ test bao gồm một dòng chứa số nguyên dương n (n ≤ 1018)—  số lượng kẹo Yasuo mang theo.

# Output
# Mỗi test in ra một dòng ba số nguyên dương a1, a2, a3, mỗi số cách nhau bới 1 dấu cách - đáp án của bài toán. Nếu không có cách chia nào thì in ra IMPOSSIBLE.

import sys

def solve_all(lines):
    triples = [(2,3,6), (2,4,4), (3,3,3)]
    it = iter(lines)
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        best = None 
        for a,b,c in triples:
            if n % a == 0 and n % b == 0 and n % c == 0:
                candies = [n//a, n//b, n//c]
                diff = max(candies) - min(candies)
                if best is None or diff < best[0]:
                    best = (diff, candies)
        if best is None:
            out.append("IMPOSSIBLE")
        else:
            candies = sorted(best[1], reverse=True) 
            out.append(f"{candies[0]} {candies[1]} {candies[2]}")
    return "\n".join(out)

if __name__ == "__main__":
    data = sys.stdin.read().strip().split()
    if data:
        print(solve_all(data))
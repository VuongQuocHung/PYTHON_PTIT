import bisect

n, k = map(int, input().split())
mp = {}
arr = []
for _ in range(n):
    ai, bi = map(int, input().split())
    mp[ai] = mp.get(ai, 0) + bi
    arr.append(ai)

arr = sorted(mp.keys())

f = [0] * (len(arr) + 1)
for i in range(1, len(arr) + 1):
    f[i] = f[i - 1] + mp[arr[i - 1]]

ans = 0
for i in range(len(arr)):
    pos = bisect.bisect_left(arr, arr[i] + k)
    total = f[pos] - f[i]
    ans = max(ans, total)

print(ans)

# Để chuẩn bị cho kì thi lập trình ICPC PTIT 2024, câu lạc bộ ITPTIT quyết định mở một cuộc thi giữa các thành viên trong câu lạc bộ. Chủ nhiệm CLB muốn càng nhiều thành viên tham gia càng tốt. Tuy nhiên, một thành viên sẽ cảm thấy kém cỏi và không tham gia, nếu như trong cuộc thi có một người GPA hơn mình ít nhất k điểm. Các bạn hãy giúp chủ nhiệm CLB tìm số lượng thành viên nhiều nhất có thể tham gia.
# Input
# Dòng đầu tiên chứa hai số nguyên N và k (1 ≤ N ≤ 105, 1 ≤ k ≤109).
# N dòng tiếp theo mỗi dòng chứa hai số nguyên mỗi dòng ai, bi (0 ≤ ai, bi ≤ 109) - có bi thành viên GPA là ai.
# Output
# In trên một dòng số thành viên tối đa có thể tham gia cuộc thi.
# Example
# Input
# 4 5
# 80 10
# 1 100
# 120 25
# 80 3
# Output
# 100

 
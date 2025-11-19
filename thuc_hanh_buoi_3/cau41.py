# Cho một mảnh giấy được kẻ những ô vuông trên đó với kích thước 4x4. Một ô vuông được tô màu đen hoặc trắng. Nhiệm vụ của bạn là kiểm tra xem có thể tô nhiều nhất một ô vuông khác để có một hình vuông 2x2 cùng màu đen hoặc trắng được hay không.

# Input
# Bốn dòng gồm bốn kí tự mỗi dòng, với "." – ô vuông màu trắng và  "#" – ô vuông màu đen.
# Output
# In "YES" nếu có thể có một hình vuông 2x2 cùng màu khi tô nhiều nhất một ô vuông khác. Ngược lại, in "NO".

a = []
for i in range(4):
    a.append(list(input()))

ok = 0
for i in range(3):
    for j in range(3):
        cnt = 0
        for x in range(2):
            for y in range(2):
                if a[i + x][j + y] == '#': cnt += 1
        if cnt != 2: ok = 1

if ok: print("YES")
else: print("NO")
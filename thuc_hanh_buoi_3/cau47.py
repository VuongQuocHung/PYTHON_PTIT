def sum_digits(s):
    return str(sum(ord(c) - 48 for c in s))  # nhanh hơn int(c)

s = input().strip()

# Bỏ toàn bộ '0' đầu
s = s.lstrip('0')

# nếu sau khi bỏ 0, chuỗi rỗng => giá trị là 0
if s == "":
    print(0)
    exit()

cnt = 0
while len(s) > 1:
    s = sum_digits(s)
    cnt += 1

print(cnt)

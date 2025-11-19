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
cnt = 0
for _ in range(int(input())):
    s = input()
    if "+" in s : 
        cnt += 1
    else:
        cnt -= 1
print(cnt)
n = int(input().strip())
s = input().strip()
ans = 0
if s[0] == '<':
    cnt = 0
    for ch in s:
        if ch == '<':
            cnt += 1
        else:
            break
    ans += cnt
if s[-1] == '>':
    cnt = 0
    for ch in reversed(s):
        if ch == '>':
            cnt += 1
        else:
            break
    ans += cnt

print(ans)

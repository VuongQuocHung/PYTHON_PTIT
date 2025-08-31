used = {}
f = []

for i in range(60):
    for j in range(38):
        for z in range(26):
            num = 2**i * 3**j * 5**z
            if num not in used:
                used[num] = 1
                f.append(num)
f.sort()

def binSearch(l, r, val):
    while l <= r:
        mid = (l + r)//2
        if f[mid] == val:
            return mid + 1
        elif f[mid] > val:
            r = mid - 1
        else:
            l = mid + 1
    return -1

for _ in range(int(input())):
    n = int(input())
    pos = binSearch(0, len(f) - 1, n)
    if pos != -1: print(pos)
    else: print("Not in sequence")
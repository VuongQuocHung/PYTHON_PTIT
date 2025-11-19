# n = int(input())
# se = sorted(set(map(int, input().split())))
# if len(se) <= 2: print("YES")
# elif len(se) == 3:
#     if se[2] - se[1] == se[1] - se[0]: print("YES")
# else: print("NO")

n = int(input())
a = sorted(set(map(int, input().split())))

if len(a) == 1:
    print("YES")
elif len(a) == 2:
    print("YES")
elif len(a) == 3:
    if a[1] - a[0] == a[2] - a[1]:
        print("YES")
    else:
        print("NO")
else:
    print("NO")

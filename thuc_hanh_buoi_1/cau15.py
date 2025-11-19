n = int(input())
a = list(map(int, input().split()))
for i in a:
    diem = 0
    if i == 0:
        diem = 0
    elif i == 1:
        diem = 4
    elif i == 2:
        diem = 6
    elif i == 3:
        diem = 8
    elif i == 4:
        diem = 9
    else:
        diem = 10 
    print(diem, end = ' ')
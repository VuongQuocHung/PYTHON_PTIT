arr = list(map(float, input().split()))
tong = arr[0] + arr[1] + arr[2]
k = int(arr[3])
if tong > 26.25:
    print("TRUNG TUYEN")
elif tong == 26.25 and k <= 1:
    print("TRUNG TUYEN")
else:
    print("TRUOT")
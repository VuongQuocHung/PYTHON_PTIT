arr = list(map(float, input().split()))
tong = arr[0] + arr[1] + arr[2]
kv = arr[3]
ut = 0
if kv == 1:
    ut = 0.75
elif kv == 2:
    ut = 0.5
if tong >= 22.5:
    ut_moi = (30 - tong)/7.5 * ut
else:
    ut_moi = ut

print("{:.2f}".format(ut_moi))

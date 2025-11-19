x, y, z, k = map(float, input().split())
tong = x + y + z
if(tong > 26.25 or (tong == 26.25 and k <= 1)): 
    print("TRUNG TUYEN")
else:
    print("TRUOT")
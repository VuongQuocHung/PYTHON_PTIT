x, y, z, k = map(float, input().split())
tong = x + y + z
dut = 0
if tong >= 22.5:
    if k == 1:
        dut = (30 - tong)/7.5 * 0.75
    elif k == 2:
        dut = (30 - tong)/7.5 * 0.5
    else:
        dut = 0.00
else:
    if k == 1:
        dut = 0.75
    elif k == 2:
        dut =  0.5
    else:
        dut = 0.00
print(f"{dut:.2f}")
s = input()
thuong = 0
hoa = 0
for c in s :
    if 'a' <= c <= 'z': thuong += 1
    elif 'A' <= c <= 'Z': hoa += 1
if thuong >= hoa: print(s.lower())
else: print(s.upper())
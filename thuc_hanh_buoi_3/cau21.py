n = int(input())
heso = 1.0
if n < 10: heso = 1.5
elif n < 20: heso = 1.3
elif n < 30: heso = 1.1
else: heso = 1.0
print(int(1.2 * 800000 * heso), end = " VND")
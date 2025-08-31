t = int(input())

def convert(s, from_base, to_base):
    if from_base == to_base:
        return s
    dec = int(s, from_base)
    if to_base == 10:
        return str(dec)
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    res = ""
    while dec > 0:
        res = digits[dec % to_base] + res
        dec //= to_base

    if res:
        return str(res)
    else: 
        return "0"


for _ in range(t):
    n = int(input())
    s = input()
    print(convert(s, 2, n))


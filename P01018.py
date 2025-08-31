P = "ABCDEFGHIJKLMNOPQRSTUVWXYZ_."

while True :
    inp = input()
    if(inp[0] == "0"): break
    k, s = inp.split()
    k = int(k)
    ans = ""
    for i in s :
        ans += P[(P.find(i) + k) % 28]
    print(ans[::-1])

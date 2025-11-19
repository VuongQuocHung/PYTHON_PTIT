for _ in range(int(input())):
    s = input()
    if(len(s) > 10): res = s[0] + str(len(s) - 2) + s[-1]
    else: res = s
    print(res)
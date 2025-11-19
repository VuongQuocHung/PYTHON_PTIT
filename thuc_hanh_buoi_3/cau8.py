pa = "ueoai"
for _ in range(int(input())):
    s = input()
    if s.endswith(("s", "ss", "sh", "ch", "z", "x")): 
        s += "es"
    elif s[-2] not in pa and s.endswith("o"): 
        s += "es"
    elif s[-2] not in pa and s.endswith("y"): 
        s = s[:-1] + "ies"
    elif s.endswith("f"):
        s = s[:-1] + "ves"
    elif s.endswith("fe"):
        s = s[:-2] + "ves"
    else:
        s += "s"
    print(s)
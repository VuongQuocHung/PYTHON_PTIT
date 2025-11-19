s = "aeiou"
for _ in range(int(input())):
    v = input()
    if v.endswith(("s", "ss", "sh", "ch", "z", "x")):
        print(v + "es")
    elif v.endswith("y") and len(v) >= 2 and v[-2] not in s:
        print(v[:-1] + "ies")
    elif v[-2] not in s and v.endswith("o"):
        print(v + "es")
    elif v.endswith("f"):
        print(v[:-1] + "ves")
    elif v.endswith("fe"):
        print(v[:-2] + "ves")
    else:
        print(v + "s")

import csv
with open("thisinh.csv", "r") as f:
    t = int(f.readline())

    for i in range(t):
        name = f.readline()
        age = int(f.readline())
        dantoc = f.readline()
        khuvuc = f.readline()
        s = name().strip()
        words = s.split()                      
        normalized_words = [w.capitalize() for w in words] 
        hoten = ' '.join(normalized_words)  
        id = "TS"
        if i < 10: id = id + "0" + i
        else: id += i
        print(id, hoten, end = ' ')
        if 
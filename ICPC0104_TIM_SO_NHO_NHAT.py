import math


t = int(input())

for _ in range(t):
    s = input()
    numbers = []
    tmp = ""
    for ch in s :
        if ch.isdigit(): 
            tmp += ch
        else:
            if tmp != "":
                numbers.append(int(tmp))
                tmp = ""
    if tmp != "":
        numbers.append(int(tmp))
    
    print(min(numbers))
        
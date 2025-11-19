s = input()
x = 2
for i in s:
    if i == 'L':
        if x == 2: x = 1
        elif x == 1: x = 2
    else:
        if x == 3: x = 2
        elif x == 2: x = 3
print(x)

x = y = 0
s = input()
for i in s:
    if i == 'W': 
        x -= 1
    elif i == 'E':
        x += 1
    elif i == 'S':
        y -= 1
    else:
        y += 1
print(x, y)
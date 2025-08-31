time = input().strip()
h, m, x = time.split(":")
s = x[0:2]      
y = x[2:4]     
h = int(h)       

if y == "AM":
    if h == 12:
        h = 0
elif y == "PM":
    if h != 12:
        h += 12

print(f"{h:02}:{m}:{s}")

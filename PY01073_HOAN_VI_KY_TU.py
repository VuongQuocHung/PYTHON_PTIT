
used = [0] * 15
n = input()

def Try(s):
    if(len(s) == len(n)):
        print(s)
        return
    for i in range(len(n)):
        if used[i] == 0:
            used[i] = 1
            Try(s + n[i])
            used[i] = 0

Try('')


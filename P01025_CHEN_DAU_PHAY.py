n = input()
l = len(n)

def Print(n, k):
    if(len(n) <= 3) :
        print(n)
        return
    
    for i in range(0, int(k)): 
        print(n[i], end = '')

    if(k != 0): print(",", end = '')
    cnt = 0
    for i in range(k, len(n)):
        if cnt == 3 and i != len(n) - 1 : 
            print(",", end = '')
            cnt = 0
        print(n[i], end = '')
        cnt += 1

Print(n, len(n) % 3)
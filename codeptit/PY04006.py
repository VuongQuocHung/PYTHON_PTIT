from math import *
class tg:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def kc(self,other:"tg"):
        return float(sqrt((other.x-self.x)**2+(other.y-self.y)**2))
    
if __name__=="__main__":
    t = int(input())
    l = []
    for x in range(t):
        l += [float(i) for i in input().split()]
    i = 0
    for j in range(t):
        diem_a = tg(l[i], l[i+1])
        diem_b = tg(l[i+2], l[i+3])
        diem_c =tg(l[i+4], l[i+5])
        kc1=diem_a.kc(diem_b)
        kc2=diem_a.kc(diem_c)
        kc3=diem_c.kc(diem_b)
        i+=6
        if 2*max(kc1,kc2,kc3)>=kc1+kc2+kc3:
            print("INVALID")
        else:
            p = (kc1 + kc2 + kc3) / 2
            s = sqrt(p * (p - kc1) * (p - kc2) * (p - kc3))
            print("%.2f" % s)
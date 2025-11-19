from math import *
class hs:
    def __init__(self,name,dtb,ma):
        self.name=name
        self.dtb=dtb
        self.ma=ma
    def __str__(self):
        if self.dtb<5: self.loai="YEU"
        elif self.dtb<7: self.loai="TB"
        elif self.dtb<8: self.loai="KHA"
        elif self.dtb<9: self.loai="GIOI"
        else: self.loai="XUAT SAC"
        return f"{self.ma} {self.name} {self.dtb:.1f} {self.loai}"
if _name__=="_main__":
    n=int(input())
    mang=[]
    for i in range(n):
        name=input()
        a=list(map(float, input().split()))
        raw = (a[0]*2 + a[1]*2 + sum(a[2:])) / 10 / 1.2
        dtb = round(raw, 1)
        ma=f"HS{(i+1):02d}"
        tts=hs(name,dtb,ma)
        mang.append(tts)
    mang.sort(key=lambda x : (-x.dtb,x.ma))
    for x in mang:
        print(x)
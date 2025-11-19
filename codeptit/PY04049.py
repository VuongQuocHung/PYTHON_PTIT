class ts:
    def __init__(self,ma,name,dtb):
        self.name=name
        self.ma=ma
        self.dtb=dtb
    def __str__(self):
        return f"{self.name} {self.ma} {self.dtb:.2f}"

if __name__=="__main__":
    n=int(input())
    mang=list()
    for i in range(1,n+1):
        name=input()
        d1=float(input())
        d2=float(input())
        if d1>10.0:
            d1=d1/10
        if d2>10.0:
            d2=d2/10
        dtb=((d1+d2)/2)
        ma="TS"
        if(i<10):
           ma+=f"0{i}"
        else:
            ma+=str(i)                             
        a=ts(name,ma,dtb)
        mang.append(a)
    mang.sort(key=lambda x: -x.dtb)
    for x in mang:
        if(x.dtb<5.0):
            print(x,"TRUOT")
        elif x.dtb<8.0:
            print(x,"CAN NHAC")
        elif x.dtb<=9.5:
            print(x,"DAT")
        else:
            print(x,"XUAT SAC")
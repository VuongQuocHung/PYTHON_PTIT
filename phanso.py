from math import gcd


class phanso:
    def __init__(self, tu, mau):
        ucln = gcd(tu, mau)
        self.tu = tu // ucln
        self.mau = mau // ucln
        if self.mau < 0:
            self.tu = -self.tu
            self.mau = -self.mau
    
    def __str__(self):
        return f"{self.tu}/{self.mau}"
    
    def __add__(self, other):
        tu_moi = self.tu * other.mau + other.tu * self.mau
        mau_moi = self.mau * other.mau
        return phanso(tu_moi, mau_moi)
    
    def __sub__(self, other):
        tu_moi = self.tu * other.mau - other.tu * self.mau
        mau_moi = self.mau * other.mau
        return phanso(tu_moi, mau_moi)
    
    def rev(self):
        return phanso(self.mau, self.tu)
    
a = phanso(2, 3)
b = phanso(3, 4)
print(a + b)
print(a - b)
print(a.rev())
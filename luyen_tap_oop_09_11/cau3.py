
import math


class so_gan_ngto:
    def __init__(self, val):
        self.val = val
        
    def is_prime(self, val):
        if val < 2: return False
        for i in range(2, int(math.sqrt(val)) + 1):
            if val % i == 0:
                return False
        return True
    
    def check(self):
        sqr = int(math.sqrt(self.val))
        return sqr * sqr == self.val and self.is_prime(sqr)

n = int(input())
m = so_gan_ngto(n)
if m.check():
    print("YES")
else:
    print("NO")

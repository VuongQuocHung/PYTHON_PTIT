
class solution:
    def __init__(self, n):
        self.n = n
    
    def res(self):
        ans = 0
        if len(self.n) == 1:
            return 0
        while(len(self.n) > 1):
            tcs = 0
            for ch in self.n: tcs += int(ch)
            self.n = str(tcs)
            ans += 1

        return str(ans)

n = input().strip()
sol = solution(n)
print(sol.res())
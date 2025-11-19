# class solution:
#     def __init__(self, text):
#         self.text = text
    
#     def xoa(self):
#         se = set()
#         res = ""
#         for ch in self.text:
#             if ch not in se:
#                 se.add(ch)
#                 res = res + ch
#         return res

# for _ in range(int(input())):
#     s = input()
#     sol = solution(s)
#     print(sol.xoa())
        
x = float(input())
print(round(x * 10) / 10)
print(round(x, 1))
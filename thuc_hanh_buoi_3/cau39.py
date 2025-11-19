
dict = {
    0 : "khong", 1: "mot", 2: "hai", 3 : "ba", 4: "bon",
    5 :  "nam",  6: "sau", 7: "bay", 8 : "tam", 9: "chin", 10: "muoi"
}

def solve(n):
    if n == 100: return "mot tram"
    if n == 15: return "muoi lam"
    if n <= 10: return dict[n]
    if n % 10 == 0:
        return dict[n//10] + " muoi"
    if n % 10 == 5:
        return dict[n//10] + " muoi lam"
    if n < 20:
        return "muoi " + dict[n % 10]
    return dict[n//10] + " muoi " + dict[n % 10]  


t = int(int(input()))
for _ in range(t):
    n = int(input())
    print(solve(n))
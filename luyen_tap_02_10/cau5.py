import sys

def solve_all(lines):
    triples = [(2,3,6), (2,4,4), (3,3,3)]
    it = iter(lines)
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        best = None 
        for a,b,c in triples:
            if n % a == 0 and n % b == 0 and n % c == 0:
                candies = [n//a, n//b, n//c]
                diff = max(candies) - min(candies)
                if best is None or diff < best[0]:
                    best = (diff, candies)
        if best is None:
            out.append("IMPOSSIBLE")
        else:
            candies = sorted(best[1], reverse=True) 
            out.append(f"{candies[0]} {candies[1]} {candies[2]}")
    return "\n".join(out)

if __name__ == "__main__":
    data = sys.stdin.read().strip().split()
    if data:
        print(solve_all(data))
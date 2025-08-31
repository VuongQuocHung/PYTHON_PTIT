
def is_prime_digit(d):
    return d == 2 or d == 3 or d == 5 or d == 7

def check(n):
    for i in range(len(n)):
        if is_prime_digit(i):
            if is_prime_digit(int(n[i])) == False: return False
        else:
            if is_prime_digit(int(n[i])): return False
    return True

for _ in range(int(input())):
    n = input()
    if check(n):
        print("YES")
    else:
        print("NO")

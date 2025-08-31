gt = [1] * 10

for i in range(2, 10):
    gt[i] = gt[i - 1] * i

for _ in range(int(input())):
    n = input()
    sum = 0
    for i in n:
        sum += gt[int(i)]
    if sum == int(n): print("Yes")
    else: print("No")
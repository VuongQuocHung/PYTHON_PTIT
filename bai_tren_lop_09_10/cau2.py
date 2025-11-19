with open("data.in", "r") as f:
    t = int(f.readline())  
    for _ in range(t):
        a = list(map(int, f.readline().split()))
        n = a[0]
        nums = a[1:]
        chan = sum(1 for x in nums if x % 2 == 0)
        print(chan, n - chan)

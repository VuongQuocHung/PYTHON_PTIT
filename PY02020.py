n = int(input())
a = list(map(float, input().split()))
a.sort()
minn = a[0]
maxx = a[n - 1]
sum = 0
cnt = 0
for i in a:
    if i != minn and i != maxx:
        sum += i
        cnt += 1
    
print("{:.2f}".format(sum/cnt))
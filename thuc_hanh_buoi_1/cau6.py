arr = list(map(int, input().split()))
n = arr[0]
k = arr[1]
a = list(map(int, input().split()))
cnt = 0
for i in range(n):
    if a[i] > 0 and a[i] >= a[k - 1] : cnt += 1

print(cnt)
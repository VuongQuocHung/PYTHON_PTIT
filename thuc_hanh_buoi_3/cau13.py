dx = [-1, 0, 0, 1]
dy = [0, -1, 1, 0]
visited = [[0] * 5 for _ in range(5)]
ans = 100000000

def dfs(u, v, cnt):
    global ans
    if u == 2 and v == 2:
        ans = min(ans, cnt)
        return
    visited[u][v] = 1
    for i in range(4):
        x = u + dx[i]
        y = v + dy[i]
        if 0 <= x <= 4 and 0 <= y <= 4 and visited[x][y] == 0 and a[x][y] == 0:
            dfs(x, y, cnt + 1)
    visited[u][v] = 0

a = []
x = y = 0
for i in range(5):
    a.append(list(map(int, input().split())))

x = y = 0
for i in range(5):
    for j in range(5):
        if(a[i][j] == 1):
            x = i
            y = j

dfs(x, y, 0)
print(ans)

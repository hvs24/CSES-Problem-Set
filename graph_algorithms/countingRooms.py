from collections import deque

n, m = map(int, input().split())
mapp = [['#' for _ in range(m+2)]]
for _ in range(n):
    row = ['#']
    row.extend(list(input()))
    row.append('#')
    mapp.append(row)
mapp.append(['#' for _ in range(m+2)])
get_neighbours = lambda i,j : [(i-1, j), (i+1,j), (i,j-1), (i,j+1)]

def bfs(pos):
    qu = deque()
    qu.append(pos)
    a, b = pos
    mapp[a][b] = "#"
    while (qu):
        a,b = qu.popleft()
        for i,j in get_neighbours(a,b):
            if mapp[i][j] == '.':
                qu.append((i,j))
                mapp[i][j] = '1'

    

count = 0
for i in range(1,n+1):
    for j in range(1, m+1):
        if mapp[i][j] == '.':
            bfs((i,j))
            count += 1

print(count)
    
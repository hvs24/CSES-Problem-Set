from collections import deque

n, m = map(int, input().split())
mapp = [['#' for _ in range(m+2)]]
for _ in range(n):
    row = ['#']
    row.extend(list(input()))
    row.append('#')
    mapp.append(row)

mapp.append(['#' for _ in range(m+2)])
get_neighbours = lambda i,j : [(i-1,j), (i+1,j), (i,j-1), (i,j+1)]
def prev_to_curr_dir(a,b,c,d):
    if c == a: 
        if d == b-1: return 'L' 
        else: return 'R'
    elif b == d:
        if c == a+1: return 'D'
        else: return 'U'


def bfs(start, parent):
    a,b = start
    qu = deque()
    qu.append(start)
    mapp[a][b] = '#'
    parent[a][b] = (a,b)

    while qu:
        a,b = qu.popleft()
        
        for i,j in get_neighbours(a,b):
            if mapp[i][j] == '.':
                parent[i][j] = (a,b)
                qu.append((i,j))
                mapp[i][j] = '#'
            elif mapp[i][j] == 'B':
                parent[i][j] = (a,b)
                return (i,j)

    return (-1,-1)

#locate A
parent = [[(-1,-1) for _ in range(m+2)] for _ in range(n+2)]
end = (-1,-1)
for i in range(1, n+1):
    for j in range(1, m+1):
        if mapp[i][j] == 'A':
            end = bfs((i,j), parent)
            break

if end == (-1,-1):
    print('NO')
else:
    i,j = end
    ans = []
    while parent[i][j] != (-1,-1) and parent[i][j] != (i,j):
        a,b = parent[i][j]
        ans.append(prev_to_curr_dir(a,b,i,j))
        i,j = a,b

    print('YES')
    print(len(ans))
    print("".join(ans[::-1]))



        
        

n, m = map(int, input().split())
coins = [int(i) for i in input().split()]

reverse_graph = [list() for _ in range(n)]
for _ in range(n):
    r1,r2 = map(int, input().split())
    reverse_graph[r1-1].append(r2 - 1)

post = []
visited = [0]*n
def dfs(node):
    visited[node] = 1

    for i in reverse_graph[node]:
        if visited[i] == 0:
            dfs(i)

    post.append(node)


for i in range(n):
    if visited[i] == 0:
        dfs(i)











    





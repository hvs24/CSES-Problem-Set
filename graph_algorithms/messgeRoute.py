from collections import deque

def main():
    n, m = map(int, input().split())
    adjls = [[] for _ in range(n)]
    for _ in range(m):
        a, b = map(int, input().split())
        adjls[a-1].append(b-1)
        adjls[b-1].append(a-1)

    parent = [-1 for _ in range(n)]

    def bfs():
        visited = [0 for _ in range(n)]
        qu = deque()
        qu.append(0) #stores v as v-1
        parent[0] = 0
        visited[0] = 1

        while qu:
            v = qu.popleft()

            for j in adjls[v]:
                if visited[j] == 1:
                    continue
                qu.append(j)
                parent[j] = v
                visited[j] = 1
    
    bfs()
    if parent[n-1] == -1: print("IMPOSSIBLE")
    else:
        ls = []
        i = n-1
        while parent[i] != i:
            ls.append(i+1)
            i = parent[i]
        ls.append(1)
        k = len(ls)
        print(k)
        for i in range(k-1,-1,-1):
            print(ls[i], end= " ")
        print()



if __name__ == "__main__":
    main()

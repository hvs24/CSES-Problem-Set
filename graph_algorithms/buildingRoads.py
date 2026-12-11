def solve():
    n, m = map(int, input().split())
    parent = [i for i in range(n+1)]

    def find_parent(x):
        if parent[x] == x: return x
        parent[x] = find_parent(parent[x])

        return parent[x]


    for _ in range(m):
        x, y = map(int, input().split())
        px = find_parent(x)
        py = find_parent(y)
        parent[py] = px
        
    for i in range(1,n+1):
        parent[i] = find_parent(i)
        
    disjoints = list(set(parent[1:]))
    print(len(disjoints)-1)
    for i in range(len(disjoints)-1):
        print(disjoints[i], disjoints[i+1])


if __name__ == "__main__":
    solve()
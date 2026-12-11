n=int(input())
matrix=[[0 for _ in range(n)] for _ in range(n)]
up=[set() for _ in range(n)]
mx = 2*n - 3

for i in range(n):
    left=set()
    for j in range(n):
        for k in range(mx+1):
            if k not in left and k not in up[j]:
                matrix[i][j]=k
                left.add(k)
                up[j].add(k)
                break
        

for i in matrix:
    for j in i: print(j, end=" ")
    print()
        






from collections import deque
n=int(input())
grid=[[0 for _ in range(n)] for _ in range(n)]

def reachable_positions(x,y):
    ans=[]
    if x-2 >=0 and y+1 < n:
        ans.append((x-2,y+1))
    
    if x-2>=0 and y-1 >= 0:
        ans.append((x-2,y-1))
        
    if x-1 >= 0 and y-2 >= 0:
        ans.append((x-1,y-2))
    
    if x-1 >=0 and y+2 < n:
        ans.append((x-1,y+2))
    
    if x+1<n and y-2 >=0:
        ans.append((x+1, y-2))

    if x+1<n and y+2<n:
        ans.append((x+1,y+2))
    
    if x+2<n and y-1>=0:
        ans.append((x+2,y-1))
    
    if x+2<n and y+1<n:
        ans.append((x+2,y+1))

    return ans

qu=deque()
qu.append((0,0))

while qu:
    x,y=qu.popleft()
    for i,j in reachable_positions(x,y):
        if grid[i][j]==0 and not (i==0 and j==0):
            grid[i][j]=1+grid[x][y]
            qu.append((i,j))

for i in grid: 
    for j in i:
        print(j,end=" ")
    print()

print()
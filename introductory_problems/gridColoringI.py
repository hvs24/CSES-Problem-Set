#Constraint 1: Color must be different from the prev one
#Constraint 2: Adjacent colors must be different
n,m=map(int, input().split())
mat=[["x" for _ in range(m)] for _ in range(n)]

for _ in range(n):
    mat[_] = list(input())

ans = [["x" for _ in range(m)] for _ in range(n)]
options = ['A', 'B', 'C', 'D']
#zig-zag traversal

r=0
c=0
while r<n and c<m:
    t1=r
    t2=c
    while t2>=0 and t1<n:
        x=mat[t1][t2]
        left = ans[t1][t2-1] if t2 >= 1 else None
        up = ans[t1-1][t2] if t1 >= 1 else None
        if left and up:
            for i in options: 
                if i!=left and i!=up and i!=x: 
                    ans[t1][t2]=i
                    break
        elif left:
            for i in options: 
                if i!=left and i!=x: 
                    ans[t1][t2]=i
                    break
        elif up:
            for i in options: 
                if i!=up and i!=x: 
                    ans[t1][t2]=i
                    break
        else:
            for i in options: 
                if i!=x: 
                    ans[t1][t2]=i
                    break

        t1 += 1
        t2 -= 1

    if c==m-1:
        r+=1
    else:
        c+=1

for i in ans:
    print("".join(i))
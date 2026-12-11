n=int(input())
times=[0 for _ in range(2*n)]
typ=dict()
for i in range(0,2*n,2):
    a,b=map(int, input().split())
    typ[a]=1
    typ[b]=-1
    times[i] += a
    times[i+1] += b

times.sort()
prev_sum=0
ans=0
for i in range(2*n): 
    prev_sum=prev_sum+typ[times[i]]
    ans=max(ans,prev_sum)

print(ans)

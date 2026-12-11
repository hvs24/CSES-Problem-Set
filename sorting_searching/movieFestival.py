from bisect import bisect_left

n=int(input())
timings=[]
for _ in range(n):
    a,b=map(int, input().split())
    timings.append((a,b))

timings.sort()
search_space=[timings[i][0] for i in range(n)]
#print(search_space)
dp=[0]*(n+1)
final_ans=0
for i in range(n-1,-1,-1):
    nxt_idx=bisect_left(search_space, timings[i][1])
    dp[i]=max(dp[i+1], 1+dp[nxt_idx])

print(dp[0])








    
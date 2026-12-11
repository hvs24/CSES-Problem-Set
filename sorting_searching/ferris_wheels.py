import sys
from collections import defaultdict

#THE PROBLEM IS OFF MAXIMUM UTILISATION OF SOMETHING WITH GIVEN CONSTRAINTS
#Actually it's a basic problem

input=sys.stdin.readline
n,max_w=map(int,input().split())
weights=list(map(int,input().split()))
weights.sort()
ans=0
l,r=0,n-1

while l<=r:
    if weights[l]+weights[r] <= max_w:
        ans+=1
        l+=1
        r-=1
    else:
        ans+=1
        r-=1

print(ans)
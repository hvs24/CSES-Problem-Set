#for a given apartment size x i have to check is there any demand of apartments with size between 
#x-k and x+k 


from bisect import bisect_left,bisect_right
import sys

input=sys.stdin.readline
n,m,k=map(int, input().split())
required_sizes=list(map(int,input().split()))
available_sizes=list(map(int,input().split()))

required_sizes.sort()
available_sizes.sort()
ans=0
i=0
# print(available_sizes)
# print(required_sizes)
low=0

while i<m and low<n:
    idx1=bisect_left(required_sizes,available_sizes[i]-k,low,n)
    idx2=bisect_right(required_sizes,available_sizes[i]+k,low,n)
    if idx2==0 or idx1==idx2:
        i+=1
        continue
    elif idx1==n:
        break

    else:
        ans+=1
        low=idx1+1
    i+=1

    #print(required_sizes)

print(ans)



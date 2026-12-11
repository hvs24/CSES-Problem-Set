import sys
input = sys.stdin.readline

n,k = map(int, input().split())
durations = list(map(int, input().split()))

#search_space = list(range(k * min(durations) + 1))
#searching the solution as function is monotonic 
l,r = 0, k*min(durations)
ans = None

while l <= r:
    m = (r+l)//2
    produce = sum(m//i for i in durations)
    if produce == k:
        ans = m
        r = m-1

    elif produce > k:
        r = m-1
    else:
        l = m+1

print(ans if ans else l)
    

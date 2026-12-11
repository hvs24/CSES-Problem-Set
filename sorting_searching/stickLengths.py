n=int(input())
lengths=list(map(int, input().split()))
lengths.sort()
cost=0
m=lengths[n//2]
for _ in range(n): cost += abs(m-lengths[_])
print(cost)


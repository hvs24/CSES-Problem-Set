n = int(input())
dir_sub = [(-1,0) for _ in range(n+1)]
j = 1
for i in list(map(int, input().split())):
    j += 1
    dir_sub[i] = (j,i)

dir_sub.sort()
sub = [0 for _ in range(n)]
sub[0] = n-1
for i in range(1,n+1):
    sb, boss = dir_sub[i]
    



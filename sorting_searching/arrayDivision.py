n,k=map(int, input().split())
arr = list(map(int, input().split()))

size = sum(arr)//k
print(sum(arr[:25]),sum(arr[25:50]),sum(arr[50:75]),sum(arr[75:]))
print(size)
ans = 0
s = arr[0]
prev_diff = abs(s - size)

for i in range(1,n):
    diff = abs(s + arr[i] - size)
    if diff > prev_diff:
        ans = max(ans, s)
        print(ans,i)
        s = arr[i]
    else:
        s += arr[i]
    prev_diff = abs(s - size)

print(max(ans,s))




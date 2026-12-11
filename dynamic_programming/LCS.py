n , m = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

dp = [[0 for _ in range(m+1)] for _ in range(n+1)]

for i in range(n-1,-1,-1):
    for j in range(m-1,-1,-1):
        if A[i] == B[j]:
            dp[i][j] = 1 + dp[i+1][j+1]
        else:
            dp[i][j] = max(dp[i+1][j], dp[i][j+1])

print(dp[0][0])


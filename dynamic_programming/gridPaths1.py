n = int(input())
dp = [[0 for _ in range(n)] for _ in range(n)]
for _ in range(n):
    points = input()
    for i in range(n):
        if points[i] == '*':
            dp[_][i] = -1

if dp[0][0] == -1 or dp[n-1][n-1] == -1:
    print(0)

else:
    dp[0][0] = 1
    for i in range(n):
        for j in range(n):
            if dp[i][j] != -1:
                if i - 1 >= 0 and dp[i-1][j] != -1:
                    dp[i][j] = (dp[i][j] + dp[i-1][j])  % (10 ** 9 + 7)
                if j - 1 >= 0 and dp[i][j-1] != -1:
                    dp[i][j] = (dp[i][j] + dp[i][j-1])  % (10 ** 9 + 7)

    print(dp[n-1][n-1])
            

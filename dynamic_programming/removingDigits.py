n = int(input())

dp = [10**6]*(n+10)
for i in range(1,10): dp[i-1] = 1

if n < 10: print(dp[n-1])
else:
    for i in range(9,n):
        k = i+1
        digits = []
        while k > 0:
            digits.append(k%10)
            k //= 10

        for j in digits:
            if j != 0:
                dp[i] = min(dp[i], dp[i-j] + 1)

    print(dp[n-1])
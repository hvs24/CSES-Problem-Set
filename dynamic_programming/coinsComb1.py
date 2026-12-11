import sys,math
input = sys.stdin.readline

n,x = map(int, input().split())
coins = sorted(map(int, input().split()))
X = 10**9 + 7


h = math.gcd(*coins)
if x%h != 0: 
    print(0)

else:
    dp = [0] * (x+1)
    dp[0] = 1
    for s in range(h,x+1,h):
        res = 0
        for c in coins:
            if c > s:
                break
            else:
                res += dp[s-c]
        dp[s] = res % X


    # print(dp)
    print(dp[-1])

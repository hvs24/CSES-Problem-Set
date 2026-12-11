#Reattempt 
n,x = map(int, input().split())
coin_vals = sorted(map(int, input().split()))

#0 < n <= 100
#1 < x <= 10**6
#1 < Ci <= 10**6

#try to build sums which are multiples of gcd of the coin

import math
h = math.gcd(*coin_vals)

if x % h != 0: print(-1)
else:
    dp = [10**7 for _ in range(0,x+1,h)]
    dp[0] = 0 #0 sum needs 0 coins

    for i in range(h,x+1,h):
        for c in coin_vals:
            if c > i:
                break
            else:
                if dp[(i-c)//h] != 10**7:
                    dp[i//h] = min(dp[i//h], dp[(i-c)//h] + 1)

    print(dp[-1] if dp[-1] != 10**7 else -1)
    # print(dp)
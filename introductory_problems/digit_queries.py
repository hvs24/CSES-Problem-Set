#Tn = n*(10**n) - (10**n - 1)/9
import bisect

for _ in range(int(input())):
    k = int(input())
    th = 9*k - 1

    search_space = [i for i in range(1,19)]
    n = bisect.bisect_left(search_space, True, key = lambda i : (10**i)*(9*i - 1) >= th)
    n = search_space[n]
    prev = (n-1)*(10**(n-1)) - ((10**(n-1) - 1)//9)
    k -= prev
    number = 10**(n-1) -1 + k//n

    # print(n, number, prev)
    k = k%n
    if k == 0:
        print(str(number)[-1])
    else:
        print(str(number + 1)[k-1])


    
    


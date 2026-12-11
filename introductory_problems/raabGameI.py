#Failed test case1: I forgot to think about a case where all matches won by one opponent
#Failed test case2: I forgot to think about an edge case of draws

for _ in range(int(input())):
    n,w1,w2=map(int,input().split())

    if w2 > n-w1 or (w1==n and w2==0) or (w2==n and w1==0):
        print("NO")

    elif w2==n-w1:
        print("YES")
        ls=list(range(n,0,-1))
        for i in ls: print(i, end=" ")
        print()
        for i in range(w2,n): print(ls[i], end=" ")
        for i in range(w2): print(ls[i], end=" ")
        print()
    
    else:
        draws=n-w1-w2
        t=n-draws
        if w1!=w2 and ((w1==t and w2==0) or (w2==t and w1==0)):
            print("NO")
        
        else:
            print("YES")
            ls=list(range(n,0,-1))
            for i in ls: print(i, end=" ")
            print()

            for i in range(draws): print(ls[i], end=" ")
            for i in range(draws+w2,n): print(ls[i], end=" ")
            for i in range(draws,draws+w2): print(ls[i], end=" ")
            print()


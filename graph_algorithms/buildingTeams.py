from collections import deque
import sys

input = sys.stdin.readline

def main():
    n, m = map(int, input().split())
    adjls = [[] for _ in range(n)]
    for _ in range(m):
        a, b = map(int, input().split())
        adjls[a-1].append(b-1)
        adjls[b-1].append(a-1)

    group = [-1 for _ in range(n)]
    touched = [0 for _ in range(n)]
    def traverse(s):
        qu = deque()
        touched[s] = 1
        qu.append(s)
        group[s] = 1

        while qu:
            v = qu.popleft()
            g = group[v]

            for i in adjls[v]:
                if touched[i] == 0:
                    group[i] = g ^ 3
                    touched[i] = 1
                    qu.append(i)
                else:
                    if group[i] == g:
                        return -1 
                    
        return 0

    for i in range(n):
        if group[i] == -1:
            if traverse(i) == -1:
                print("IMPOSSIBLE")
                return
     
    for i in range(n):
        print(group[i], end = " ")
    print()

if __name__ == "__main__":
    main()    
        

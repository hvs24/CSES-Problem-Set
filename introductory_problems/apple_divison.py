#Not a line drawing problem
#SINCE N IS SMALL LETS DO THE COMPLETE SEARCH
#Are there multiple answers? NO 

n=int(input())
arr=list(map(int, input().split()))
total_sum=sum(arr)

def complete_search(level=0,s=0):
    if level==n:
        diff= abs(total_sum - 2*s)
        return diff

    a=complete_search(level+1, s)
    b=complete_search(level+1, s+arr[level])
    
    return min(a,b)

print(complete_search())




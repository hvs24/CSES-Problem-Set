from bisect import bisect_left, bisect_right
def main():
    n=int(input())
    coins=sorted(map(int, input().split()))
    s=1
    dp = []
    def can_you_form_s(r,s): #it checks with 0 to r as the range can you form s or not, let's create an array which stores the largest number that can formed upto the idx
        p = bisect_right(coins[:r],s)
        if p==0:
            return False
        if coins[p-1] == s or s==0:
            return True
        
        s -= coins[p-1]
        if p==1 and s!=0:
            return False
        return can_you_form_s(p-1,s)
        

    while True:
        if not can_you_form_s(len(coins),s):
            return s
        s += 1

if __name__ =='__main__':
    print(main())
        

            


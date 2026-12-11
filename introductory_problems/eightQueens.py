#queen is present: 1
#queen is not present: 0
#queen can't be there: -1,"*"

def main():
    f=lambda i: 0 if i=="." else "*"
    board=[list(map(f, list(input()))) for _ in range(8)]
    def modify_the_positions(x,y,s=-1):
            for k in range(1,9):
                if y-k>=0:
                    if board[x][y-k] != "*": board[x][y-k]=s #left
                if y+k<8:
                    if board[x][y+k] != "*": board[x][y+k]=s #right
                if x-k>=0:
                    if board[x-k][y] != "*": board[x-k][y]=s #up
                if x+k<8:
                    if board[x+k][y] != "*": board[x+k][y]=s#down
                
                if x+k<8 and y+k<8:
                    if board[x+k][y+k] != "*": board[x+k][y+k]=s
                if x-k>=0 and y-k>=0:
                    if board[x-k][y-k] != "*": board[x-k][y-k]=s 
                if x+k<8 and y-k>=0:
                    if board[x+k][y-k] != "*": board[x+k][y-k]=s 
                if x-k>=0 and y+k<8:
                    if board[x-k][y+k] != "*": board[x-k][y+k]=s 
    def modify_board():
        for i in range(8):
            for j in range(8):
                if board[i][j]==1:
                    modify_the_positions(i,j)

    def backtrack(row):
        if row==8:
            return 1
        
        ans=0
        for i in range(8):
            if board[row][i]==0:
                board[row][i]=1
                modify_board()
                ans += backtrack(row+1)
                board[row][i]=0
                modify_the_positions(row,i,0)
                modify_board()
        return ans
    
    print(backtrack(0))
    

if __name__=="__main__":
    main()
                

import random
class Board:
    def __init__(self):
        pass

    def generate_board(self, numrows, numcolumns, num_mines):

        self.board = [[0 for _ in range(numcolumns)] for _ in range(numrows)]

        mines_placed = 0
        while mines_placed<num_mines:
            r=random.randint(0, numrows - 1)
            c=random.randint(0, numcolumns - 1)
            if self.board[r][c]!='M':
                self.board[r][c]='M'
            mines_placed+=1

        for r in range(numrows):
            for c in range(numcolumns):
                if self.board[r][c]=="M":
                    continue
                count=0
                for dr in [-1,0,1]:
                    for dc in [-1,0,1]:
                        if dr==0 and dc==0:
                            continue
                        nr,nc=r+dr,c+dc
                        if 0<=nr<numrows and 0<=nc< numcolumns and self.board[nr][nc]=="M":
                            count += 1
                self.board[r][c]=count


    def draw_board(numrows, numcolumns):
        print("\t\t\tMine Sweeper\n")
            
        '''Printing the top numbers'''
        print("     ", end="")
        for i in range(numcolumns):
            print(i+1, '', end="")
        print()        
        ''''''

        '''Printing the main board + side numbers'''
        print("   +", numcolumns * "--", "+")

        for i in range(numrows): 
            print(i+1, " |", numcolumns * '  ', "|") 
        print("   +", numcolumns * "--", "+")
        ''' '''

board = Board

board.draw_board(8,8)



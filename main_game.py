import random


class Board:
    def __init__(self, numrows, numcolumns):
        self.board = [[0 for _ in range(numcolumns)] for _ in range(numrows)]

        pass

    def generate_board(self, numrows, numcolumns, num_mines):
        mines_placed = 0
        while mines_placed < num_mines:
            r = random.randint(0, numrows - 1)
            c = random.randint(0, numcolumns - 1)
            if self.board[r][c] != "M":
                self.board[r][c] = "M"
            mines_placed += 1

        for r in range(numrows):
            for c in range(numcolumns):
                if self.board[r][c] == "M":
                    continue
                count = 0
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        if dr == 0 and dc == 0:
                            continue
                        nr, nc = r + dr, c + dc
                        if (
                            0 <= nr < numrows
                            and 0 <= nc < numcolumns
                            and self.board[nr][nc] == "M"
                        ):
                            count += 1
                self.board[r][c] = count

    def draw_board(self, numrows, numcolumns):
        print("\t\t\tMine Sweeper\n")

        # Printing the top numbers header
        print("    ", end="")
        for i in range(numcolumns):
            print(f"{i+1:^3}", end="")
        print()

        # Printing the top border
        print("   +" + "---" * numcolumns + "+")

        for r in range(numrows):
            print(f"{r+1:2} |", end="")  # Print row number and left border
            for c in range(numcolumns):
                print("   ", end="")
                # print(
                #     f" {self.board[r][c]} ", end=""
                # )  # Print each cell's ACTUAL value properly spaced

            print("|")
            # Print row separator border
            print("   +" + "---" * numcolumns + "+")

    # def check_mine(self, selrow, selcol):
    #     if self.board[selrow][selcol] == "M":
    #         print("Game Over")
    #         return

    #     elif self.board[selrow][selrow] == "0":

    #     else:
    #         self.draw_board(8, 8)


def game_loop(Board):
    sel_row = int(input("Please select a row: "))
    sel_col = int(input("Please select a column: "))


board = Board(8, 8)
board.generate_board(8, 8, 8)
board.draw_board(8, 8)
print()

import random


class Board:
    def __init__(self, numrows, numcolumns):
        self.board = [[0 for _ in range(numcolumns)] for _ in range(numrows)]
        # Cells the player can see, and cells the player flagged.
        self.revealed = [[False for _ in range(numcolumns)] for _ in range(numrows)]
        self.flagged = [[False for _ in range(numcolumns)] for _ in range(numrows)]

        # The game ends when the player hits a mine or reveals every safe cell.
        self.gameover = False
        self.won = False

    def generate_board(self, numrows, numcolumns, num_mines):
        mines_placed = 0
        while mines_placed < num_mines:
            r = random.randint(0, numrows - 1)
            c = random.randint(0, numcolumns - 1)
            # Count only a real placement, so duplicates do not reduce the total.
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
                if self.revealed[r][c]:
                    print(f" {self.board[r][c]} ", end="")
                elif self.flagged[r][c]:
                    print(" F ", end="")
                else:
                    print("   ", end="")

            print("|")
            # Print row separator border
            print("   +" + "---" * numcolumns + "+")

    def toggle_flag(self, selrow, selcol):
        if self.revealed[selrow][selcol]:
            return
        self.flagged[selrow][selcol] = not self.flagged[selrow][selcol]

    def all_safe_revealed(self):
        for r in range(len(self.board)):
            for c in range(len(self.board[0])):
                if self.board[r][c] != "M" and not self.revealed[r][c]:
                    return False
        return True

    def check_mine(self, selrow, selcol):
        if self.board[selrow][selcol] == "M":
            self.revealed[selrow][selcol] = True
            self.gameover = True
            return

        # Start at the clicked cell. A list works as a stack.
        stack = [(selrow, selcol)]
        while stack:
            r, c = stack.pop()

            # Skip a cell that is already revealed or flagged.
            if self.revealed[r][c] or self.flagged[r][c]:
                continue

            # Reveal this cell.
            self.revealed[r][c] = True

            # A number blocks expansion. Only a 0 opens its neighbours.
            if self.board[r][c] != 0:
                continue

            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < len(self.board) and 0 <= nc < len(self.board[0]):
                        if not self.revealed[nr][nc] and not self.flagged[nr][nc]:
                            stack.append((nr, nc))

        # Revealing the last safe cell also ends the game.
        if self.all_safe_revealed():
            self.gameover = True
            self.won = True


def game_loop(board):
    board.generate_board(8, 8, 8)

    # Redraw and ask again until the game is over.
    while not board.gameover:
        board.draw_board(8, 8)

        try:
            sel_row = int(input("Please select a row: ")) - 1
            sel_col = int(input("Please select a column: ")) - 1
        except ValueError:
            print("Please type a number.\n")
            continue

        if not (0 <= sel_row < 8 and 0 <= sel_col < 8):
            print("Row and column must be 1-8.\n")
            continue

        # Type f to put a flag on this square, or press Enter to reveal it.
        action = input("Type f to flag this square, or press Enter to reveal it: ")
        if action.strip().lower() == "f":
            board.toggle_flag(sel_row, sel_col)
        else:
            board.check_mine(sel_row, sel_col)

    # Show the final board after the loop ends.
    board.draw_board(8, 8)
    if board.won:
        print("You win! Every safe square is revealed.")
    else:
        print("Game Over. You hit a mine.")


if __name__ == "__main__":
    game_loop(Board(8, 8))


# Tic-Tac-Toe Game

board = [" "] * 9

def display():
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("---------")

def check_win(player):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

print("TIC TAC TOE")
print("Positions are numbered 1 to 9")

while True:
    display()

    # Human move
    pos = int(input("Enter position (1-9): ")) - 1

    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid position! Try again.")
        continue

    board[pos] = "X"

    if check_win("X"):
        display()
        print("Human Wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    # Computer move
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            break

    print("Computer played.")

    if check_win("O"):
        display()
        print("Computer Wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

board = [" "] * 9
player = "X"


def show_board():
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")


def has_won(mark):
    lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    return any(board[a] == board[b] == board[c] == mark for a, b, c in lines)


turns = 0
while turns < 9:
    show_board()
    try:
        position = int(input(f"Player {player}, choose a position (1-9): ")) - 1
    except ValueError:
        print("Enter a number from 1 to 9")
        continue

    if position not in range(9) or board[position] != " ":
        print("Invalid move")
        continue

    board[position] = player
    turns += 1
    if has_won(player):
        show_board()
        print(f"Player {player} wins!")
        break
    player = "O" if player == "X" else "X"
if turns == 9:
    show_board()
    print("It's a draw!")

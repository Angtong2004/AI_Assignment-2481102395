def solve_n_queens(n):
    board = [-1] * n
    solutions = []

    def place(row):
        if row == n:
            solutions.append(board.copy())
            return
        for col in range(n):
            if all(board[r] != col and abs(board[r] - col) != row - r for r in range(row)):
                board[row] = col
                place(row + 1)

    place(0)
    return solutions


n = int(input("Enter number of queens: "))
solutions = solve_n_queens(n)

if solutions:
    for solution in solutions:
        for col in solution:
            print(". " * col + "Q " + ". " * (n - col - 1))
        print()
else:
    print("No solution exists")

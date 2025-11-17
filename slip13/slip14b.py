Q.2) Write a Python program to simulate n-Queens problem.

def is_safe(board, row, col, n):
    for i in range(row):
        if board[i] == col or \
           board[i] - i == col - row or \
           board[i] + i == col + row:
            return False
    return True
def solve_n_queens_util(board, row, n):
    if row == n:
        print(board)
        return
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col
            solve_n_queens_util(board, row + 1, n)
def solve_n_queens(n):
    board = [-1] * n
    solve_n_queens_util(board, 0, n)
n = int(input("Enter the number of queens (n): "))
solve_n_queens(n)

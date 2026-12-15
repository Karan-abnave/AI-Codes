# Backtracking - 8 Queens Problem

N = 8

board = [-1] * N


def is_safe(row, col):

    for c in range(col):

        r = board[c]

        if r == row:
            return False

        if abs(r - row) == abs(c - col):
            return False

    return True


def solve(col):

    if col == N:
        return True

    for row in range(N):

        if is_safe(row, col):

            board[col] = row

            if solve(col + 1):
                return True

            board[col] = -1

    return False


if solve(0):

    print("Solution Found!\n")

    for row in range(N):

        for col in range(N):

            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()

    print("\nQueen Positions:", [r + 1 for r in board])

else:
    print("No Solution Found")
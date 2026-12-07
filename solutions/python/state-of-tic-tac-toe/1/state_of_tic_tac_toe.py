
def gamestate(board):
    x_count = sum(row.count("X") for row in board)
    o_count = sum(row.count("O") for row in board)

    # Check turn order
    if o_count > x_count:
        raise ValueError("Wrong turn order: O started")

    if x_count > o_count + 1:
        raise ValueError("Wrong turn order: X went twice")

    # Get all rows, columns and diagonals
    lines = list(board)

    # Columns
    for i in range(3):
        lines.append("".join(board[j][i] for j in range(3)))

    # Diagonals
    lines.append("".join(board[i][i] for i in range(3)))
    lines.append("".join(board[i][2 - i] for i in range(3)))

    # Check winners
    x_wins = "XXX" in lines
    o_wins = "OOO" in lines

    # Both players cannot win
    if x_wins and o_wins:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    # Check if the game continued after winning
    if x_wins and x_count != o_count + 1:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    if o_wins and x_count != o_count:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    if x_wins or o_wins:
        return "win"

    # Check draw
    if x_count + o_count == 9:
        return "draw"

    return "ongoing"


class ConnectGame:
    def __init__(self, board):
        self.board = [
            list(row.strip().replace(" ", ""))
            for row in board.splitlines()
            if row.strip()
        ]

    def get_winner(self):
        if not self.board:
            return ""

        rows = len(self.board)

        # O connects top to bottom.
        if self.has_connection("O"):
            return "O"

        # X connects left to right.
        if self.has_connection("X"):
            return "X"

        return ""

    def has_connection(self, player):
        rows = len(self.board)
        visited = set()
        stack = []

        # Starting positions.
        if player == "O":
            for col in range(len(self.board[0])):
                if self.board[0][col] == player:
                    stack.append((0, col))
        else:
            for row in range(rows):
                if self.board[row] and self.board[row][0] == player:
                    stack.append((row, 0))

        # Six neighbours in a hexagonal grid.
        directions = [
            (-1, 0),
            (-1, 1),
            (0, -1),
            (0, 1),
            (1, -1),
            (1, 0)
        ]

        while stack:
            row, col = stack.pop()

            if (row, col) in visited:
                continue

            visited.add((row, col))

            # Destination reached.
            if player == "O" and row == rows - 1:
                return True

            if player == "X" and col == len(self.board[row]) - 1:
                return True

            for dr, dc in directions:
                nr = row + dr
                nc = col + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < len(self.board[nr])
                    and self.board[nr][nc] == player
                    and (nr, nc) not in visited
                ):
                    stack.append((nr, nc))

        return False

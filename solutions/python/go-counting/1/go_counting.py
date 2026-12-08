
BLACK = "B"
WHITE = "W"
NONE = ""


class Board:

    def __init__(self, board):
        self.board = [list(row) for row in board]
        self.height = len(self.board)

    def territory(self, x, y):
        # Validate coordinates.
        if (
            not isinstance(x, int)
            or not isinstance(y, int)
            or isinstance(x, bool)
            or isinstance(y, bool)
            or y < 0
            or y >= self.height
            or x < 0
            or x >= len(self.board[y])
        ):
            raise ValueError("Invalid coordinate")

        # A stone cannot be part of an empty territory.
        if self.board[y][x] != " ":
            return NONE, set()

        visited = set()
        stack = [(x, y)]
        borders = set()

        while stack:
            col, row = stack.pop()

            if (col, row) in visited:
                continue

            visited.add((col, row))

            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx = col + dx
                ny = row + dy

                # Ignore positions outside the board.
                if ny < 0 or ny >= self.height:
                    continue

                if nx < 0 or nx >= len(self.board[ny]):
                    continue

                neighbor = self.board[ny][nx]

                if neighbor == " ":
                    if (nx, ny) not in visited:
                        stack.append((nx, ny))

                elif neighbor == BLACK or neighbor == WHITE:
                    borders.add(neighbor)

        # One bordering color means that player owns the territory.
        if len(borders) == 1:
            owner = next(iter(borders))
        else:
            owner = NONE

        return owner, visited

    def territories(self):
        result = {
            BLACK: set(),
            WHITE: set(),
            NONE: set()
        }

        checked = set()

        for y in range(self.height):
            for x in range(len(self.board[y])):

                if self.board[y][x] != " ":
                    continue

                if (x, y) in checked:
                    continue

                owner, area = self.territory(x, y)

                result[owner].update(area)
                checked.update(area)

        return result

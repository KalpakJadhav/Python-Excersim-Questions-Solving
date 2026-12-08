
def spiral_matrix(size):
    if size == 0:
        return []

    # Create an empty square matrix.
    matrix = [[0 for _ in range(size)] for _ in range(size)]

    # Set the four boundaries.
    top = 0
    bottom = size - 1
    left = 0
    right = size - 1

    number = 1

    while top <= bottom and left <= right:

        # Move left to right.
        for col in range(left, right + 1):
            matrix[top][col] = number
            number += 1
        top += 1

        # Move top to bottom.
        for row in range(top, bottom + 1):
            matrix[row][right] = number
            number += 1
        right -= 1

        # Move right to left.
        if top <= bottom:
            for col in range(right, left - 1, -1):
                matrix[bottom][col] = number
                number += 1
            bottom -= 1

        # Move bottom to top.
        if left <= right:
            for row in range(bottom, top - 1, -1):
                matrix[row][left] = number
                number += 1
            left += 1

    return matrix


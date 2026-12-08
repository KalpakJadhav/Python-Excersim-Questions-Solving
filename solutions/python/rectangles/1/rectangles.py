
def rectangles(strings):
    count = 0

    rows = len(strings)
    if rows == 0:
        return 0

    cols = len(strings[0])

    for top in range(rows):
        for bottom in range(top + 1, rows):

            for left in range(cols):
                for right in range(left + 1, cols):

                    # All four corners must be '+'
                    if (
                        strings[top][left] == '+'
                        and strings[top][right] == '+'
                        and strings[bottom][left] == '+'
                        and strings[bottom][right] == '+'
                    ):

                        # Check the top and bottom horizontal edges
                        horizontal = (
                            all(
                                char in '+-'
                                for char in strings[top][left:right + 1]
                            )
                            and
                            all(
                                char in '+-'
                                for char in strings[bottom][left:right + 1]
                            )
                        )

                        # Check the left and right vertical edges
                        vertical = (
                            all(
                                strings[row][left] in '+|'
                                for row in range(top, bottom + 1)
                            )
                            and
                            all(
                                strings[row][right] in '+|'
                                for row in range(top, bottom + 1)
                            )
                        )

                        if horizontal and vertical:
                            count += 1

    return count

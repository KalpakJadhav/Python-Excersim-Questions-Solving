
def convert(input_grid):
    # Check number of rows
    if len(input_grid) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")

    # Check number of columns
    if any(len(row) != len(input_grid[0]) for row in input_grid):
        raise ValueError("Number of input columns is not a multiple of three")

    if len(input_grid[0]) % 3 != 0:
        raise ValueError("Number of input columns is not a multiple of three")

    digits = {
        (" _ ",
         "| |",
         "|_|",
         "   "): "0",

        ("   ",
         "  |",
         "  |",
         "   "): "1",

        (" _ ",
         " _|",
         "|_ ",
         "   "): "2",

        (" _ ",
         " _|",
         " _|",
         "   "): "3",

        ("   ",
         "|_|",
         "  |",
         "   "): "4",

        (" _ ",
         "|_ ",
         " _|",
         "   "): "5",

        (" _ ",
         "|_ ",
         "|_|",
         "   "): "6",

        (" _ ",
         "  |",
         "  |",
         "   "): "7",

        (" _ ",
         "|_|",
         "|_|",
         "   "): "8",

        (" _ ",
         "|_|",
         " _|",
         "   "): "9"
    }

    result = []

    # Process groups of 4 rows
    for r in range(0, len(input_grid), 4):
        number = ""

        # Process groups of 3 columns
        for c in range(0, len(input_grid[0]), 3):

            # Extract one digit
            cell = tuple(
                input_grid[i][c:c + 3]
                for i in range(r, r + 4)
            )

            number += digits.get(cell, "?")

        result.append(number)

    return ",".join(result)

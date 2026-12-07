
def transpose(text):
    rows = text.split("\n")
    result = []

    max_length = max(len(row) for row in rows)

    for col in range(max_length):
        last = max(
            i for i, row in enumerate(rows)
            if len(row) > col
        )

        new_row = ""

        for row in rows[:last + 1]:
            if col < len(row):
                new_row += row[col]
            else:
                new_row += " "

        result.append(new_row)

    return "\n".join(result)


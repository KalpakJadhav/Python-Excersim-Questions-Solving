
def rows(letter):
    n = ord(letter) - ord('A')
    result = []

    for i in range(n + 1):
        char = chr(ord('A') + i)
        outer = n - i

        if i == 0:
            row = " " * outer + char + " " * outer
        else:
            inner = 2 * i - 1
            row = " " * outer + char + " " * inner + char + " " * outer

        result.append(row)

    for i in range(n - 1, -1, -1):
        result.append(result[i])

    return result

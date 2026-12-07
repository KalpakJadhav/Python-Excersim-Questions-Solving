
def score(word):
    points = {
        1: "AEIOULNRST",
        2: "DG",
        3: "BCMP",
        4: "FHVWY",
        5: "K",
        8: "JX",
        10: "QZ"
    }

    total = 0

    for char in word.upper():
        for value, letters in points.items():
            if char in letters:
                total += value
                break

    return total

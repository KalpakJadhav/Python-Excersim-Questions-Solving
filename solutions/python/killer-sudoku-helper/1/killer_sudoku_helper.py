
from itertools import combinations as itertools_combinations


def combinations(target, size, exclude):
    available_digits = [
        digit for digit in range(1, 10)
        if digit not in exclude
    ]

    result = []

    for combo in itertools_combinations(available_digits, size):
        if sum(combo) == target:
            result.append(list(combo))

    return result

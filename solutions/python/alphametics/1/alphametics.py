
import re
from itertools import permutations


def solve(puzzle):
    words = re.findall(r"[A-Z]+", puzzle)
    letters = set("".join(words))

    if len(letters) > 10:
        return {}

    leading_letters = {word[0] for word in words}

    # Try all possible digit assignments
    for digits in permutations(range(10), len(letters)):
        mapping = dict(zip(letters, digits))

        # First letter of a word cannot be zero
        if any(mapping[ch] == 0 for ch in leading_letters):
            continue

        # Convert each word into a number
        numbers = [
            int("".join(str(mapping[ch]) for ch in word))
            for word in words
        ]

        # Check whether the equation is correct
        if sum(numbers[:-1]) == numbers[-1]:
            return mapping

    return {}

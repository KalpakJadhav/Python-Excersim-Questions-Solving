
def recite(start, take=1):
    numbers = [
        "no", "one", "two", "three", "four",
        "five", "six", "seven", "eight", "nine", "ten"
    ]

    result = []

    for i in range(take):
        current = start - i
        remaining = current - 1

        bottle = "bottle" if current == 1 else "bottles"
        remaining_bottle = "bottle" if remaining == 1 else "bottles"

        verse = [
            f"{numbers[current].capitalize()} green {bottle} hanging on the wall,",
            f"{numbers[current].capitalize()} green {bottle} hanging on the wall,",
            "And if one green bottle should accidentally fall,",
            f"There'll be {numbers[remaining]} green {remaining_bottle} hanging on the wall."
        ]

        if i > 0:
            result.append("")

        result.extend(verse)

    return result

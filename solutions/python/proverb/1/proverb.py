
def proverb(*words, qualifier=None):
    if not words:
        return []

    result = []

    for first, second in zip(words, words[1:]):
        result.append(f"For want of a {first} the {second} was lost.")

    if qualifier:
        result.append(f"And all for the want of a {qualifier} {words[0]}.")
    else:
        result.append(f"And all for the want of a {words[0]}.")

    return result

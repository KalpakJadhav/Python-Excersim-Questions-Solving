
def can_chain(dominoes):

    if not dominoes:
        return []

    def backtrack(chain, remaining):

        # All dominoes have been used
        if not remaining:
            if chain[-1][1] == chain[0][0]:
                return chain
            return None

        last_number = chain[-1][1]

        for i, (left, right) in enumerate(remaining):

            # Remove the current domino from remaining
            new_remaining = remaining[:i] + remaining[i + 1:]

            # Try normal direction
            if left == last_number:
                result = backtrack(
                    chain + [(left, right)],
                    new_remaining
                )

                if result is not None:
                    return result

            # Try reversed direction
            if right == last_number and left != right:
                result = backtrack(
                    chain + [(right, left)],
                    new_remaining
                )

                if result is not None:
                    return result

        return None

    # Try every domino as the starting piece
    for i, (left, right) in enumerate(dominoes):

        remaining = dominoes[:i] + dominoes[i + 1:]

        # Original direction
        result = backtrack([(left, right)], remaining)

        if result is not None:
            return result

        # Reversed direction
        if left != right:
            result = backtrack([(right, left)], remaining)

            if result is not None:
                return result

    return None

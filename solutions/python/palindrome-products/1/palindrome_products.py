
def largest(max_factor, min_factor=0):
    if min_factor > max_factor:
        raise ValueError("min must be <= max")

    for value in range(max_factor * max_factor,
                       min_factor * min_factor - 1, -1):

        if str(value) != str(value)[::-1]:
            continue

        factors = []
        for i in range(min_factor, max_factor + 1):
            if value % i == 0:
                j = value // i

                if i <= j <= max_factor:
                    factors.append((i, j))

        if factors:
            return value, factors

    return None, []


def smallest(max_factor, min_factor=0):
    if min_factor > max_factor:
        raise ValueError("min must be <= max")

    for value in range(min_factor * min_factor,
                       max_factor * max_factor + 1):

        if str(value) != str(value)[::-1]:
            continue

        factors = []
        for i in range(min_factor, max_factor + 1):
            if i == 0:
                continue

            if value % i == 0:
                j = value // i

                if i <= j <= max_factor:
                    factors.append((i, j))

        if factors:
            return value, factors

    return None, []

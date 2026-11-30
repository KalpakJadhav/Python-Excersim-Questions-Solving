
def sum_of_multiples(limit, multiples):
    total = set()

    for num in multiples:
        if num == 0:
            continue

        for i in range(num, limit, num):
            total.add(i)

    return sum(total)

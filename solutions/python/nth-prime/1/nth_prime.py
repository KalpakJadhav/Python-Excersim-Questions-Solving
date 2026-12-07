
def prime(number):
    if number < 1:
        raise ValueError("there is no zeroth prime")

    count = 0
    n = 2

    while True:
        is_prime = True

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                is_prime = False
                break

        if is_prime:
            count += 1

        if count == number:
            return n

        n += 1

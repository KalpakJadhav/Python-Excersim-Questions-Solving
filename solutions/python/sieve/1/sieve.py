
def primes(limit):
    if limit < 2:
        return []

    # Initially assume every number is prime
    is_prime = [True] * (limit + 1)

    # 0 and 1 are not prime
    is_prime[0] = False
    is_prime[1] = False

    # Sieve of Eratosthenes
    for number in range(2, int(limit ** 0.5) + 1):
        if is_prime[number]:
            for multiple in range(number * number, limit + 1, number):
                is_prime[multiple] = False

    # Collect all prime numbers
    result = []

    for number in range(2, limit + 1):
        if is_prime[number]:
            result.append(number)

    return result

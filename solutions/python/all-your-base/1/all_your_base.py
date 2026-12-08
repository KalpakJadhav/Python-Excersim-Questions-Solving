
def rebase(input_base, digits, output_base):
    if input_base < 2:
        raise ValueError("input base must be >= 2")

    if output_base < 2:
        raise ValueError("output base must be >= 2")

    # Validate input digits.
    for digit in digits:
        if digit < 0 or digit >= input_base:
            raise ValueError(
                "all digits must satisfy 0 <= d < input base"
            )

    # Convert input digits to decimal.
    decimal_value = 0

    for digit in digits:
        decimal_value = decimal_value * input_base + digit

    # Empty input and zero both return [0].
    if decimal_value == 0:
        return [0]

    # Convert decimal to output base.
    result = []

    while decimal_value > 0:
        remainder = decimal_value % output_base
        result.append(remainder)
        decimal_value //= output_base

    result.reverse()

    return result

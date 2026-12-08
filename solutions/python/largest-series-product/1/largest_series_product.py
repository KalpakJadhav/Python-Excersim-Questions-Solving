
def largest_product(series, size):
    # Check for negative span
    if size < 0:
        raise ValueError("span must not be negative")

    # Check for non-digit characters
    if not series.isdigit() and series != "":
        raise ValueError("digits input must only contain digits")

    # Span cannot be greater than the series length
    if size > len(series):
        raise ValueError("span must not exceed string length")

    # Span of 0 has a product of 1
    if size == 0:
        return 1

    products = []

    # Generate all possible adjacent series
    for i in range(len(series) - size + 1):
        digits = series[i:i + size]

        product = 1
        for digit in digits:
            product *= int(digit)

        products.append(product)

    return max(products)

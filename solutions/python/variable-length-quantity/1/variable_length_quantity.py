
def encode(numbers):
    result = []

    for number in numbers:
        if number < 0 or number > 0xFFFFFFFF:
            raise ValueError("number out of range")

        # Extract the 7-bit groups.
        groups = [number & 0x7F]
        number >>= 7

        while number > 0:
            groups.append(number & 0x7F)
            number >>= 7

        # Reverse so the most significant group comes first.
        groups.reverse()

        # Set the continuation bit on every byte except the last.
        for i in range(len(groups) - 1):
            groups[i] |= 0x80

        result.extend(groups)

    return result


def decode(bytes_):
    result = []
    number = 0
    continuation = False

    for byte in bytes_:
        if byte < 0 or byte > 255:
            raise ValueError("byte out of range")

        continuation = (byte & 0x80) != 0

        # Keep the lower 7 bits.
        number = (number << 7) | (byte & 0x7F)

        if not continuation:
            result.append(number)
            number = 0

    # A continuation bit without a final byte means incomplete data.
    if continuation:
        raise ValueError("incomplete sequence")

    return result

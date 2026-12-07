
def encode(plain_text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    reverse = alphabet[::-1]

    table = str.maketrans(alphabet, reverse)

    text = ""

    for char in plain_text.lower():
        if char.isalnum():
            text += char

    encoded = text.translate(table)

    return " ".join(encoded[i:i+5] for i in range(0, len(encoded), 5))


def decode(ciphered_text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    reverse = alphabet[::-1]

    table = str.maketrans(alphabet, reverse)

    text = ""

    for char in ciphered_text.lower():
        if char.isalnum():
            text += char

    return text.translate(table)


import math

def cipher_text(plain_text):
    # Step 1: Normalize the text
    text = ''.join(char.lower() for char in plain_text if char.isalnum())

    if not text:
        return ""

    # Step 2: Find the rectangle dimensions
    length = len(text)
    cols = math.ceil(math.sqrt(length))
    rows = math.ceil(length / cols)

    # Step 3: Read characters column by column
    result = []

    for col in range(cols):
        chunk = ""
        for row in range(rows):
            index = row * cols + col

            if index < length:
                chunk += text[index]
            else:
                chunk += " "

        result.append(chunk)

    # Step 4: Join chunks with spaces
    return " ".join(result)

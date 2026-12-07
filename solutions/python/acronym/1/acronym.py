
import string

def abbreviate(words):
    words = words.replace("-", " ")

    # Remove all punctuation, including underscores
    words = words.translate(str.maketrans("", "", string.punctuation))

    words = words.split()

    result = ""

    for word in words:
        result += word[0].upper()

    return result

import unicodedata


def reverse(text):
    graphemes = [str(g) for g in unicodedata.iter_graphemes(text)]
    return "".join(reversed(graphemes)).rstrip()
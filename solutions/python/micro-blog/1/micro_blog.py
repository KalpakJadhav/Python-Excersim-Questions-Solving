import unicodedata
from itertools import islice


def truncate(text):
    graphemes = islice(unicodedata.iter_graphemes(text), 5)
    return "".join(str(g) for g in graphemes).rstrip()
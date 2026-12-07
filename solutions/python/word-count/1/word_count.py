
import re

def count_words(sentence):
    words = re.findall(r"[a-zA-Z0-9]+(?:'[a-zA-Z0-9]+)*", sentence.lower())

    result = {}

    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1

    return result


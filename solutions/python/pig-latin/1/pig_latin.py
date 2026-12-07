
def translate(text):
    vowels = "aeiou"
    words = text.split()
    result = []

    for word in words:
        i = 0

        if word[0] in vowels or word.startswith(("xr", "yt")):
            i = 0
        else:
            while i < len(word):
                if word[i:i+2] == "qu":
                    i += 2
                    break

                if word[i] in vowels:
                    break

                if word[i] == "y" and i > 0:
                    break

                i += 1

        result.append(word[i:] + word[:i] + "ay")

    return " ".join(result)


def decode(string):
    result = ""
    count = ""

    for char in string:
        if char.isdigit():
            count += char
        else:
            if count:
                result += char * int(count)
            else:
                result += char

            count = ""

    return result


def encode(string):
    if string == "":
        return ""

    result = ""
    count = 1

    for i in range(1, len(string)):
        if string[i] == string[i - 1]:
            count += 1
        else:
            if count > 1:
                result += str(count)

            result += string[i - 1]
            count = 1

    if count > 1:
        result += str(count)

    result += string[-1]

    return result


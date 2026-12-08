
import re


def answer(question):
    # Remove the question's starting and ending words
    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")

    question = question[8:-1]

    # Extract numbers and words
    tokens = re.findall(r"-?\d+|[a-zA-Z]+", question)

    # Check whether the tokens form a valid expression
    if not tokens or not re.fullmatch(
        r"-?\d+( (?:plus|minus|multiplied by|divided by) -?\d+)*",
        question
    ):
        # Distinguish unknown operations from invalid syntax
        if re.search(r"\b(?:plus|minus|multiplied|divided)\b", question):
            if not re.fullmatch(
                r"-?\d+( (?:plus|minus|multiplied by|divided by) -?\d+)*",
                question
            ):
                words = question.split()
                known = {"plus", "minus", "multiplied", "divided", "by"}
                if any(word.isalpha() and word not in known
                       for word in words):
                    raise ValueError("unknown operation")

        elif any(word.isalpha() for word in question.split()):
            raise ValueError("unknown operation")

        raise ValueError("syntax error")

    # Convert tokens into a list of numbers and operations
    tokens = question.split()

    # First token must be a number
    try:
        result = int(tokens[0])
    except ValueError:
        raise ValueError("syntax error")

    i = 1

    while i < len(tokens):
        operation = tokens[i]

        if operation == "plus":
            result += int(tokens[i + 1])
            i += 2

        elif operation == "minus":
            result -= int(tokens[i + 1])
            i += 2

        elif operation == "multiplied":
            if tokens[i + 1] != "by":
                raise ValueError("syntax error")
            result *= int(tokens[i + 2])
            i += 3

        elif operation == "divided":
            if tokens[i + 1] != "by":
                raise ValueError("syntax error")
            divisor = int(tokens[i + 2])
            if divisor == 0:
                raise ValueError("division by zero")
            result //= divisor
            i += 3

        else:
            raise ValueError("unknown operation")

    return result


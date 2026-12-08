
class StackUnderflowError(Exception):
    """Raised when the stack does not contain enough items."""
    pass


def evaluate(input_data):
    stack = []
    definitions = {}

    def is_number(word):
        return word.lstrip("-").isdigit() and word != "-"

    def execute(words):
        for word in words:
            word = word.upper()

            if is_number(word):
                stack.append(int(word))

            elif word in definitions:
                execute(definitions[word])

            elif word in ("+", "-", "*", "/"):
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )

                b = stack.pop()
                a = stack.pop()

                if word == "+":
                    stack.append(a + b)
                elif word == "-":
                    stack.append(a - b)
                elif word == "*":
                    stack.append(a * b)
                else:
                    if b == 0:
                        raise ZeroDivisionError("divide by zero")
                    stack.append(int(a / b))

            elif word == "DUP":
                if len(stack) < 1:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )
                stack.append(stack[-1])

            elif word == "DROP":
                if len(stack) < 1:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )
                stack.pop()

            elif word == "SWAP":
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )
                stack[-1], stack[-2] = stack[-2], stack[-1]

            elif word == "OVER":
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )
                stack.append(stack[-2])

            else:
                raise ValueError("undefined operation")

    for line in input_data:
        tokens = line.split()
        i = 0

        while i < len(tokens):
            token = tokens[i].upper()

            if token == ":":
                if i + 1 >= len(tokens):
                    raise ValueError("illegal operation")

                name = tokens[i + 1].upper()

                # A definition name cannot be a number.
                if is_number(name):
                    raise ValueError("illegal operation")

                definition = []
                i += 2

                while i < len(tokens) and tokens[i] != ";":
                    definition.append(tokens[i].upper())
                    i += 1

                if i >= len(tokens):
                    raise ValueError("illegal operation")

                # Expand previously defined words.
                expanded = []
                for item in definition:
                    if item in definitions:
                        expanded.extend(definitions[item])
                    else:
                        expanded.append(item)

                definitions[name] = expanded

            else:
                execute([token])

            i += 1

    return stack

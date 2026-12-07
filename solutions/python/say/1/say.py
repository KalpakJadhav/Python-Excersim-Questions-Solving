
def say(number):
    if number < 0 or number > 999999999999:
        raise ValueError("input out of range")

    ones = [
        "zero", "one", "two", "three", "four",
        "five", "six", "seven", "eight", "nine",
        "ten", "eleven", "twelve", "thirteen",
        "fourteen", "fifteen", "sixteen",
        "seventeen", "eighteen", "nineteen"
    ]

    tens = [
        "", "", "twenty", "thirty", "forty",
        "fifty", "sixty", "seventy", "eighty", "ninety"
    ]

    def convert(n):
        if n < 20:
            return ones[n]

        elif n < 100:
            if n % 10 == 0:
                return tens[n // 10]
            return tens[n // 10] + "-" + ones[n % 10]

        elif n < 1000:
            result = ones[n // 100] + " hundred"
            if n % 100 != 0:
                result += " " + convert(n % 100)
            return result

        elif n < 1000000:
            result = convert(n // 1000) + " thousand"
            if n % 1000 != 0:
                result += " " + convert(n % 1000)
            return result

        elif n < 1000000000:
            result = convert(n // 1000000) + " million"
            if n % 1000000 != 0:
                result += " " + convert(n % 1000000)
            return result

        else:
            result = convert(n // 1000000000) + " billion"
            if n % 1000000000 != 0:
                result += " " + convert(n % 1000000000)
            return result

    return convert(number)

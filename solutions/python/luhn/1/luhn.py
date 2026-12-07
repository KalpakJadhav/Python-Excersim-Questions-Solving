
class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num

    def valid(self):
        number = self.card_num.replace(" ", "")

        if len(number) <= 1:
            return False

        if not number.isdigit():
            return False

        digits = [int(digit) for digit in number]

        for i in range(len(digits) - 2, -1, -2):
            digits[i] *= 2

            if digits[i] > 9:
                digits[i] -= 9

        return sum(digits) % 10 == 0

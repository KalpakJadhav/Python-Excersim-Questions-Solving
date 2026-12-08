
class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("invalid number of pins")

        if pins < 0 or pins > 10:
            raise ValueError("invalid number of pins")

        # Find the start of the tenth frame.
        index = 0

        for frame in range(9):
            if index >= len(self.rolls):
                self.rolls.append(pins)
                return

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    if self.rolls[index] + pins > 10:
                        raise ValueError("pin count exceeds pins on the lane")
                    self.rolls.append(pins)
                    return
                index += 2

        # Tenth frame.
        tenth = self.rolls[index:]

        if len(tenth) == 0:
            self.rolls.append(pins)
            return

        if len(tenth) == 1:
            first = tenth[0]

            if first != 10 and first + pins > 10:
                raise ValueError("pin count exceeds pins on the lane")

            self.rolls.append(pins)
            return

        if len(tenth) == 2:
            first, second = tenth

            if first == 10:
                if second != 10 and second + pins > 10:
                    raise ValueError("invalid fill balls")

            elif first + second == 10:
                pass

            else:
                raise IndexError(
                    "cannot throw bonus with an open tenth frame"
                )

            self.rolls.append(pins)
            return

        # Tenth frame is already complete.
        raise IndexError("cannot roll after game is over")

    def score(self):
        index = 0

        # Check the first nine frames.
        for frame in range(9):
            if index >= len(self.rolls):
                raise ValueError("game is not yet over")

            if self.rolls[index] == 10:
                index += 1
            else:
                if index + 1 >= len(self.rolls):
                    raise ValueError("game is not yet over")
                index += 2

        # Check the tenth frame.
        tenth = self.rolls[index:]

        if not tenth:
            raise ValueError("game is not yet over")

        first = tenth[0]

        if first == 10:
            if len(tenth) < 3:
                raise ValueError("game is not yet over")

            if tenth[1] != 10 and tenth[1] + tenth[2] > 10:
                raise ValueError("invalid fill balls")

        elif len(tenth) >= 2:
            second = tenth[1]

            if first + second == 10:
                if len(tenth) < 3:
                    raise ValueError("game is not yet over")
            elif len(tenth) != 2:
                raise ValueError("invalid tenth frame")

        else:
            raise ValueError("game is not yet over")

        # Calculate the first nine frames.
        total = 0
        index = 0

        for frame in range(9):
            if self.rolls[index] == 10:
                total += (
                    10
                    + self.rolls[index + 1]
                    + self.rolls[index + 2]
                )
                index += 1

            elif self.rolls[index] + self.rolls[index + 1] == 10:
                total += 10 + self.rolls[index + 2]
                index += 2

            else:
                total += self.rolls[index] + self.rolls[index + 1]
                index += 2

        # Add the tenth frame.
        total += sum(tenth)

        return total

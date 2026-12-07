
YACHT = "yacht"
ONES = "ones"
TWOS = "twos"
THREES = "threes"
FOURS = "fours"
FIVES = "fives"
SIXES = "sixes"
FULL_HOUSE = "full house"
FOUR_OF_A_KIND = "four of a kind"
LITTLE_STRAIGHT = "little straight"
BIG_STRAIGHT = "big straight"
CHOICE = "choice"


def score(dice, category):

    total = sum(dice)

    # Count occurrences of each dice value
    counts = [dice.count(i) for i in range(1, 7)]

    # Yacht
    if category == YACHT:
        return 50 if 5 in counts else 0

    # Numbers
    elif category == ONES:
        return dice.count(1) * 1
    elif category == TWOS:
        return dice.count(2) * 2
    elif category == THREES:
        return dice.count(3) * 3
    elif category == FOURS:
        return dice.count(4) * 4
    elif category == FIVES:
        return dice.count(5) * 5
    elif category == SIXES:
        return dice.count(6) * 6

    # Full House
    elif category == FULL_HOUSE:
        if sorted(counts, reverse=True)[:2] == [3, 2]:
            return total
        return 0

    # Four of a Kind
    elif category == FOUR_OF_A_KIND:
        for number in range(1, 7):
            if dice.count(number) >= 4:
                return number * 4
        return 0

    # Little Straight
    elif category == LITTLE_STRAIGHT:
        return 30 if set(dice) == {1, 2, 3, 4, 5} else 0

    # Big Straight
    elif category == BIG_STRAIGHT:
        return 30 if set(dice) == {2, 3, 4, 5, 6} else 0

    # Choice
    elif category == CHOICE:
        return total

    return 0


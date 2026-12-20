import random
from calendar import isleap
from datetime import date

_MONTH_LENGTHS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  # no leap years
_BIRTHDAYS = [
    (month, day)
    for month, length in enumerate(_MONTH_LENGTHS, start=1)
    for day in range(1, length + 1)
]  # exactly 365 (month, day) pairs
_NON_LEAP_YEARS = [y for y in range(1900, 2101) if not isleap(y)]


def _month_day(value):
    """Return (month, day) for a date object or an ISO 'YYYY-MM-DD' string."""
    if isinstance(value, str):
        value = date.fromisoformat(value)
    return (value.month, value.day)


def shared_birthday(birthdates):
    """Return True if at least two birthdates fall on the same month and day."""
    birthdays = [_month_day(d) for d in birthdates]
    return len(set(birthdays)) < len(birthdays)


def random_birthdates(number):
    """Return `number` random birthdates, uniform over 365 birthdays, never in a leap year."""
    result = []
    for _ in range(number):
        month, day = random.choice(_BIRTHDAYS)
        year = random.choice(_NON_LEAP_YEARS)
        result.append(date(year, month, day))
    return result


def estimated_probability_of_shared_birthday(number):
    """Probability (as a percentage, 6 decimals) that two of `number` people share a birthday."""
    if number > 365:
        return 100.0
    no_share = 1.0
    for i in range(number):
        no_share *= (365 - i) / 365
    return round((1 - no_share) * 100, 6)
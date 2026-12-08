
# -*- coding: utf-8 -*-

from datetime import datetime


class LedgerEntry:
    def __init__(self):
        self.date = None
        self.description = None
        self.change = None


def create_entry(date, description, change):
    entry = LedgerEntry()
    entry.date = datetime.strptime(date, "%Y-%m-%d")
    entry.description = description
    entry.change = change
    return entry


def format_description(description):
    """Format description to exactly 25 characters."""
    if len(description) > 25:
        return description[:22] + "..."

    return description.ljust(25)


def format_date(entry, locale):
    """Format date according to the selected locale."""
    if locale == "en_US":
        return entry.date.strftime("%m/%d/%Y")

    return entry.date.strftime("%d-%m-%Y")


def format_change(change, currency, locale):
    """Format the monetary amount according to currency and locale."""

    symbol = "$" if currency == "USD" else "€"

    amount = abs(change)
    major = amount // 100
    cents = amount % 100

    if locale == "en_US":
        number = f"{major:,}.{cents:02d}"

        if change < 0:
            result = f"({symbol}{number})"
        else:
            result = f"{symbol}{number} "

    else:
        major = f"{major:,}".replace(",", ".")
        number = f"{major},{cents:02d}"

        sign = "-" if change < 0 else ""
        result = f"{symbol} {sign}{number} "

    return result.rjust(13)


def format_entries(currency, locale, entries):

    if locale == "en_US":
        header = (
            "Date" + " " * 7
            + "| Description" + " " * 15
            + "| Change" + " " * 7
        )

    elif locale == "nl_NL":
        header = (
            "Datum" + " " * 6
            + "| Omschrijving" + " " * 14
            + "| Verandering" + " " * 2
        )

    else:
        return None

    table = header

    # Sort entries by date, amount, and description.
    sorted_entries = sorted(
        entries,
        key=lambda entry: (
            entry.date,
            entry.change,
            entry.description
        )
    )

    for entry in sorted_entries:

        date = format_date(entry, locale)
        description = format_description(entry.description)
        change = format_change(entry.change, currency, locale)

        table += (
            "\n"
            + date
            + " | "
            + description
            + " | "
            + change
        )

    return table


# Refactoring log:
# 1. Replaced manual sorting with sorted().
# 2. Created separate date formatting function.
# 3. Created separate description formatting function.
# 4. Combined USD and EUR formatting into one function.
# 5. Used string formatting instead of manual concatenation.
# 6. Removed repeated code and improved readability.

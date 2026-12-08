
from datetime import datetime, timedelta
import calendar


def delivery_date(start, description):
    # Convert input string to datetime.
    start = datetime.fromisoformat(start)

    # NOW: two hours after meeting starts.
    if description == "NOW":
        result = start + timedelta(hours=2)

    # ASAP
    elif description == "ASAP":
        if start.hour < 13:
            result = start.replace(
                hour=17, minute=0, second=0, microsecond=0
            )
        else:
            result = start + timedelta(days=1)
            result = result.replace(
                hour=13, minute=0, second=0, microsecond=0
            )

    # EOW
    elif description == "EOW":
        weekday = start.weekday()

        if weekday <= 2:
            days = 4 - weekday
            result = start + timedelta(days=days)
            result = result.replace(
                hour=17, minute=0, second=0, microsecond=0
            )
        else:
            days = 6 - weekday
            result = start + timedelta(days=days)
            result = result.replace(
                hour=20, minute=0, second=0, microsecond=0
            )

    # N-th month
    elif description.endswith("M"):
        month = int(description[:-1])
        year = start.year

        if month <= start.month:
            year += 1

        result = datetime(year, month, 1)

        # Find first workday.
        while result.weekday() >= 5:
            result += timedelta(days=1)

        result = result.replace(hour=8)

    # N-th quarter
    elif description.startswith("Q"):
        quarter = int(description[1:])
        last_month = quarter * 3
        year = start.year

        if quarter * 3 < start.month:
            year += 1

        # Find last day of quarter.
        last_day = calendar.monthrange(year, last_month)[1]

        result = datetime(year, last_month, last_day)

        # Find last workday.
        while result.weekday() >= 5:
            result -= timedelta(days=1)

        result = result.replace(hour=8)

    # Return formatted string.
    return result.strftime("%Y-%m-%dT%H:%M:%S")

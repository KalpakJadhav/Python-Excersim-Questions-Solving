COLORS = ["black", "brown", "red", "orange", "yellow",
          "green", "blue", "violet", "grey", "white"]

TOLERANCE = {
    "grey": "0.05",
    "violet": "0.1",
    "blue": "0.25",
    "green": "0.5",
    "brown": "1",
    "red": "2",
    "gold": "5",
    "silver": "10",
}

UNITS = [(10**9, "gigaohms"), (10**6, "megaohms"), (10**3, "kiloohms")]


def _format_ohms(value):
    for divisor, name in UNITS:
        if value >= divisor:
            whole, rem = divmod(value, divisor)
            text = str(whole)
            if rem:
                frac = str(rem).zfill(len(str(divisor)) - 1).rstrip("0")
                text += "." + frac
            return f"{text} {name}"
    return f"{value} ohms"


def label_decoder(colors):
    if len(colors) == 1:
        return "0 ohms"

    if len(colors) == 4:
        digits, multiplier, tolerance = colors[:2], colors[2], colors[3]
    else:  # 5 bands
        digits, multiplier, tolerance = colors[:3], colors[3], colors[4]

    number = int("".join(str(COLORS.index(c)) for c in digits))
    value = number * 10 ** COLORS.index(multiplier)

    return f"{_format_ohms(value)} ±{TOLERANCE[tolerance]}%"
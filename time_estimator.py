"""Illustrative exhaustive search-space mathematics."""

CHARSETS = {"digits": 10, "lower": 26, "letters": 52,
            "alnum": 62, "symbols": 94}


def estimate(charset, length):
    if charset not in CHARSETS or not 1 <= length <= 32:
        raise ValueError("Choose digits, lower, letters, alnum or symbols; length 1–32.")

    combinations = CHARSETS[charset] ** length

    # Fixed hypothetical classroom rate, not a real hardware benchmark.
    return combinations, combinations / 1000

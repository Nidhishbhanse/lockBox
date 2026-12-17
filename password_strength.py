"""A basic educational strength assessment, not a security guarantee."""


def analyze_password(sample):
    if not sample:
        raise ValueError("Enter a fictional sample password.")

    groups = sum((any(c.islower() for c in sample),
                  any(c.isupper() for c in sample),
                  any(c.isdigit() for c in sample),
                  any(not c.isalnum() for c in sample)))

    predictable = (sample.lower() in {"password", "password123", "123456", "qwerty", "lockbox"}
                   or len(set(sample)) <= 2 or sample.isdigit())

    if len(sample) < 8 or predictable:
        rating = "WEAK"
    elif len(sample) < 15:
        rating = "MODERATE"
    else:
        rating = "POTENTIALLY STRONG"

    return rating, len(sample), groups, predictable

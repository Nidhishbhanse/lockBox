"""Fixed, synthetic PIN classroom simulation; no external targets."""


def simulate():
    sample_pin = "0248"

    # Model sequential guesses without accepting a real password or hash.
    attempts = int(sample_pin) + 1

    return sample_pin, attempts, 10000

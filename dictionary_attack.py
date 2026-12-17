"""Fixed fictional dictionary demonstration; no external targets."""


def simulate():
    samples = ("lab-apple", "lab-river", "lab-moon", "lab-cloud")
    target = "lab-moon"

    return target, samples.index(target) + 1, len(samples)

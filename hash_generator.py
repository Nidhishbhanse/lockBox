"""Hash demonstrations; use sample text, not actual passwords."""
import hashlib

ALGORITHMS = ("md5", "sha1", "sha256")


def generate_hash(text, algorithm="sha256"):
    if algorithm not in ALGORITHMS:
        raise ValueError("Choose md5, sha1 or sha256.")

    return hashlib.new(algorithm, text.encode("utf-8")).hexdigest()


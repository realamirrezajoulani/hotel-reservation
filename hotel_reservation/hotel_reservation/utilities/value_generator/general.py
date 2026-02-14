from string import digits, ascii_uppercase, ascii_lowercase
from secrets import randbelow


ALPHABET = digits + ascii_uppercase + ascii_lowercase
BASE = len(ALPHABET)


def __encode_base62(num: int, length: int) -> str:
    out = []
    for _ in range(length):
        out.append(ALPHABET[num % BASE])
        num //= BASE
    
    return ''.join(reversed(out))


def _generate_short_id(length: int) -> str:
    max_val = BASE ** length
    n = randbelow(max_val)

    return __encode_base62(n, length)

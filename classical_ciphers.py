ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _is_letter(ch):
    return ch.isascii() and ch.isalpha()


def caesar_encrypt(message, shift):
    result = []
    for ch in message:
        if _is_letter(ch):
            x = ord(ch.upper()) - ord("A")
            result.append(ALPHABET[(x + shift) % 26])
        else:
            result.append(ch)
    return "".join(result)


def caesar_decrypt(message, shift):
    return caesar_encrypt(message, -shift)


def _check_alphabet(cipher_alphabet):
    if (not isinstance(cipher_alphabet, str)
            or len(cipher_alphabet) != 26
            or set(cipher_alphabet.upper()) != set(ALPHABET)):
        raise ValueError("cipher_alphabet must be a permutation of A-Z")
    return cipher_alphabet.upper()


def substitute(message, cipher_alphabet):
    cipher_alphabet = _check_alphabet(cipher_alphabet)
    table = dict(zip(ALPHABET, cipher_alphabet))
    return "".join(
        table[ch.upper()] if _is_letter(ch) else ch for ch in message
    )


def substitute_decrypt(message, cipher_alphabet):
    cipher_alphabet = _check_alphabet(cipher_alphabet)
    inverse = dict(zip(cipher_alphabet, ALPHABET))
    return "".join(
        inverse[ch.upper()] if _is_letter(ch) else ch for ch in message
    )


def _key_shifts(key):
    shifts = [ord(ch.upper()) - ord("A") for ch in key if _is_letter(ch)]
    if not shifts:
        raise ValueError("key must contain at least one letter")
    return shifts


def vigenere_encrypt(message, key):
    shifts = _key_shifts(key)
    result = []
    i = 0
    for ch in message:
        if _is_letter(ch):
            x = ord(ch.upper()) - ord("A")
            result.append(ALPHABET[(x + shifts[i % len(shifts)]) % 26])
            i += 1
        else:
            result.append(ch)
    return "".join(result)


def vigenere_decrypt(message, key):
    shifts = _key_shifts(key)
    result = []
    i = 0
    for ch in message:
        if _is_letter(ch):
            y = ord(ch.upper()) - ord("A")
            result.append(ALPHABET[(y - shifts[i % len(shifts)]) % 26])
            i += 1
        else:
            result.append(ch)
    return "".join(result)


if __name__ == "__main__":
    sub_key = "QWERTYUIOPASDFGHJKLZXCVBNM"
    print("A1.1 Caesar   HELLO, shift 3   ->", caesar_encrypt("HELLO", 3))
    print("A2.1 Subst.   HELLO            ->", substitute("HELLO", sub_key))
    print("A3.1 Vigenere HELLO, key KEY   ->", vigenere_encrypt("HELLO", "KEY"))
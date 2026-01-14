from __future__ import annotations

from typing import Optional


class ShiftDescriptor:
    def __init__(self, default: int = 0):
        self.default = default
        self.private_name = ""

    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, self.default)

    def __set__(self, instance, value):
        if not isinstance(value, int):
            raise TypeError("shift должен быть int")
        if value < 0:
            raise ValueError("shift не может быть отрицательным")
        setattr(instance, self.private_name, value)


class AlphabetDescriptor:
    def __init__(self, default: str):
        self.default = default
        self.private_name = ""

    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, self.default)

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise TypeError("alphabet должен быть строкой")
        value = value.strip()
        if not value:
            raise ValueError("alphabet не может быть пустым")
        if len(set(value)) != len(value):
            raise ValueError("alphabet не должен содержать повторяющиеся символы")
        setattr(instance, self.private_name, value)


def _shift_char(ch: str, alphabet: str, shift: int) -> str:
    idx = alphabet.find(ch)
    if idx == -1:
        return ch
    n = len(alphabet)
    return alphabet[(idx + shift) % n]


def _atbash_char(ch: str, alphabet: str) -> str:

    idx = alphabet.find(ch)
    if idx == -1:
        return ch
    n = len(alphabet)
    return alphabet[n - 1 - idx]


class CaesarCipher:

    shift = ShiftDescriptor(default=3)

    alphabet_lower = AlphabetDescriptor("abcdefghijklmnopqrstuvwxyz")
    alphabet_upper = AlphabetDescriptor("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    alphabet_ru_lower = AlphabetDescriptor("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
    alphabet_ru_upper = AlphabetDescriptor("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ")

    def __init__(self, shift: int = 3):
        self.shift = shift

    def encrypt(self, text: str) -> str:
        res = []
        s = self.shift

        for ch in text:
            if ch in self.alphabet_lower:
                res.append(_shift_char(ch, self.alphabet_lower, s))
            elif ch in self.alphabet_upper:
                res.append(_shift_char(ch, self.alphabet_upper, s))
            elif ch in self.alphabet_ru_lower:
                res.append(_shift_char(ch, self.alphabet_ru_lower, s))
            elif ch in self.alphabet_ru_upper:
                res.append(_shift_char(ch, self.alphabet_ru_upper, s))
            else:
                res.append(ch)

        return "".join(res)

    def decrypt(self, text: str) -> str:
        res = []
        s = self.shift

        for ch in text:
            if ch in self.alphabet_lower:
                res.append(_shift_char(ch, self.alphabet_lower, -s))
            elif ch in self.alphabet_upper:
                res.append(_shift_char(ch, self.alphabet_upper, -s))
            elif ch in self.alphabet_ru_lower:
                res.append(_shift_char(ch, self.alphabet_ru_lower, -s))
            elif ch in self.alphabet_ru_upper:
                res.append(_shift_char(ch, self.alphabet_ru_upper, -s))
            else:
                res.append(ch)

        return "".join(res)


class AtbashCipher:
    alphabet_lower = AlphabetDescriptor("abcdefghijklmnopqrstuvwxyz")
    alphabet_upper = AlphabetDescriptor("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    alphabet_ru_lower = AlphabetDescriptor("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
    alphabet_ru_upper = AlphabetDescriptor("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ")

    def encrypt(self, text: str) -> str:
        res = []
        for ch in text:
            if ch in self.alphabet_lower:
                res.append(_atbash_char(ch, self.alphabet_lower))
            elif ch in self.alphabet_upper:
                res.append(_atbash_char(ch, self.alphabet_upper))
            elif ch in self.alphabet_ru_lower:
                res.append(_atbash_char(ch, self.alphabet_ru_lower))
            elif ch in self.alphabet_ru_upper:
                res.append(_atbash_char(ch, self.alphabet_ru_upper))
            else:
                res.append(ch)
        return "".join(res)

    def decrypt(self, text: str) -> str:
        return self.encrypt(text)


if __name__ == "__main__":
    caesar = CaesarCipher(shift=5)
    msg = "Идет бычок качается"
    enc = caesar.encrypt(msg)
    dec = caesar.decrypt(enc)
    print("Caesar")
    print("orig:", msg)
    print("enc :", enc)
    print("dec :", dec)

    atb = AtbashCipher()
    enc2 = atb.encrypt(msg)
    dec2 = atb.decrypt(enc2)
    print("\nAtbash")
    print("orig:", msg)
    print("enc :", enc2)
    print("dec :", dec2)

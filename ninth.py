class DecimalConverter:

    def __init__(self, value: int | str) -> None:
        if isinstance(value, bool):
            raise TypeError("Číslo musí být typu int nebo str, nikoliv bool.")
        if isinstance(value, int):
            self.value = value
        elif isinstance(value, str):
            self.value = int(value.strip())
        else:
            raise TypeError("Číslo musí být typu int nebo str.")

        if self.value < 0:
            raise ValueError("Funkce podporuje pouze nezáporná čísla.")

    def to_binary(self) -> str:
        if self.value == 0:
            return "0"

        num = self.value
        bits: list[str] = []
        while num > 0:
            bits.append(str(num % 2))
            num //= 2

        return "".join(reversed(bits))


def dec_to_bin(cislo: int | str) -> str:
    return DecimalConverter(cislo).to_binary()


def test_bin_to_dec():
    assert dec_to_bin("0") == "0"
    assert dec_to_bin(1) == "1"
    assert dec_to_bin("100") == "1100100"
    assert dec_to_bin(101) == "1100101"
    assert dec_to_bin(127) == "1111111"
    assert dec_to_bin("128") == "10000000"
    assert dec_to_bin(167) == "10100111"
    assert dec_to_bin("167") == "10100111"

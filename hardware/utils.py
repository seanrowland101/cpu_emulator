"""
Bit-Conversion & Formatting Helpers (LSB-First)

Convention:
    Index 0 is the Least Significant Bit (2^0 = 1).
    Index 7 is the Most Significant Bit (2^7 = 128).
    Example: 5 -> [1, 0, 1, 0, 0, 0, 0, 0]

Rule: Only import these helpers in `tests/` and `main.py` so your virtual
hardware never relies on Python math under the hood.
"""


def int_to_bits(value: int, width: int = 8) -> list[int]:
    """
    Convert a non-negative integer into an LSB-first list of `width` bits.
    Wraps automatically to `width` bits (e.g., 256 -> [0, 0, 0, 0, 0, 0, 0, 0]).

    Example:
        int_to_bits(5, width=8) -> [1, 0, 1, 0, 0, 0, 0, 0]
        int_to_bits(2, width=2) -> [0, 1]
    """
    return [(value >> i) & 1 for i in range(width)]


def bits_to_int(bits: list[int]) -> int:
    """
    Convert an LSB-first list of bits back into an unsigned integer.

    Example:
        bits_to_int([1, 0, 1, 0, 0, 0, 0, 0]) -> 5
        bits_to_int([0, 1]) -> 2
    """
    return sum(bit * 2**i for i, bit in enumerate(bits))


def bits_to_signed_int(bits: list[int]) -> int:
    """
    Convert an 8-bit LSB-first two's complement list into a signed integer (-128 to 127).
    Hint: If the sign bit (bits[7]) is 1, subtract 256 from the unsigned value.

    Example:
        bits_to_signed_int([1, 1, 1, 1, 1, 1, 1, 1]) -> -1
        bits_to_signed_int([0, 0, 0, 0, 0, 0, 0, 1]) -> -128
    """
    return bits_to_int(bits) - 256 * bits[7]


def format_byte(bits: list[int]) -> str:
    """
    Format an LSB-first bit list as a human-readable MSB-first binary string
    for terminal debugging (e.g., [1, 0, 1, 0, 0, 0, 0, 0] -> "0b00000101").
    """
    return "0b" + "".join(str(bit) for bit in reversed(bits))

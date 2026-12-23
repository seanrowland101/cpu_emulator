"""
Phase 2: Byte Logic & Signal Routing (LSB-First)

Convention:
    Index 0 is the Least Significant Bit (2^0 = 1).
    Index 7 is the Most Significant Bit (2^7 = 128).

Rule: Build everything here strictly using your Phase 1 gates from
`hardware.gates` and other functions in this file. Do not use Python's
`and`, `or`, `not`, `if`, or bitwise operators (`&`, `|`, `^`).
"""

from hardware.gates import and_gate, nand, nor_gate, not_gate, or_gate, xnor_gate, xor_gate


# ---------------------------------------------------------------------------
# 1. Byte-Wide Logic Gates
# ---------------------------------------------------------------------------

def byte_not(a: list[int]) -> list[int]:
    """Invert every bit in an 8-bit list."""
    return [not_gate(a[i]) for i in range(8)]


def byte_and(a: list[int], b: list[int]) -> list[int]:
    """Bitwise AND across two 8-bit lists."""
    return [and_gate(a[i], b[i]) for i in range(8)]


def byte_or(a: list[int], b: list[int]) -> list[int]:
    """Bitwise OR across two 8-bit lists."""
    return [or_gate(a[i], b[i]) for i in range(8)]


def byte_xor(a: list[int], b: list[int]) -> list[int]:
    """Bitwise XOR across two 8-bit lists."""
    return [xor_gate(a[i], b[i]) for i in range(8)]


def or_8_way(bits: list[int]) -> int:
    """
    8-input OR gate.
    Returns 1 if ANY bit in the 8-bit list is 1, else 0.
    """
    # A tree of 2-input OR gates: 8 wires -> 4 -> 2 -> 1
    or_01 = or_gate(bits[0], bits[1])
    or_23 = or_gate(bits[2], bits[3])
    or_45 = or_gate(bits[4], bits[5])
    or_67 = or_gate(bits[6], bits[7])
    or_0123 = or_gate(or_01, or_23)
    or_4567 = or_gate(or_45, or_67)
    return or_gate(or_0123, or_4567)


# ---------------------------------------------------------------------------
# 2. Multiplexers & Demultiplexers
# ---------------------------------------------------------------------------

def mux_1_bit(a: int, b: int, sel: int) -> int:
    """
    1-bit 2-to-1 Multiplexer.
    Outputs `a` when sel == 0; outputs `b` when sel == 1.
    """
    a_passed = and_gate(a, not_gate(sel))
    b_passed = and_gate(b, sel)
    return or_gate(a_passed, b_passed)


def mux_8_bit(a: list[int], b: list[int], sel: int) -> list[int]:
    """
    8-bit 2-to-1 Multiplexer.
    Outputs byte `a` when sel == 0; outputs byte `b` when sel == 1.
    """
    return [mux_1_bit(a[i], b[i], sel) for i in range(8)]


def demux_1_bit(inp: int, sel: int) -> tuple[int, int]:
    """
    1-bit 1-to-2 Demultiplexer.
    Routes `inp` to the first output when sel == 0, or the second when sel == 1.
    Returns (out_0, out_1).
    """
    out_0 = and_gate(inp, not_gate(sel))
    out_1 = and_gate(inp, sel)
    return out_0, out_1


# ---------------------------------------------------------------------------
# 3. Decoders (LSB-First Selector Inputs)
# ---------------------------------------------------------------------------

def decoder_2_bit(sel: list[int]) -> list[int]:
    """
    2-to-4 Line Decoder (LSB-first: sel = [sel_0, sel_1]).
    Returns a 4-item list where only the selected index is 1:
        [0, 0] (0) -> [1, 0, 0, 0]
        [1, 0] (1) -> [0, 1, 0, 0]
        [0, 1] (2) -> [0, 0, 1, 0]
        [1, 1] (3) -> [0, 0, 0, 1]
    """
    not_0 = not_gate(sel[0])
    not_1 = not_gate(sel[1])
    return [
        and_gate(not_0, not_1),    # 0
        and_gate(sel[0], not_1),   # 1
        and_gate(not_0, sel[1]),   # 2
        and_gate(sel[0], sel[1]),  # 3
    ]


def decoder_3_bit(sel: list[int]) -> list[int]:
    """
    3-to-8 Line Decoder (LSB-first: sel = [sel_0, sel_1, sel_2]).
    Returns an 8-item list where only the selected index (0..7) is 1.
    """
    # Decode the low two bits, then sel[2] (worth 4) steers each line to the
    # lower half (0-3) or the upper half (4-7).
    line_0, line_1, line_2, line_3 = decoder_2_bit([sel[0], sel[1]])
    out_0, out_4 = demux_1_bit(line_0, sel[2])
    out_1, out_5 = demux_1_bit(line_1, sel[2])
    out_2, out_6 = demux_1_bit(line_2, sel[2])
    out_3, out_7 = demux_1_bit(line_3, sel[2])
    return [out_0, out_1, out_2, out_3, out_4, out_5, out_6, out_7]

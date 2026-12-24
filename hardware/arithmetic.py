"""
Phase 3: Arithmetic (LSB-First)

Convention:
    Index 0 is the Least Significant Bit (2^0 = 1).
    Index 7 is the Most Significant Bit (2^7 = 128).

Rule: Build everything here strictly using your Phase 1 gates from
`hardware.gates`, your Phase 2 components from `hardware.routing`, and other
functions in this file. Do not use Python's `and`, `or`, `not`, `if`,
arithmetic (`+`, `-`), or bitwise operators (`&`, `|`, `^`).
"""

from hardware.gates import and_gate, or_gate, xor_gate
from hardware.routing import byte_and, byte_not, byte_or, decoder_3_bit


# ---------------------------------------------------------------------------
# 1. Adders
# ---------------------------------------------------------------------------

def half_adder(a: int, b: int) -> tuple[int, int]:
    """Add two bits. Returns (sum, carry)."""
    s=xor_gate(a,b)
    c=and_gate(a,b)
    return(s,c)


def full_adder(a: int, b: int, carry_in: int) -> tuple[int, int]:
    """Add two bits plus a carry from the previous column. Returns (sum, carry_out)."""
    sum1, carry1 = half_adder(a, b)
    sum2, carry2 = half_adder(sum1, carry_in)
    carry_out = or_gate(carry1, carry2)
    return sum2, carry_out


def adder_8_bit(a: list[int], b: list[int], carry_in: int) -> tuple[list[int], int]:
    """
    Add two 8-bit lists plus a carry-in.
    Returns (sum_bits, carry_out), where sum_bits is an 8-bit list.
    """
    result = []
    carry = carry_in
    for i in range(8):
        sum_i, carry = full_adder(a[i], b[i], carry)
        result.append(sum_i)
    return result, carry


def subtractor_8_bit(a: list[int], b: list[int]) -> tuple[list[int], int]:
    """
    Subtract 8-bit list b from 8-bit list a (a - b).
    Returns (difference, carry_out), where difference is an 8-bit list.
    carry_out is 1 when a >= b (unsigned), else 0.
    """
    return adder_8_bit(a, byte_not(b), 1)


# ---------------------------------------------------------------------------
# 2. Arithmetic Logic Unit (ALU)
# ---------------------------------------------------------------------------

def gate_byte(byte: list[int], enable: int) -> list[int]:
    """
    Pass or block a whole 8-bit list with one wire.
    Returns `byte` unchanged when enable == 1; returns all zeros when enable == 0.
    """
    result = []
    for i in range(8):
        result.append(and_gate(byte[i], enable))
    return result


def alu(a: list[int], b: list[int], opcode: list[int]) -> list[int]:
    """
    Arithmetic Logic Unit: returns the 8-bit result of one operation on a and b.
    `opcode` is 3 bits, LSB-first (opcode = [op_0, op_1, op_2]):
        [0, 0, 0] (0) -> a OR b
        [1, 0, 0] (1) -> a NAND b
        [0, 1, 0] (2) -> a NOR b
        [1, 1, 0] (3) -> a AND b
        [0, 0, 1] (4) -> a ADD b
        [1, 0, 1] (5) -> a SUB b
        [0, 1, 1] (6) -> unused, all zeros
        [1, 1, 1] (7) -> unused, all zeros
    """
    # Stage 1: compute all six results
    or_result = byte_or(a, b)
    nand_result = byte_not(byte_and(a, b))
    nor_result = byte_not(byte_or(a, b))
    and_result = byte_and(a, b)
    add_result, _ = adder_8_bit(a, b, 0)
    sub_result, _ = subtractor_8_bit(a, b)

    # Stage 2: decode the opcode into its wires
    wires = decoder_3_bit(opcode)

    # Stage 3: gate each result with its own wire
    or_gated = gate_byte(or_result, wires[0])
    nand_gated = gate_byte(nand_result, wires[1])
    nor_gated = gate_byte(nor_result, wires[2])
    and_gated = gate_byte(and_result, wires[3])
    add_gated = gate_byte(add_result, wires[4])
    sub_gated = gate_byte(sub_result, wires[5])
    # Stage 4: OR them together and return the answer
    result = byte_or(or_gated, nand_gated)
    result = byte_or(result, nor_gated)
    result = byte_or(result,and_gated)
    result = byte_or(result,add_gated)
    result = byte_or(result,sub_gated) 
    return result

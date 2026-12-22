"""
Phase 1: Single-Bit Logic Gates

Rule: Only `nand` may use Python's built-in logic (`not`, `and`, `or`) or
arithmetic. Every other gate must be wired strictly using `nand` and the
gates built above it. All inputs and outputs are strictly 0 or 1.
"""


def nand(a: int, b: int) -> int:
    """
    Foundational NAND gate.
    Returns 0 only when both inputs are 1; otherwise returns 1.

    Truth table:
        (0, 0) -> 1
        (0, 1) -> 1
        (1, 0) -> 1
        (1, 1) -> 0
    """
    return int(not (a and b))


def not_gate(a: int) -> int:
    """
    Inverter (NOT gate).
    Returns the opposite of input `a`.

    Truth table:
        (0) -> 1
        (1) -> 0
    """
    return nand(a, a)


def and_gate(a: int, b: int) -> int:
    """
    AND gate.
    Returns 1 only when both inputs are 1.

    Truth table:
        (0, 0) -> 0
        (0, 1) -> 0
        (1, 0) -> 0
        (1, 1) -> 1
    """
    return not_gate(nand(a,b))


def or_gate(a: int, b: int) -> int:
    """
    OR gate.
    Returns 1 if at least one input is 1.

    Truth table:
        (0, 0) -> 0
        (0, 1) -> 1
        (1, 0) -> 1
        (1, 1) -> 1
    """
    return(nand(not_gate(a), not_gate(b)))
    


def nor_gate(a: int, b: int) -> int:
    """
    NOR gate.
    Returns 1 only when both inputs are 0.

    Truth table:
        (0, 0) -> 1
        (0, 1) -> 0
        (1, 0) -> 0
        (1, 1) -> 0
    """
    return not_gate(or_gate(a, b))


def xor_gate(a: int, b: int) -> int:
    """
    Exclusive OR (XOR) gate.
    Returns 1 only when the two inputs are different.

    Truth table:
        (0, 0) -> 0
        (0, 1) -> 1
        (1, 0) -> 1
        (1, 1) -> 0
    """
    f_1 = nand(a, b)
    f_2 = or_gate(a, b)
    return and_gate(f_1, f_2)


def xnor_gate(a: int, b: int) -> int:
    """
    Exclusive NOR (XNOR) gate.
    Returns 1 only when the two inputs are identical.

    Truth table:
        (0, 0) -> 1
        (0, 1) -> 0
        (1, 0) -> 0
        (1, 1) -> 1
    """
    return not_gate(xor_gate(a, b))

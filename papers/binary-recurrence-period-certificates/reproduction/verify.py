"""Check public polynomial quotient certificates over GF(2)."""


def residue_cycle(polynomial):
    degree = polynomial.bit_length() - 1
    high_bit = 1 << degree
    residue, visited = 1, set()

    while residue and residue not in visited:
        visited.add(residue)
        residue <<= 1
        if residue & high_bit:
            residue ^= polynomial

    return len(visited), residue


def require(condition, message):
    if not condition:
        raise SystemExit(message)


cases = [(0b10011, 15), (0b100101, 31), (0b1000011, 63),
         (0b10000011, 127), (0b100011101, 255)]
for polynomial, period in cases:
    degree = polynomial.bit_length() - 1
    require(period == (1 << degree) - 1, "incorrect reference period")
    require(residue_cycle(polynomial) == (period, 1), f"certificate failed for degree {degree}")
    print(f"degree={degree} period={period} ones={(period + 1) // 2}")

for polynomial, expected_order in [(0b10101, 6), (0b11111, 5)]:
    observed = residue_cycle(polynomial)
    require(observed == (expected_order, 1), "unexpected negative-control cycle")
    require(observed != (15, 1), "accepted a nonprimitive polynomial")
print("RECURRENCE_CERTIFICATES_PASS 5/5 negative_controls=2/2")

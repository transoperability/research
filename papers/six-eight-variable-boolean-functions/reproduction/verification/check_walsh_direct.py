"""Direct Walsh and ANF audit for the sealed eight-variable examples.

For these small tables, literal sums are cheap enough to check every
frequency. The source module supplies the example tables and the fast
Walsh transform used for comparison.
"""

from collections import Counter
from pathlib import Path
from runpy import run_path


SOURCE = Path(__file__).with_name("verify_boolean_8var_frontier.py")


def walsh_direct(table):
    return [
        sum(1 - 2 * (bit ^ (bin(x & u).count("1") % 2)) for x, bit in enumerate(table))
        for u in range(len(table))
    ]


def anf_coefficient(table, mask):
    bit = table[0]
    subset = mask
    while subset:
        bit ^= table[subset]
        subset = (subset - 1) & mask
    return bit


def affine_dimension(points):
    if not points:
        return -1
    origin = points[0]
    pivots = {}
    for point in points[1:]:
        row = point ^ origin
        while row:
            lead = row.bit_length()
            if lead not in pivots:
                pivots[lead] = row
                break
            row ^= pivots[lead]
    return len(pivots)


def profile(table, spectrum):
    order = min(bin(u).count("1") for u, value in enumerate(spectrum) if value) - 1
    nonlinearity = (len(table) - max(map(abs, spectrum))) // 2
    degree = max(
        (bin(u).count("1") for u in range(len(table)) if anf_coefficient(table, u)),
        default=0,
    )
    return sum(table), order, nonlinearity, degree


def supplementary_tables():
    triples = [(15, 23, 39), (27, 29, 43), (30, 31, 46), (51, 53, 58)]
    mask_order_four = [31, 47, 55, 59]
    def scalar(left, right):
        return bin(left & right).count("1") % 2

    order_three, order_four = [], []
    for (a, b, c), mask in zip(triples, mask_order_four):
        for x in range(64):
            order_three.append(scalar(a, x) ^ (scalar(a ^ b, x) & scalar(a ^ c, x)))
            order_four.append(scalar(mask, x))
    return [(3, order_three, 112, {0: 192, 32: 64}),
            (4, order_four, 96, {0: 240, 64: 16})]


def main():
    author = run_path(str(SOURCE))
    examples = [
        ("bent", author["build_mm_bent_8"](), (120, -1, 120, 2)),
        ("balanced", author["build_dobbertin_balanced_nl116"](), (128, 0, 116, 7)),
    ]
    for order, nl, degree in [(1, 112, 4), (2, 112, 4), (3, 96, 3), (4, 64, 2)]:
        examples.append((
            f"resilient-{order}", author["build_mm_resilient"](order),
            (128, order, nl, degree),
        ))

    for name, table, expected in examples:
        spectrum = walsh_direct(table)
        got = profile(table, spectrum)
        if got != expected or spectrum != author["fwht_walsh"](table):
            raise SystemExit(f"{name}: expected {expected}, got {got}, or pointwise Walsh mismatch")
        zeros = [u for u, value in enumerate(spectrum) if value == 0]
        histogram = dict(sorted(Counter(map(abs, spectrum)).items()))
        print(f"{name}: wt,t,NL,deg={got} |W|={histogram} zero-affine-dim={affine_dimension(zeros)}")

        if name == "balanced":
            if zeros != list(range(0, 256, 16)) or affine_dimension(zeros) != 4:
                raise SystemExit("Balanced witness zero-set geometry differs from the prediction")
            bad = [table[0] ^ 1, *table[1:]]
            delta = [new - old for new, old in zip(walsh_direct(bad), spectrum)]
            if abs(delta[0]) != 2 or any(value != delta[0] for value in delta):
                raise SystemExit("Single-bit control failed")

    for order, table, nonlinearity, histogram in supplementary_tables():
        spectrum = walsh_direct(table)
        got = profile(table, spectrum)
        if (got[:3] != (128, order, nonlinearity)
                or Counter(map(abs, spectrum)) != histogram
                or spectrum != author["fwht_walsh"](table)):
            raise SystemExit(f"Supplementary order {order}: profile or spectrum differs: {got}")
        print(f"Supplementary: wt,t,NL,deg={got} |W|={histogram}")

    print("WALSH_AUDIT_PASS: 2048 coefficients, eight profiles, one single-bit control.")


if __name__ == "__main__":
    main()

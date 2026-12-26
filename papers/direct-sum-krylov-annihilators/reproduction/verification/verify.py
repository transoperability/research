from itertools import product


def degree(p):
    return p.bit_length() - 1


def remainder(a, b):
    while degree(a) >= degree(b):
        a ^= b << (degree(a) - degree(b))
    return a


def gcd(a, b):
    while b:
        a, b = b, remainder(a, b)
    return a


def rank(columns):
    pivots = {}
    for column in columns:
        while column:
            i = degree(column)
            if i not in pivots:
                pivots[i] = column
                break
            column ^= pivots[i]
    return len(pivots)


pairs = compatible = 0
for p, q in product(range(2, 16), repeat=2):
    n, m = degree(p), degree(q)
    a = b = 1
    columns = []
    for _ in range(n + m):
        columns.append(a | (b << n))
        a, b = remainder(a << 1, p), remainder(b << 1, q)
    expected = n + m - degree(gcd(p, q))
    if rank(columns) != expected:
        raise RuntimeError("direct sum Krylov dimension mismatch")
    pairs += 1
for p, q in product(range(4, 8), repeat=2):
    common = gcd(p, q)
    dimension = degree(p) + degree(q) - degree(common)
    actual = {(remainder(a, p), remainder(a, q)) for a in range(1 << dimension)}
    expected = {
        (a, b) for a, b in product(range(4), repeat=2)
        if remainder(a ^ b, common) == 0
    }
    if actual != expected:
        raise RuntimeError("polynomial compatibility mismatch")
    compatible += len(actual)
print(f"KRYLOV_LCM_PASS systems={pairs} compatible_residues={compatible}")

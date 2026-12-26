#!/usr/bin/env python3
"""Pure stdlib Hadamard matrix and bit-packed orthogonality helpers (Python 3.9+ safe)."""

BC = getattr(int, "bit_count", lambda x: bin(x).count("1"))


def verify_hadamard_bitpacked(rows_bits, m, name, fails):
    """Verify m x m bit-packed Hadamard matrix orthogonality (0 failures required)."""
    half = m // 2
    if len(rows_bits) != m or m % 2 != 0:
        fails.append(f"{name}: bad bitpacked length {len(rows_bits)} vs {m}")
        return False
    mask_all = (1 << m) - 1
    for i in range(m):
        bi = rows_bits[i]
        if (bi & ~mask_all) != 0:
            fails.append(f"{name}: out-of-range bits row {i}")
            return False
        for k in range(i + 1, m):
            if BC(bi ^ rows_bits[k]) != half:
                fails.append(f"{name}: bitpacked non-orthogonal ({i},{k})")
                return False
    return True


def paley1_prime_bits(p):
    """Construct Paley-I Hadamard matrix of order p+1 (p == 3 mod 4 prime) in bit-packed form."""
    sq = {(x * x) % p for x in range(1, p)}
    rows = [0]
    for i in range(p):
        b = 1
        for j in range(p):
            if i != j and ((i - j) % p) not in sq:
                b |= 1 << (j + 1)
        rows.append(b)
    return rows


def mat_to_bits(M):
    """Pack a {+1, -1} matrix into row bitmasks (-1 -> bit 1)."""
    out = []
    for r in M:
        b = 0
        for j, v in enumerate(r):
            if v == -1:
                b |= 1 << j
        out.append(b)
    return out


def bits_to_mat(bits, m):
    """Unpack row bitmasks back into a {+1, -1} matrix of order m."""
    return [[-1 if ((b >> j) & 1) else 1 for j in range(m)] for b in bits]


def double_mat(H):
    """Sylvester doubling of a {+1, -1} matrix H."""
    return [r + r for r in H] + [r + [-x for x in r] for r in H]

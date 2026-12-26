from collections import Counter
from itertools import combinations
from math import prod


def multiply(a, b, order, modulus):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & order:
            a ^= modulus
        b >>= 1
    return result


def power(a, n, order, modulus):
    result = 1
    while n:
        if n & 1:
            result = multiply(result, a, order, modulus)
        a = multiply(a, a, order, modulus)
        n >>= 1
    return result


def spaces(order):
    level = {frozenset((0,))}
    yield level
    while len(next(iter(level))) < order:
        level = {space | frozenset(x ^ y for y in space)
                 for space in level for x in range(order) if x not in space}
        yield level


def gaussian(n, k, q):
    if not 0 <= k <= n:
        return 0
    numerator = prod(q ** n - q ** i for i in range(k))
    denominator = prod(q ** k - q ** i for i in range(k))
    quotient, remainder = divmod(numerator, denominator)
    if remainder:
        raise ValueError("nonintegral Gaussian coefficient")
    return quotient


def distribution(e, d, t):
    s = d - 2 * t
    if not 0 <= t <= e or not 0 <= s <= e - t:
        return 0
    gl_four = prod(4 ** s - 4 ** i for i in range(s))
    gl_two = prod(2 ** s - 2 ** i for i in range(s))
    return gaussian(e, t, 4) * gaussian(e - t, s, 4) * (gl_four // gl_two)


def check_field(m, modulus):
    order = 1 << m
    inv = [0] + [power(a, order - 2, order, modulus) for a in range(1, order)]
    if not all(multiply(a, inv[a], order, modulus) == 1 for a in range(1, order)):
        raise ValueError("invalid field modulus")
    gold = [power(a, 5, order, modulus) for a in range(order)]
    omega = next(w for w in range(2, order) if power(w, 3, order, modulus) == 1)
    scale = [multiply(omega, a, order, modulus) for a in range(order)]
    scanned = 0
    for d, level in enumerate(spaces(order)):
        counts = Counter()
        for space in level:
            core = space.intersection(scale[a] for a in space)
            t = (len(core).bit_length() - 1) // 2
            if len(core) != 4 ** t:
                raise ValueError("core cardinality is not a power of four")
            counts[t] += 1
            for direction in space - {0}:
                inverse_row = Counter(inv[x] ^ inv[x ^ direction] for x in space)
                gold_row = Counter(gold[x] ^ gold[x ^ direction] for x in space)
                if any(v not in (2, 4) for v in (*inverse_row.values(), *gold_row.values())):
                    raise ValueError("unexpected fibre size")
                if list(inverse_row.values()).count(4) != (direction in core):
                    raise ValueError("inverse four-fibre test diverged")
                target = (1 << (d - 2)) if direction in core else 0
                if list(gold_row.values()).count(4) != target:
                    raise ValueError("Gold four-fibre test diverged")
        expected = {t: distribution(m // 2, d, t) for t in counts}
        if dict(counts) != expected or sum(counts.values()) != gaussian(m, d, 2):
            raise ValueError(f"subspace count diverged in field degree {m}, rank {d}")
        scanned += len(level)
    print(f"field degree {m}: {scanned} linear subspaces and all restricted directions passed")


def check_affine_deletion():
    order, modulus = 16, 0x13
    gold = [power(a, 5, order, modulus) for a in range(order)]
    inverse = [0] + [power(a, order - 2, order, modulus) for a in range(1, order)]
    def obstructions(f):
        return [frozenset(block) for block in combinations(range(order), 4)
                if block[0] ^ block[1] ^ block[2] ^ block[3] == 0
                and f[block[0]] ^ f[block[1]] ^ f[block[2]] ^ f[block[3]] == 0]
    for f, expected in ((inverse, 5), (gold, 7)):
        blocks = obstructions(f)
        cost = next(k for k in range(16)
                    if any(all(set(points) & block for block in blocks)
                           for points in combinations(range(1, order), k)))
        if cost != expected:
            raise ValueError(f"wrong deletion optimum: {cost}")
    print("retaining zero in the 16-element field: deletion minima 5 and 7 passed")


def check_headline_costs():
    # close the gap that the earlier checker stopped at the
    # per-coset cost 7 and never tested the paper's headline pair (5, 14) for
    # d = 5, t = 2.  Instance: F_{2^6}, Gold exponent 5 (gcd(2,6)=2).
    order, modulus = 1 << 6, 0x43
    omega = next(w for w in range(2, order) if power(w, 3, order, modulus) == 1)
    inv = [0] + [power(a, order - 2, order, modulus) for a in range(1, order)]
    gold = [power(a, 5, order, modulus) for a in range(order)]
    scale = [multiply(omega, a, order, modulus) for a in range(order)]
    chosen = None
    for d, level in enumerate(spaces(order)):
        if d != 5:
            continue
        for space in level:
            core = space.intersection(scale[a] for a in space)
            if len(core) == 16:
                chosen = (space, core)
                break
        if chosen:
            break
    if not chosen:
        raise ValueError("no dimension-five subspace with core dimension two")
    space, core = chosen

    def blocks(f):
        return [frozenset(q) for q in combinations(space, 4)
                if q[0] ^ q[1] ^ q[2] ^ q[3] == 0
                and f[q[0]] ^ f[q[1]] ^ f[q[2]] ^ f[q[3]] == 0]

    def cost(obstructions, allowed):
        for k in range(1, 17):
            if any(all(set(points) & b for b in obstructions)
                   for points in combinations(allowed, k)):
                return k

    inv_blocks = blocks(inv)
    gold_blocks = blocks(gold)
    if len(inv_blocks) != 5 or not all(0 in b for b in inv_blocks):
        raise ValueError("inverse obstruction count diverged")
    if len(gold_blocks) != 40:
        raise ValueError("Gold obstruction count diverged")
    inner = [b for b in gold_blocks if b <= core]
    outer = [b for b in gold_blocks if not b <= core]
    if len(inner) != 20 or len(outer) != 20:
        raise ValueError("Gold obstructions do not split 20 + 20 by coset")
    # blocks and admissible point sets are disjoint across the two cosets,
    # so the two costs add.
    c_in = cost(inner, [p for p in sorted(core) if p])
    c_out = cost(outer, sorted(space - core))
    c_inv = cost(inv_blocks, [p for p in sorted(space) if p])
    if (c_inv, c_in + c_out) != (5, 14):
        raise ValueError(f"headline deletion costs diverged: {(c_inv, c_in + c_out)}")
    print("binary dimension five with core dimension two: "
          "deletion costs 5 and 14 passed")


def main():
    for m, modulus in ((2, 0x7), (4, 0x13), (6, 0x43)):
        check_field(m, modulus)
    check_affine_deletion()
    if (distribution(4, 5, 1), distribution(4, 5, 2)) != (91800, 5355):
        raise ValueError("8-bit subspace count diverged")
    print("8-bit rank-five exact counts 91800 and 5355 passed")
    check_headline_costs()


if __name__ == "__main__":
    main()

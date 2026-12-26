# Exact direct forcing and independent minimal-fort hitting on the example.
from itertools import combinations
import sys


def graph(n, e, r):
    a = [0] * (n + r)

    def add(i, j):
        a[i] |= 1 << j
        a[j] |= 1 << i

    for i, (u, v) in enumerate(combinations(range(n), 2)):
        if (e >> i) & 1:
            add(u, v)
    p = [0] + list(range(n, n + r)) + [1]
    for u, v in zip(p, p[1:]):
        add(u, v)
    return a


def is_fort(a, mask):
    if mask == 0:
        return False
    n = len(a)
    for i in range(n):
        if not ((mask >> i) & 1):
            if bin(a[i] & mask).count("1") == 1:
                return False
    return True


def levels(a, t):
    N = len(a)
    full = (1 << N) - 1

    def forces(b):
        while True:
            old = b
            for i, nb in enumerate(a):
                if (b >> i) & 1:
                    w = nb & ~b
                    if w and not (w & (w - 1)):
                        b |= w
            if b == old:
                return b == full

    dist = [0] * (full + 1)
    best = 999
    wit = 0
    for b in range(1, full + 1):
        if forces(b):
            d = 1 + min(dist[b ^ (1 << i)] for i in range(N) if (b >> i) & 1)
            dist[b] = d
            if d >= t and bin(b).count("1") < best:
                best = bin(b).count("1")
                wit = b
    return best, wit


def fort_opt(a, t):
    N = len(a)
    forts = [f for f in range(1, 1 << N) if is_fort(a, f)]
    forts.sort(key=lambda f: bin(f).count("1"))
    mf = []
    for f in forts:
        if not any((f & x) == x for x in mf):
            mf.append(f)
    ok = [b for b in range(1 << N) if all(bin(b & f).count("1") >= t for f in mf)]
    return min(bin(b).count("1") for b in ok), len(mf)


def verify_disjoint_fort_partition_r5():
    a5 = graph(7, 44148, 5)
    parts = ({3, 4, 5}, {6, 7, 9, 11}, {0, 1, 2, 8, 10})
    masks = [sum(1 << v for v in s) for s in parts]
    if (masks[0] & masks[1]) or (masks[0] & masks[2]) or (masks[1] & masks[2]):
        sys.exit("Disjointness check failed for G_5 fort partition")
    if (masks[0] | masks[1] | masks[2]) != ((1 << 12) - 1):
        sys.exit("Coverage check failed for G_5 fort partition")
    for idx, m in enumerate(masks, 1):
        if not is_fort(a5, m):
            sys.exit(f"Partition piece F_{idx} is not a fort in G_5")


if __name__ == "__main__":
    if len(sys.argv) not in (1, 2) or (len(sys.argv) == 2 and sys.argv[1] != "44148"):
        sys.exit("Usage: indep_check.py [44148]")
    verify_disjoint_fort_partition_r5()
    for r, expected in ((4, 8), (5, 9), (6, 9), (7, 9)):
        a = graph(7, 44148, r)
        direct = levels(a, 3)
        forts = fort_opt(a, 3)
        print(r, "direct", direct, "forts(min,#minimal)", forts)
        if (direct[0], forts[0]) != (expected, expected):
            sys.exit(f"Wrong optimum at r={r}")
    print("FORT_WITNESS_PASS")

#!/usr/bin/env python3
"""Independent recomputation for the five-S-box algebraic-profile certificate.

Shares no code with verification/verify_sbox_algebraic_immunity.py:
  * F_2^8 is built from log/exp tables of the generator 3 (3 is primitive for
    0x11B; 2 has multiplicative order 51 and yields a wrong S-box);
  * Gaussian elimination pivots on the lowest set bit (the checker pivots on the
    highest);
  * monomials are enumerated explicitly and each is evaluated as a product;
  * the vanishing polynomials are additionally EXTRACTED (monomials taken as
    columns, combination masks tracked) and re-evaluated on the whole graph.

Run: /usr/bin/python3 -I -B -O verification/indep_sbox_ai.py
Expect final line: INDEP_SBOX_AI_DONE ... with all cells equal to the sealed run.
"""
import itertools
import time


def pc(v):
    return bin(v).count("1")


def par(v):
    return pc(v) & 1


# ---------------------------------------------------------------- F_2^8 tables
EXP = [0] * 512
LOG = [0] * 256
_x = 1
for _i in range(255):
    EXP[_i] = _x
    LOG[_x] = _i
    _x ^= (_x << 1)
    if _x & 0x100:
        _x ^= 0x11B


def rotl(v, s):
    return ((v << s) | (v >> (8 - s))) & 0xFF


def aes_sbox():
    box = []
    for z in range(256):
        i = 0 if z == 0 else EXP[(255 - LOG[z]) % 255]
        box.append(i ^ rotl(i, 1) ^ rotl(i, 2) ^ rotl(i, 3) ^ rotl(i, 4) ^ 0x63)
    return box


AES = aes_sbox()
ANCHORS = {0x00: 0x63, 0x01: 0x7C, 0x02: 0x77, 0x03: 0x7B, 0x04: 0xF2,
           0x05: 0x6B, 0x10: 0xCA, 0x20: 0xB7, 0x53: 0xED, 0x7A: 0xDA,
           0xFF: 0x16}


def anf(tt):
    n = len(tt)
    c = list(tt)
    h = 1
    while h < n:
        for i in range(0, n, 2 * h):
            for j in range(i, i + h):
                c[j + h] ^= c[j]
        h *= 2
    return c


def degree(tt):
    c = anf(tt)
    ds = [pc(u) for u in range(len(tt)) if c[u]]
    return max(ds) if ds else 0


def rank(rows):
    basis = {}
    for r in rows:
        cur = r
        while cur:
            p = cur & -cur
            if p in basis:
                cur ^= basis[p]
            else:
                basis[p] = cur
                break
    return len(basis)


def graph_bits(n, S):
    return [[(x >> i) & 1 for i in range(n)] + [(S[x] >> i) & 1 for i in range(n)]
            for x in range(1 << n)]


def monomials(n):
    v = 2 * n
    return [()] + [(i,) for i in range(v)] + list(itertools.combinations(range(v), 2))


def eval_matrix(bits, mons):
    rows = []
    for b in bits:
        r = 0
        for k, m in enumerate(mons):
            if all(b[i] for i in m):
                r |= 1 << k
        rows.append(r)
    return rows


def r_counts(n, S):
    bits = graph_bits(n, S)
    mons = monomials(n)
    m1 = 1 + 2 * n
    rk2 = rank(eval_matrix(bits, mons))
    rk1 = rank(eval_matrix(bits, mons[:m1]))
    return m1 - rk1, len(mons) - rk2, m1, len(mons), rk2


def witnesses(n, S):
    """Extract a basis of ker E_2 as explicit polynomial combination masks,
    then re-evaluate every extracted polynomial on the whole graph."""
    bits = graph_bits(n, S)
    mons = monomials(n)
    pivots = {}
    null = []
    for k, m in enumerate(mons):
        val = 0
        for p, b in enumerate(bits):
            if all(b[i] for i in m):
                val |= 1 << p
        c, comb = val, 1 << k
        while c:
            p = c & -c
            if p in pivots:
                c ^= pivots[p][0]
                comb ^= pivots[p][1]
            else:
                pivots[p] = (c, comb)
                break
        if c == 0:
            null.append(comb)
    bad = 0
    for comb in null:
        acc = 0
        for k, m in enumerate(mons):
            if (comb >> k) & 1:
                for p, b in enumerate(bits):
                    if all(b[i] for i in m):
                        acc ^= 1 << p
        if acc:
            bad += 1
    return len(null), bad


def lat_du(S):
    N = len(S)
    g = [[1 if par(a & S[x]) == 0 else -1 for x in range(N)] for a in range(N)]
    for a in range(N):
        h = 1
        while h < N:
            for i in range(0, N, 2 * h):
                for j in range(i, i + h):
                    u, v = g[a][j], g[a][j + h]
                    g[a][j], g[a][j + h] = u + v, u - v
            h *= 2
    maxlat = max(abs(g[v][w]) for v in range(1, N) for w in range(N))
    du = 0
    for a in range(1, N):
        cnt = {}
        for x in range(N):
            d = S[x] ^ S[x ^ a]
            cnt[d] = cnt.get(d, 0) + 1
        du = max(du, max(cnt.values()))
    return maxlat, du


BOXES = {
    "PRESENT": (4, [0xC, 0x5, 0x6, 0xB, 0x9, 0x0, 0xA, 0xD, 0x3, 0xE, 0xF, 0x8, 0x4, 0x7, 0x1, 0x2]),
    "MIDORI0": (4, [0xC, 0xA, 0xD, 0x3, 0xE, 0xB, 0xF, 0x7, 0x8, 0x9, 0x1, 0x5, 0x0, 0x2, 0x4, 0x6]),
    "SKINNY4": (4, [0xC, 0x6, 0x9, 0x0, 0x1, 0xA, 0x2, 0xB, 0x3, 0x8, 0x5, 0xD, 0x4, 0xE, 0x7, 0xF]),
    "GIFT4": (4, [0x1, 0xA, 0x4, 0xC, 0x6, 0xF, 0x3, 0x9, 0x2, 0xD, 0xB, 0x7, 0x5, 0x0, 0x8, 0xE]),
    "AES": (8, AES),
}


def main():
    t0 = time.time()
    bad_anchor = sorted(k for k, v in ANCHORS.items() if AES[k] != v)
    if bad_anchor or sorted(AES) != list(range(256)):
        raise SystemExit("AES_TABLE_BAD " + str(bad_anchor))
    lat, du = lat_du(AES)
    print(f"AES_ANCHOR entries=11/11 bijective=True maxLAT={lat} DU={du}")

    expected = {"PRESENT": (2, 3, 0, 21, 37), "MIDORI0": (2, 3, 0, 21, 37),
                "SKINNY4": (2, 3, 0, 21, 37), "GIFT4": (2, 3, 0, 21, 37),
                "AES": (7, 7, 0, 39, 137)}
    allok = True
    for name, (n, S) in BOXES.items():
        N = 1 << n
        lo, hi = n + 1, 0
        for lam in range(1, N):
            d = degree([par(lam & S[x]) for x in range(N)])
            lo, hi = min(lo, d), max(hi, d)
        r1, r2, m1, m2, rk2 = r_counts(n, S)
        nw, wbad = witnesses(n, S)
        ai = 1 if r1 else (2 if r2 else None)
        lat4, du4 = lat_du(S)
        e = expected[name]
        ok = (lo, hi, r1, r2, m2) == e and nw == r2 and wbad == 0
        allok = allok and ok
        print(f"IND {name:8s} n={n} comp_deg=[{lo},{hi}] r1={r1} r2={r2}/{m2} "
              f"rankE2={rk2} AI={ai} witnesses={nw} witness_bad={wbad} "
              f"maxLAT={lat4} DU={du4} match={ok}")

    aff = [x ^ 5 for x in range(16)]
    a1, a2, _, _, _ = r_counts(4, aff)
    print(f"NEG1 affine4 r1={a1} r2={a2} AI={1 if a1 else 2}")
    bad = AES[:]
    bad[1] ^= 0x01
    print("NEG2 aes_flip r2 =", r_counts(8, bad)[1])
    print("NEG3 zero_deg(16,256) =", degree([0] * 16), degree([0] * 256))
    print(f"INDEP_SBOX_AI_DONE all_match={allok} wall={time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()

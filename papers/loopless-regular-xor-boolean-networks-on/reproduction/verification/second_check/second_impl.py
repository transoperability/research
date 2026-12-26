#!/usr/bin/env python3
"""independent second implementation for VITA_XOR_BN_LOOPLESS_4T_ALL_K, 2026-12-09.

Written independently of verification/independent_checker_v10.py and of
verify_v10_loopless_4t_all_k.py: neither is imported, and no construction
code is shared. The only input is the witness table shipped with the bundle.

Per row of the table (n, k, connection set S, exponent list E):
  * A is assembled from S as row bit-ints, one bit per read node;
  * loopless: no diagonal bit; k-regular: popcount k in every row and column;
  * the shifts in S are distinct and nonzero;
  * the Krylov span {A^r e_0 : 0 <= r < n} has rank n over GF(2), by a
    dictionary elimination of my own;
  * P = sum_{r in E} A^r is checked as a full matrix equality, not only on
    the first column, with A^e built by left multiplication.
Rows marked LARGE (n > 48) carry no exponent list in the table; for these
only the first four properties and the Krylov rank are checked.

The J+I block at n = 4, 8, ..., 24 is checked separately: rank 2 from e_0,
and P e_0 outside that span.

Standard library only, integer arithmetic, exit status 0 on success.
"""
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "witnesses/v10_all_288_witnesses.txt"


def build(n, shifts):
    return [sum(1 << ((i + s) % n) for s in shifts) for i in range(n)]


def mmul(X, Y, n):
    out = []
    for i in range(n):
        r = X[i]
        acc = 0
        j = 0
        while r:
            if r & 1:
                acc ^= Y[j]
            r >>= 1
            j += 1
        out.append(acc)
    return out


def rank_of(vectors):
    basis = {}
    rk = 0
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in basis:
                v ^= basis[p]
            else:
                basis[p] = v
                rk += 1
                break
    return rk


def krylov(rows, n):
    vecs = []
    v = 1
    for _ in range(n):
        vecs.append(v)
        acc = 0
        j = 0
        vv = v
        while vv:
            if vv & 1:
                acc ^= rows[j]
            vv >>= 1
            j += 1
        v = acc
    return vecs


def in_span(target, vecs):
    basis = {}
    for v in vecs:
        while v:
            p = v.bit_length() - 1
            if p in basis:
                v ^= basis[p]
            else:
                basis[p] = v
                break
    rem = target
    while rem:
        p = rem.bit_length() - 1
        if p in basis:
            rem ^= basis[p]
        else:
            break
    return rem == 0


def parse(path):
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = [x.strip() for x in line.split("|")]
            head, shifts = parts[0], parts[1]
            exps = parts[2] if len(parts) > 2 else ""
            p = head.split()
            tag = p[0]
            if tag == "LARGE":
                p = p[1:]
            n, k = int(p[0]), int(p[1])
            S = [int(x) for x in shifts.split(",")]
            E = [int(x) for x in exps.split(",")] if exps else []
            out.append((tag, n, k, S, E))
    return out


def main():
    rows = parse(PATH)

    fails = []
    small = large = 0
    for tag, n, k, S, E in rows:
        if tag == "LARGE":
            large += 1
        else:
            small += 1
        A = build(n, S)
        if any((A[i] >> i) & 1 for i in range(n)):
            fails.append((tag, n, k, "loop"))
            continue
        if any(bin(A[i]).count("1") != k for i in range(n)):
            fails.append((tag, n, k, "rowdeg"))
            continue
        cols = [0] * n
        for i in range(n):
            r = A[i]
            j = 0
            while r:
                if r & 1:
                    cols[j] |= 1 << i
                r >>= 1
                j += 1
        if any(bin(c).count("1") != k for c in cols):
            fails.append((tag, n, k, "coldeg"))
            continue
        if len(set(S)) != k or 0 in S:
            fails.append((tag, n, k, "shiftset"))
            continue
        if rank_of(krylov(A, n)) != n:
            fails.append((tag, n, k, "rank"))
            continue
        if not E:
            continue
        P = build(n, [1])
        acc = [0] * n
        for e in E:
            M = [1 << i for i in range(n)] if e == 0 else list(A)
            for _ in range(e - 1 if e else 0):
                M = mmul(A, M, n)
            acc = [acc[i] ^ M[i] for i in range(n)]
        if acc != P:
            fails.append((tag, n, k, "shift"))

    print("INDEPENDENT_REPLAY rows=%d (table_288=%d large=%d) PASS=%d FAIL=%d"
          % (len(rows), small, large, len(rows) - len(fails), len(fails)))
    for f in fails[:20]:
        print("  FAIL", f)

    ji_fail = []
    for n in range(4, 25, 4):
        JI = [(1 << n) - 1 ^ (1 << i) for i in range(n)]
        vecs = krylov(JI, n)
        if rank_of(vecs) != 2 or in_span(2, vecs):
            ji_fail.append(n)
    print("INDEPENDENT_REPLAY ji_t1_6=%d/6 FAIL=%d" % (6 - len(ji_fail), len(ji_fail)))
    for n in ji_fail:
        print("  FAIL n=", n)

    if fails or ji_fail:
        print("INDEPENDENT_REPLAY_FAIL")
        return 1
    print("INDEPENDENT_REPLAY_PASS")
    return 0


sys.exit(main())

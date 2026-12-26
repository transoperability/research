#!/usr/bin/env python3
"""Enumeration of translation-kernel classes.

Column configurations: A: F_2^10 -> F_2^7 onto, columns c_i = A e_i, up to GL(7,2) x S_10.
Up to GL(7,2), A is determined by its kernel W (dim 3). So classes = 3-dim W <= F_2^10 up to S_10
= multisets of 10 columns of a 3x10 generator matrix G (columns in F_2^3, zero allowed), rank 3,
modulo GL(3,2).
Columns of A distinct and nonzero  <=>  W has no vector of weight 1 or 2.
For each class we build A as a parity-check matrix of W (rows = basis of W^perp) and output
the 10 columns as 7-bit integers.
"""
import itertools, json, sys

def rank(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)

# GL(3,2): all invertible 3x3 matrices, acting on 3-bit ints
def apply(M, x):  # M = tuple of 3 column images (images of bits 0,1,2)
    r = 0
    for i in range(3):
        if (x >> i) & 1:
            r ^= M[i]
    return r

GL3 = [M for M in itertools.product(range(1, 8), repeat=3) if rank(list(M)) == 3]
assert len(GL3) == 168

def canon(counts):  # counts[v] for v in 0..7
    best = None
    for M in GL3:
        c = [0] * 8
        for v in range(8):
            c[apply(M, v)] += counts[v]
        t = tuple(c)
        if best is None or t > best:
            best = t
    return best

classes = set()
for combo in itertools.combinations_with_replacement(range(8), 10):
    if rank(list(set(combo))) < 3:
        continue
    counts = [0] * 8
    for v in combo:
        counts[v] += 1
    classes.add(canon(counts))
classes = sorted(classes, reverse=True)

def W_from_counts(counts):
    cols = []
    for v in range(8):
        cols += [v] * counts[v]
    # rows of G as 10-bit ints
    rows = [sum(((cols[j] >> i) & 1) << j for j in range(10)) for i in range(3)]
    W = sorted({(rows[0] if a else 0) ^ (rows[1] if b else 0) ^ (rows[2] if c else 0)
                for a in (0, 1) for b in (0, 1) for c in (0, 1)})
    return W

def parity_check(W):
    # basis of W^perp in F_2^10
    perp = [u for u in range(1024) if all(bin(u & w).count('1') % 2 == 0 for w in W)]
    basis = []
    for u in perp:
        v = u
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(u)
        if len(basis) == 7:
            break
    assert len(basis) == 7
    # column j of A = bits (row_i)_j
    return [sum(((basis[i] >> j) & 1) << i for i in range(7)) for j in range(10)], basis

out = []
for k, cnt in enumerate(classes):
    W = W_from_counts(cnt)
    assert len(W) == 8
    dmin = min(bin(w).count('1') for w in W if w)
    cols, H = parity_check(W)
    # sanity: kernel of A is exactly W
    ker = [x for x in range(1024) if all(bin(h & x).count('1') % 2 == 0 for h in H)]
    assert ker == W
    assert rank(cols) == 7
    distinct = len(set(cols)) == 10 and 0 not in cols
    assert distinct == (dmin >= 3)
    out.append({"cls": k, "G_counts": list(cnt), "W": W, "dmin": dmin,
                "distinct_nonzero": distinct, "A_cols": cols})

nd = sum(o["distinct_nonzero"] for o in out)
print(f"total W classes: {len(out)}; with 10 distinct nonzero directions (dmin>=3): {nd}")
json.dump(out, open(sys.argv[1], "w"), indent=0)

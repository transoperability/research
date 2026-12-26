"""Independent exact checker for the ternary group-equation non-redundancy note.

Checks (exact arithmetic only):
  S1  Brakensiek-Guruswami (arXiv:2411.03451, Thm 7.8) G-ensemble lower-bound
      construction for G in {Z3, Z5, F2^2, F3^2}: every edge e is the only edge
      mapped to (0,0,0) by its homomorphism; sum over every edge is 0; the
      hypergraph is linear (2-projection uniqueness).  |E| = t^3 on 3t^2 vectors.
  S2  On the same instances: the prime-subfield separator of degree 2r(p-1),
      prod_j (1 - x1_j^(p-1)) (1 - x2_j^(p-1)), evaluated column-wise gives the
      unit vector of every edge (the Hadamard-power step of the upper bound).
  S3  Integral affine identities (coefficient sum 1) placing the removed tuple in
      the affine hull of the remaining tuples: BCK; 3LIN*_{Z/p}, p odd <= 13;
      3LIN*_{F_2^r}, r = 2, 3, 4 (via F_{2^r} multiplication).
  S4  Torsion: psi(x1)+psi(x2)+psi(x3)=c on {x1 x2 x3 = 1} has only constant
      solutions over Q (exact Fraction Gaussian elimination) for
      Z2..Z7, F2^2, F2^3, S3; versus nullity 3 on the permutations of {0,1,2}.
  S5  Unique reduced polynomial of the point indicator on F_p^(2r): its top
      monomial prod x_i^(p-1) has nonzero coefficient (degree exactly 2r(p-1)),
      computed by exact interpolation, for (p,r) in {(3,1),(5,1),(2,2),(2,3),(3,2)}.
  S6  Exhaustive small non-redundancy: NRD of the 3-ary permutation predicate
      and of {011,101,110} on n = 3, 4 variables (clauses on distinct variables),
      compared with the linear bounds (r-1)n+1 and n+1.

Usage: python3 -I -B check_independent_csp_ldc.py [--mutate K]   (K = 1..5)
Mutations: 1 g3=0 in the construction; 2 drop one identity term; 3 wrong
separator exponent; 4 wrong contrast relation; 5 weakened witness condition.
Exit 0 iff every check passes.
"""
import sys
import itertools
from fractions import Fraction

MUT = 0


# ---------- groups F_p^r as tuples ----------
def g_add(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))


def g_neg(a, p):
    return tuple((-x) % p for x in a)


def g_zero(r):
    return tuple([0] * r)


def bg_ensemble(p, r, t, g1, g2, g3):
    """Thm 7.8 construction of arXiv:2411.03451: vectors in G^d, d = 3t+2."""
    d = 3 * t + 2
    z = g_zero(r)

    def b(i, g):
        v = [z] * d
        v[i] = g
        return v

    def vsum(*vs):
        out = [z] * d
        for v in vs:
            out = [g_add(x, y, p) for x, y in zip(out, v)]
        return tuple(out)

    def vneg(v):
        return [g_neg(x, p) for x in v]

    I1 = range(0, t)
    I2 = range(t, 2 * t)
    I3 = range(2 * t, 3 * t)
    s1, s2 = 3 * t, 3 * t + 1
    edges = []
    for i1 in I1:
        for i2 in I2:
            for i3 in I3:
                u = vsum(b(i1, g1), b(i2, g2), b(s1, g3))
                v = vsum(vneg(b(i2, g2)), vneg(b(i3, g3)), vneg(b(s2, g1)))
                w = vsum(vneg(b(i1, g1)), b(i3, g3), vneg(b(s1, g3)), b(s2, g1))
                edges.append(((i1, i2, i3), (u, v, w)))
    return edges, d


def phi(idx, vec, p, r):
    i1, i2, i3 = idx
    s = 3 * ((len(vec) - 2) // 3)
    acc = g_zero(r)
    for k in (i1, i2, i3, s, s + 1):
        acc = g_add(acc, vec[k], p)
    return acc


def suite1_2(p, r, t, gs):
    g1, g2, g3 = gs
    edges, d = bg_ensemble(p, r, t, g1, g2, g3)
    z = g_zero(r)
    m = len(edges)
    ok_sum = True
    for _, (u, v, w) in edges:
        tot = tuple(g_add(g_add(x, y, p), q, p) for x, y, q in zip(u, v, w))
        if any(c != z for c in tot):
            ok_sum = False
    # non-redundancy: phi_e maps edge e' to (0,0,0) iff e = e'
    ok_nr = True
    vals = {}
    for a, (ida, _) in enumerate(edges):
        for bb, (_, trip) in enumerate(edges):
            img = tuple(phi(ida, x, p, r) for x in trip)
            vals[(a, bb)] = img
            allzero = all(c == z for c in img)
            if allzero != (a == bb):
                ok_nr = False
    # linearity: first two vectors determine the edge
    pairs = set()
    ok_lin = True
    verts = set()
    for _, (u, v, w) in edges:
        verts.update([("1", u), ("2", v), ("3", w)])
        if (u, v) in pairs:
            ok_lin = False
        pairs.add((u, v))
    # S2: separator of degree 2r(p-1) on witness values of the first two vertices
    e_pow = p - 1
    if MUT == 3:
        e_pow = p - 2 if p > 2 else 2
    ok_sep = True
    for a in range(m):
        for bb in range(m):
            x1, x2, _ = vals[(bb, a)]  # column bb = witness of edge bb, evaluated on edge a
            prod = 1
            for j in range(r):
                prod = prod * (1 - pow(x1[j], e_pow, p)) * (1 - pow(x2[j], e_pow, p)) % p
            if (prod % p) != (1 if a == bb else 0):
                ok_sep = False
    return ok_sum and ok_nr and ok_lin, ok_sep, m, len(verts)


# ---------- S3 affine identities ----------
def indicator_sum(terms, q):
    tot = [0] * (3 * q)
    csum = 0
    for coef, tup in terms:
        csum += coef
        for pos in range(3):
            tot[pos * q + tup[pos]] += coef
    return tot, csum


def target_vec(tup, q):
    v = [0] * (3 * q)
    for pos in range(3):
        v[pos * q + tup[pos]] = 1
    return v


def check_identity(terms, rel, target, q):
    tot, csum = indicator_sum(terms, q)
    inrel = all(tup in rel for _, tup in terms)
    return inrel and csum == 1 and tot == target_vec(target, q) and target not in rel


def gf2_mul(a, b, r, poly):
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a >> r & 1:
            a ^= poly
    return res


# ---------- exact rank over Q ----------
def rank_q(rows):
    m = [[Fraction(x) for x in row] for row in rows]
    rk = 0
    ncol = len(m[0]) if m else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(m)):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] / m[rk][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[rk])]
        rk += 1
    return rk


def nullity_const_sum(elems, triples):
    idx = {g: k for k, g in enumerate(elems)}
    rows = []
    for a, b, c in triples:
        row = [0] * (len(elems) + 1)
        row[idx[a]] += 1
        row[idx[b]] += 1
        row[idx[c]] += 1
        row[-1] = -1
        rows.append(row)
    return len(elems) + 1 - rank_q(rows)


# ---------- S5 reduced-polynomial top coefficient ----------
def top_coeff_point_indicator(p, nv):
    # f = indicator of 0 on F_p^nv; solve for its unique reduced polynomial by
    # exact interpolation mod p and report the top coefficient and the degree.
    pts = list(itertools.product(range(p), repeat=nv))
    mons = list(itertools.product(range(p), repeat=nv))
    mat = []
    for x in pts:
        row = []
        for e in mons:
            val = 1
            for xi, ei in zip(x, e):
                val = val * pow(xi, ei, p) % p
            row.append(val)
        row.append(1 if all(c == 0 for c in x) else 0)
        mat.append(row)
    # Gaussian elimination mod p on the augmented square system
    n = len(mons)
    for c in range(n):
        piv = next(i for i in range(c, n) if mat[i][c] % p)
        mat[c], mat[piv] = mat[piv], mat[c]
        inv = pow(mat[c][c], p - 2, p)
        mat[c] = [x * inv % p for x in mat[c]]
        for i in range(n):
            if i != c and mat[i][c] % p:
                f = mat[i][c]
                mat[i] = [(x - f * y) % p for x, y in zip(mat[i], mat[c])]
    coeff = {mons[k]: mat[k][-1] for k in range(n)}
    top = tuple([p - 1] * nv)
    maxdeg = max(sum(e) for e, c in coeff.items() if c % p)
    return coeff[top] % p, maxdeg


# ---------- S6 exhaustive NRD ----------
def nrd_exact(rel, dom, n):
    clauses = list(itertools.permutations(range(n), 3))
    masks = set()
    for f in itertools.product(range(dom), repeat=n):
        mk = 0
        for k, (a, b, c) in enumerate(clauses):
            if (f[a], f[b], f[c]) not in rel:
                mk |= 1 << k
        masks.add(mk)
    masks = list(masks)
    nc = len(clauses)

    def witnessed(sel, k):
        if MUT == 5:
            return any((mk & sel) & (1 << k) for mk in masks)
        return any((mk & sel) == (1 << k) for mk in masks)

    def nonred(sel):
        return all(witnessed(sel, k) for k in range(nc) if sel >> k & 1)

    best = [0]

    def dfs(start, sel, size):
        if size > best[0]:
            best[0] = size
        if size + (nc - start) <= best[0]:
            return
        for k in range(start, nc):
            s2 = sel | (1 << k)
            if nonred(s2):
                dfs(k + 1, s2, size + 1)

    dfs(0, 0, 0)
    return best[0]


def main():
    global MUT
    if len(sys.argv) >= 3 and sys.argv[1] == "--mutate":
        MUT = int(sys.argv[2])
    results = []

    # S1/S2
    specs = [(3, 1, 2), (3, 1, 3), (5, 1, 2), (2, 2, 2), (2, 2, 3), (3, 2, 2)]
    for p, r, t in specs:
        if r == 1:
            gs = ((1,), (1,), ((p - 2) % p,))
        elif p == 2:
            gs = ((1, 0), (0, 1), (1, 1))
        else:
            gs = ((1, 0), (1, 0), (1, 0))
        if MUT == 1:
            gs = (gs[0], gs[1], g_zero(r))
        a, b, m, nv = suite1_2(p, r, t, gs)
        results.append(("S1 ensemble p=%d r=%d t=%d |E|=%d n=%d" % (p, r, t, m, nv), a and m == t ** 3 and nv == 3 * t * t))
        results.append(("S2 separator deg %d p=%d r=%d t=%d" % (2 * r * (p - 1), p, r, t), b))

    # S3
    perms = set(itertools.permutations(range(3)))
    bck = perms - {(0, 1, 2)}
    terms = [(1, (0, 2, 1)), (1, (1, 0, 2)), (1, (2, 1, 0)), (-1, (1, 2, 0)), (-1, (2, 0, 1))]
    if MUT == 2:
        terms = terms[:-1]
    results.append(("S3 BCK identity", check_identity(terms, bck, (0, 1, 2), 3)))
    for p in (3, 5, 7, 11, 13):
        rel = {x for x in itertools.product(range(p), repeat=3) if sum(x) % p == 0} - {(0, 0, 0)}
        terms = [(1, (a, (a + 1) % p, (-2 * a - 1) % p)) for a in range(p)]
        terms += [(-1, (b, b, (-2 * b) % p)) for b in range(1, p)]
        results.append(("S3 3LIN*_Z%d identity" % p, check_identity(terms, rel, (0, 0, 0), p)))
    for r, poly in ((2, 0b111), (3, 0b1011), (4, 0b10011)):
        q = 1 << r
        al = 2
        al1 = 3
        rel = {x for x in itertools.product(range(q), repeat=3) if x[0] ^ x[1] ^ x[2] == 0} - {(0, 0, 0)}
        terms = [(1, (a, gf2_mul(al, a, r, poly) ^ 1, gf2_mul(al1, a, r, poly) ^ 1)) for a in range(q)]
        terms += [(-1, (b, gf2_mul(al, b, r, poly), gf2_mul(al1, b, r, poly))) for b in range(1, q)]
        results.append(("S3 3LIN*_F2^%d identity" % r, check_identity(terms, rel, (0, 0, 0), q)))

    # S4
    for mg in range(2, 8):
        el = list(range(mg))
        tr = [(a, b, (-a - b) % mg) for a in el for b in el]
        results.append(("S4 torsion Z%d nullity" % mg, nullity_const_sum(el, tr) == 1))
    for r in (2, 3):
        el = list(range(1 << r))
        tr = [(a, b, a ^ b) for a in el for b in el]
        results.append(("S4 torsion F2^%d nullity" % r, nullity_const_sum(el, tr) == 1))
    s3 = list(itertools.permutations(range(3)))

    def comp(a, b):
        return tuple(a[b[i]] for i in range(3))

    def inv(a):
        out = [0, 0, 0]
        for i in range(3):
            out[a[i]] = i
        return tuple(out)

    tr = [(a, b, inv(comp(a, b))) for a in s3 for b in s3]
    results.append(("S4 torsion S3 nullity", nullity_const_sum(s3, tr) == 1))
    tr_perm = [tuple(x) for x in itertools.permutations(range(3))]
    if MUT == 4:
        tr_perm = [x for x in itertools.product(range(3), repeat=3) if sum(x) % 3 == 0]
    results.append(("S4 permutations {0,1,2} nullity 3", nullity_const_sum([0, 1, 2], tr_perm) == 3))

    # S5
    for p, r in ((3, 1), (5, 1), (2, 2), (2, 3), (3, 2)):
        c, md = top_coeff_point_indicator(p, 2 * r)
        results.append(("S5 point indicator p=%d r=%d deg %d" % (p, r, md), c != 0 and md == 2 * r * (p - 1)))

    # S6
    rel_perm = set(itertools.permutations(range(3)))
    rel_23 = {(0, 1, 1), (1, 0, 1), (1, 1, 0)}
    for n in (3, 4):
        v1 = nrd_exact(rel_perm, 3, n)
        v2 = nrd_exact(rel_23, 2, n)
        results.append(("S6 NRD(perm3,%d)=%d <= %d" % (n, v1, 2 * n + 1), v1 <= 2 * n + 1))
        results.append(("S6 NRD(2in3,%d)=%d <= %d" % (n, v2, n + 1), v2 <= n + 1))

    npass = 0
    for name, ok in results:
        print(("PASS " if ok else "FAIL ") + name)
        npass += 1 if ok else 0
    print("CHECKS=%d/%d" % (npass, len(results)))
    sys.exit(0 if npass == len(results) else 1)


if __name__ == "__main__":
    main()

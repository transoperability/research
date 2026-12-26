#!/usr/bin/env python3
"""Independent exact check: sign-representation density gaps built on the
seven-variable example of Oztop (arXiv:2612.33232v1, Theorem 3.1, eq. (1)-(2)).

Standard library only, exact integer / Fraction arithmetic, no files, no network.

Sections
  A  base function f = sgn p on 7 variables (PDF p.3-4: eq. (1), (2), Remarks 3.2-3.3)
  B  padded family G_s = sgn P_s, P_s = p + 28 * sum(z_j - 1) (PDF p.6, eq. (3)-(4))
  C  Fourier structure of the two-block gate M_2(f, f) by a full 2^16 Walsh-Hadamard transform
  D  strict margin of the gate polynomial P_{k,s} for k = 2..12, s = 0..7 (exact, by
     separability of the polynomial for fixed selector), plus exhaustive checks at (2,0), (2,1)
  E  monomial count of P_{k,s} by symbolic expansion (k = 2..6, s = 0..7)
  F  brute-force minimum densities on a small base (2-variable AND) and its two-way
     selector composition L(h)(z,x,y) = h(x) if z=+1 else h(y), by exact LP over every support
  G  closed forms of the iterated recurrences

Usage: check_independent_sign_density.py [--mutate N]   (N in 1,2,4,5 must fail with rc 1)
"""
import sys
from fractions import Fraction
from itertools import combinations

MUT = 0


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def sgnv(bit):
    return 1 - 2 * bit  # bit 0 -> +1, bit 1 -> -1


def chi(mask, u):
    return -1 if bin(mask & u).count("1") & 1 else 1


def wht(vals):
    a = list(vals)
    h = 1
    n = len(a)
    while h < n:
        for i in range(0, n, 2 * h):
            for j in range(i, i + h):
                x, y = a[j], a[j + h]
                a[j], a[j + h] = x + y, x - y
        h *= 2
    return a


# ---------------------------------------------------------------- A
P_CONST = -6 if MUT == 1 else -8


def p_of(u):
    x = [sgnv((u >> i) & 1) for i in range(7)]
    return (P_CONST + 15 * x[0] + 11 * x[1] + 5 * x[2] + 15 * x[3]
            + 13 * x[4] + 5 * x[5] + 2 * x[6] - 3 * x[0] * x[1])


def q_of(u):
    x = [sgnv((u >> i) & 1) for i in range(7)]
    return (-10 + 19 * x[0] + 15 * x[1] + 5 * x[2] + 20 * x[3] + 16 * x[4]
            + 8 * x[5] + 2 * x[6] - 3 * x[0] * x[1] * x[2] + 2 * x[0] * x[3])


def section_a():
    pv = [p_of(u) for u in range(128)]
    if any(v == 0 for v in pv):
        fail("p vanishes")
    f = [1 if v > 0 else -1 for v in pv]
    qv = [q_of(u) for u in range(128)]
    if min(f[u] * pv[u] for u in range(128)) != 1:
        fail("f*p min != 1")
    if min(f[u] * qv[u] for u in range(128)) != 2:
        fail("f*q min != 2")
    if max(pv) != 55 or max(qv) != 74 or min(pv) != -77:
        fail("extremes of p, q")
    if sum(1 for v in f if v > 0) != 50:
        fail("positive count")
    W = wht(f)
    supp = [s for s in range(128) if W[s] != 0]
    if W[0] != -28:
        fail("mean of f")
    if W[0b11] != 0:
        fail("x1x2 coefficient should vanish")
    q_masks = [0, 1, 2, 4, 8, 16, 32, 64, 0b111, 0b1001]
    if any(W[s] == 0 for s in q_masks):
        fail("q not Fourier supported")
    # Remark 3.3: all-positive vertex and its 7 one-flip neighbours
    vals = [pv[0]] + [pv[1 << i] for i in range(7)]
    if vals != [55, 31, 39, 45, 25, 29, 45, 51]:
        fail("remark values")
    # monotone: raising any coordinate (bit 1 -> 0) never lowers f
    for u in range(128):
        for i in range(7):
            if (u >> i) & 1 and f[u & ~(1 << i)] < f[u]:
                fail("f not monotone")
    # Section 5 example: x1 = x4 = -1, others +1: p = 1, projection (drop -3 x1 x2) = -2
    u = 1 | 8
    if pv[u] != 1 or pv[u] - (-3 * sgnv(1) * sgnv(0)) != -2:
        fail("projection example")
    print("A base: p,q strict (margins 1,2), max 55/74, min p -77, positives 50, |W_f|=%d, "
          "W(0)=-28, W(x1x2)=0, q in W_f, monotone" % len(supp))
    return pv, f, len(supp)


# ---------------------------------------------------------------- B
def section_b(pv):
    for s in range(8):
        lo, hi = None, None
        for u in range(128 << s):
            x = u & 127
            zbits = u >> 7
            P = pv[x] + 28 * sum(sgnv((zbits >> j) & 1) - 1 for j in range(s))
            G = (1 if pv[x] > 0 else -1) if zbits == 0 else -1
            if G * P < 1:
                fail("P_s not strict at s=%d" % s)
            lo = P if lo is None or P < lo else lo
            hi = P if hi is None or P > hi else hi
        if lo != -77 - 56 * s or hi != 55:
            fail("range of P_s at s=%d" % s)
    print("B padded: P_s strict on all 2^(7+s) points, range [-77-56s, 55], s=0..7")


# ---------------------------------------------------------------- C
def section_c(f):
    # bits 0-1: z1,z2 ; bits 2-8: block 1 ; bits 9-15: block 2 ; M_2(f,f)
    N = 1 << 16
    vals = [0] * N
    for u in range(N):
        z1, z2 = sgnv(u & 1), sgnv((u >> 1) & 1)
        a = f[(u >> 2) & 127]
        b = f[(u >> 9) & 127]
        w = (z1 == 1) + (z2 == 1)
        vals[u] = 1 if w == 2 else (-1 if w == 0 else (a if z1 == 1 else b))
    # monotone
    for u in range(N):
        for i in range(16):
            if (u >> i) & 1 and vals[u & ~(1 << i)] < vals[u]:
                fail("M_2 not monotone")
    W = wht(vals)
    Wf = wht(f)
    mixed = 0
    blockok = True
    for s in range(N):
        t, s1, s2 = s & 3, (s >> 2) & 127, (s >> 9) & 127
        if s1 and s2 and W[s] != 0:
            mixed += 1
        if s1 and not s2:
            # predicted: 2^-2 * chi_t(e1) * fhat(s1); e1 = (z1=+1, z2=-1)
            pred = chi(t, 0b10) * Wf[s1] * (N // 4) // 128
            if W[s] != pred:
                blockok = False
    if mixed or not blockok:
        fail("M_2 Fourier structure")
    pure = [t for t in range(4) if W[t] != 0]
    print("C gate M_2(f,f): monotone on 2^16, mixed block coefficients 0, block coefficients = "
          "chi_t(e_j) fhat(s)/4, pure-z support %s, |W|=%d" % (pure, sum(1 for v in W if v)))


# ---------------------------------------------------------------- D
def section_d(pv):
    pos = [v for v in pv if v > 0]
    neg = [v for v in pv if v < 0]
    pmin, pmax = min(pv), max(pv)
    worst = None
    for k in range(2, 13):
        for s in range(8):
            Cs = (38 if MUT == 2 else 39) + 28 * s
            B = (31 * k + 22 * k * s) if MUT == 4 else (3100 * k + 2200 * k * s)
            Plo, Phi = -77 - 56 * s, 55
            # P_s on positive / negative points of G_s
            Gpos_lo = min(pos)          # positives of G_s: z all +1, x positive
            Gneg_hi = -1                # max of P_s on negatives (odd-valued, x negative gives <= -1)
            # selector: a = number of +1 among z_1..z_{k-1}, b = z_k (+1/-1)
            for a in range(k):
                for b in (0, 1):
                    w = a + b
                    base = B * (k - 2 + w - (k - w))
                    if w >= 2:  # M = +1 : minimum must be >= 1
                        m = base + a * 2 * Cs * pmin + Plo
                        if m < 1:
                            fail("margin w>=2 k=%d s=%d" % (k, s))
                    elif w == 0:
                        m = -(base + Phi)
                        if m < 1:
                            fail("margin w=0 k=%d s=%d" % (k, s))
                    elif b == 1:  # e^(k): P = P_s
                        m = min(Gpos_lo, -Gneg_hi)
                    else:  # e^(j), j<k: P = 2 Cs p(x^j) + P_s
                        m = min(2 * Cs * min(pos) + Plo, -(2 * Cs * max(neg) + Phi))
                        if m < 1:
                            fail("margin e_j k=%d s=%d" % (k, s))
                    worst = m if worst is None or m < worst else worst
    # exhaustive at (k,s) = (2,0) and (2,1)
    for s in (0, 1):
        Cs = (38 if MUT == 2 else 39) + 28 * s
        B = 3100 * 2 + 2200 * 2 * s
        n2 = 7 + s
        Ps = []
        Gs = []
        for u in range(1 << n2):
            x, zb = u & 127, u >> 7
            P = pv[x] + 28 * sum(sgnv((zb >> j) & 1) - 1 for j in range(s))
            Ps.append(P)
            Gs.append((1 if pv[x] > 0 else -1) if zb == 0 else -1)
        f = [1 if v > 0 else -1 for v in pv]
        mn = None
        for zz in range(4):
            z1, z2 = sgnv(zz & 1), sgnv(zz >> 1)
            w = (z1 == 1) + (z2 == 1)
            for x1 in range(128):
                t1 = B * (z1 + z2) + Cs * (1 + z1) * pv[x1]
                for y in range(1 << n2):
                    P = t1 + Ps[y]
                    M = 1 if w == 2 else (-1 if w == 0 else (f[x1] if z1 == 1 else Gs[y]))
                    v = M * P
                    if mn is None or v < mn:
                        mn = v
        if mn < 1:
            fail("exhaustive margin s=%d" % s)
    print("D gate polynomial: strict for k=2..12, s=0..7 (worst margin %d); exhaustive 2^16, 2^17 ok"
          % worst)


# ---------------------------------------------------------------- E
def poly_p(var_offset):
    # monomials as frozensets of variable indices
    c = {frozenset(): -8}
    for i, a in enumerate([15, 11, 5, 15, 13, 5, 2]):
        c[frozenset([var_offset + i])] = a
    c[frozenset([var_offset, var_offset + 1])] = -3
    return c


def padd(a, b, scale=1):
    for m, v in b.items():
        a[m] = a.get(m, 0) + scale * v


def pmul_var(poly, var):
    out = {}
    for m, v in poly.items():
        out[m ^ frozenset([var])] = out.get(m ^ frozenset([var]), 0) + v
    return out


def section_e():
    for k in range(2, 7):
        for s in range(8):
            Cs, B = 39 + 28 * s, 3100 * k + 2200 * k * s
            P = {frozenset(): B * (k - 2)}
            for j in range(k):
                padd(P, {frozenset([j]): B})
            off = k
            for j in range(k - 1):
                pj = poly_p(off)
                padd(P, pj, Cs)
                padd(P, pmul_var(pj, j), Cs)
                off += 7
            last = poly_p(off)
            for j in range(s):
                padd(last, {frozenset([off + 7 + j]): 28, frozenset(): -28})
            padd(P, last)
            cnt = sum(1 for v in P.values() if v != 0)
            want = 17 * k - 7 + s + (1 if MUT == 5 else 0)
            if cnt != want:
                fail("monomial count k=%d s=%d: %d" % (k, s, cnt))
    print("E monomial count of P_{k,s} = 17k-7+s for k=2..6, s=0..7")


# ---------------------------------------------------------------- F  exact LP
def lp_feasible(rows, rhs, sense):
    """Is there real w with  sum_j rows[i][j] w_j  (>= if sense[i]=='>' else <=)  rhs[i] ?
    Phase-I simplex with Bland's rule, exact Fractions; w split into w+ - w-."""
    m = len(rows)
    nv = len(rows[0])
    # columns: w+ (nv), w- (nv), slack (m), artificial (m)
    T = []
    for i in range(m):
        r = rows[i]
        sl = [Fraction(0)] * m
        sl[i] = Fraction(-1 if sense[i] == '>' else 1)
        row = [Fraction(v) for v in r] + [Fraction(-v) for v in r] + sl
        b = Fraction(rhs[i])
        if b < 0:
            row = [-v for v in row]
            b = -b
        art = [Fraction(0)] * m
        art[i] = Fraction(1)
        T.append(row + art + [b])
    ncol = 2 * nv + m + m
    basis = [2 * nv + m + i for i in range(m)]
    # objective: minimise sum of artificials -> reduced costs
    obj = [Fraction(0)] * (ncol + 1)
    for i in range(m):
        for j in range(ncol + 1):
            obj[j] -= T[i][j]
    for i in range(m):
        obj[2 * nv + m + i] += 1
    while True:
        enter = None
        for j in range(ncol):
            if obj[j] < 0:
                enter = j
                break
        if enter is None:
            break
        best, leave = None, None
        for i in range(m):
            if T[i][enter] > 0:
                r = T[i][-1] / T[i][enter]
                if best is None or r < best or (r == best and basis[i] < basis[leave]):
                    best, leave = r, i
        if leave is None:
            return True  # unbounded phase-I cannot happen; treat as feasible
        piv = T[leave][enter]
        T[leave] = [v / piv for v in T[leave]]
        for i in range(m):
            if i != leave and T[i][enter] != 0:
                fct = T[i][enter]
                T[i] = [a - fct * b for a, b in zip(T[i], T[leave])]
        fct = obj[enter]
        obj = [a - fct * b for a, b in zip(obj, T[leave])]
        basis[leave] = enter
    return obj[-1] == 0


def min_density(n, fvals, masks, strict):
    """Minimum support size over subsets of `masks` admitting a (strict / non-strict) sign rep."""
    pts = range(1 << n)
    for size in range(0, len(masks) + 1):
        for S in combinations(masks, size):
            if size == 0:
                continue
            rows, rhs, sense = [], [], []
            for u in pts:
                r = [chi(s, u) for s in S]
                if strict:
                    rows.append([fvals[u] * v for v in r])
                    rhs.append(1)
                    sense.append('>')
                else:
                    rows.append(r)
                    if fvals[u] > 0:
                        rhs.append(0)
                        sense.append('>')
                    else:
                        rhs.append(-1)
                        sense.append('<')
            if lp_feasible(rows, rhs, sense):
                return size, S
    return None, None


def section_f():
    # base h = AND of two variables (value +1 only at (+1,+1)); 0 in W_h
    h = [1 if u == 0 else -1 for u in range(4)]
    Wh = wht(h)
    Wh_masks = [s for s in range(4) if Wh[s] != 0]
    d_in_h, _ = min_density(2, h, Wh_masks, True)
    d_h, _ = min_density(2, h, list(range(4)), True)
    dS_in_h, _ = min_density(2, h, Wh_masks, False)
    # L(h): bit0 = z, bits1-2 = x, bits3-4 = y
    L = []
    for u in range(32):
        z = sgnv(u & 1)
        L.append(h[(u >> 1) & 3] if z == 1 else h[(u >> 3) & 3])
    WL = wht(L)
    WL_masks = [s for s in range(32) if WL[s] != 0]
    mixed = [s for s in WL_masks if (s >> 1) & 3 and (s >> 3) & 3]
    if mixed:
        fail("L(h) has mixed masks")
    dL_in, SL = min_density(5, L, WL_masks, True)
    dL_inS, SLS = min_density(5, L, WL_masks, False)
    # proven parts of the block-doubling bound: |R1|+|R2| >= 3 (d_in(h) - 1)
    lemma = 3 * (d_in_h - 1)
    if dL_inS < lemma or dL_in < lemma:
        fail("block-doubling bound violated on the small base")
    has_const = 0 in SL
    print("F small base h=AND2: d(h)=%d d_in(h)=%d d_in^nonstrict(h)=%d | L(h) n=5 |W|=%d: "
          "d_in^strict=%d (a minimum support %s constant), d_in^nonstrict=%d; "
          "proven bound 3(d_in-1)=%d; strict '+1' form 3 d_in - 2 = %d"
          % (d_h, d_in_h, dS_in_h, len(WL_masks), dL_in,
             "with" if has_const else "without", dL_inS, lemma, 3 * d_in_h - 2))
    return d_in_h, dL_in, dL_inS


# ---------------------------------------------------------------- G
def section_g():
    u, v, n = 9, 10, 7
    for r in range(1, 13):
        u, v, n = 5 * u - 1, 5 * v - 2, 3 * n + 3
        if 4 * u != 35 * 5 ** r + 1 or 2 * v != 19 * 5 ** r + 1 or 2 * n != 17 * 3 ** r - 3:
            fail("M3 iteration closed form r=%d" % r)
        if 4 * (v - u) != 3 * 5 ** r + 1:
            fail("M3 gap")
    u, v, n = 9, 10, 7
    for r in range(1, 13):
        u, v, n = 3 * u - 1, 3 * v - 2, 2 * n + 1
        if 2 * u != 17 * 3 ** r + 1 or v != 9 * 3 ** r + 1 or n + 1 != 8 * 2 ** r:
            fail("L2 iteration closed form r=%d" % r)
    tot_s = tot_n = 0
    for nn in range(16, 201):
        k, s = nn // 8, nn % 8
        ub = 17 * k - 7 + s
        vs = (19 * k - 9 + s) if k >= 3 else (28 + s)
        vn = 19 * k - 10 + s
        tot_s += vs - ub
        tot_n += vn - ub
    print("G closed forms r=1..12 ok; sum over n=16..200 of strict gaps %d, non-strict gaps %d"
          % (tot_s, tot_n))


def main():
    global MUT, P_CONST
    selected = set("ABCDEFG")
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--mutate" and i + 1 < len(args):
            MUT = int(args[i + 1])
            P_CONST = -6 if MUT == 1 else -8
            i += 2
        elif args[i] == "--sections" and i + 1 < len(args):
            raw = [s.strip().upper() for s in args[i + 1].split(",") if s.strip()]
            if not raw or any(s not in "ABCDEFG" or len(s) != 1 for s in raw):
                fail("usage: [--mutate N] [--sections A,B,C,D,E,F,G]")
            selected = set(raw)
            i += 2
        else:
            fail("usage: [--mutate N] [--sections A,B,C,D,E,F,G]")
    pv, f, wf = section_a()
    if "A" in selected:
        sys.stdout.flush()
    if "B" in selected:
        section_b(pv); sys.stdout.flush()
    if "C" in selected:
        section_c(f); sys.stdout.flush()
    if "D" in selected:
        section_d(pv); sys.stdout.flush()
    if "E" in selected:
        section_e(); sys.stdout.flush()
    if "F" in selected:
        section_f(); sys.stdout.flush()
    if "G" in selected:
        section_g(); sys.stdout.flush()
    label = ",".join(sorted(selected))
    print("ALL SELECTED CHECKS PASS (%s)" % label, flush=True)


if __name__ == "__main__":
    main()

"""Check 4: combinatorics behind the n = 5 threshold, and an audit of the n <= 4 proof.

(A) Local AM-GM harvest test, n = 1..8. A boost eta*1_A at the sample type c can be paid
    for by wasted wealth on all i.i.d. laws only if (necessary condition, by the Newton
    polytope of the multinomial monomials) the count vector of c lies in the convex hull
    of count vectors of samples y that CAN waste wealth while psi(c) < 1:
      - y has a unique maximum and it is positive (Lemma 18),
      - y is not below c in sorted order (else psi(y) = 1 forces psi(c) = 1, Lemma 19).
    Only y supported on supp(c) matter. Values are abstract: u_1 < ... < u_L with the
    first q of them <= 0. For n <= 4 an exact separating weight vector is produced and
    verified in rationals (so no local harvest exists); for n >= 5 hull members are listed.
    This ignores the mean-zero constraint and actual T values: it is necessary, not sufficient.

(B) Audit of the package's n <= 4 proof (Table 1 weights, claims 1-3 of Step 4b), with the
    paper's definition of r(c): entries in (-a, M) if M > 0, in (-a, 0] if M <= 0, and the
    package's own key (r, s, r_max, 1{M>0}). The package's checker treats every interior
    value as positive. Here every sign pattern of the interior values is tried.
"""
import itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog


def compositions(n, L):
    for cut in itertools.combinations(range(1, n), L - 1):
        parts = [b - a for a, b in zip((0,) + cut, cut + (n,))]
        yield tuple(parts)


def sorted_le(y, c):  # y, c count vectors over the same ordered values
    sy = [i for i, k in enumerate(y) for _ in range(k)]
    sc = [i for i, k in enumerate(c) for _ in range(k)]
    return all(a <= b for a, b in zip(sy, sc))


def count_vectors(n, L):
    for ms in itertools.combinations_with_replacement(range(L), n):
        v = [0] * L
        for i in ms:
            v[i] += 1
        yield tuple(v)


def waste_candidates(c, q):
    n, L = sum(c), len(c)
    out = []
    for y in count_vectors(n, L):
        top = max(i for i in range(L) if y[i] > 0)
        if top >= q and y[top] == 1 and not sorted_le(y, c):
            out.append(y)
    return out


def separate_exact(c, Y):
    """Find w with w.(y - c) >= 1 for all y in Y; verify exactly in rationals."""
    if not Y:
        return True
    L = len(c)
    D = np.array([[y[i] - c[i] for i in range(L)] for y in Y], dtype=float)
    res = linprog(np.zeros(L), A_ub=-D, b_ub=-np.ones(len(Y)), bounds=[(-1e4, 1e4)] * L, method='highs')
    if res.status != 0:
        return False
    for den in (1, 10, 100, 1000, 10 ** 4, 10 ** 6):
        w = [F(round(x * den), den) for x in res.x]
        if all(sum(w[i] * (y[i] - c[i]) for i in range(L)) > 0 for y in Y):
            return True
    return None  # LP says separable but rounding failed (not expected)


def in_hull(c, Y):
    if not Y:
        return False, None
    L = len(c)
    A = np.array(Y, dtype=float).T
    res = linprog(np.zeros(len(Y)), A_eq=np.vstack([A, np.ones(len(Y))]),
                  b_eq=np.array(list(c) + [1.0]), bounds=[(0, None)] * len(Y), method='highs')
    if res.status == 0:
        sup = [(Y[j], round(res.x[j], 4)) for j in range(len(Y)) if res.x[j] > 1e-9]
        return True, sup
    return False, None


print("(A) local harvest test")
for n in range(1, 9):
    total = members = 0
    exact_sep = 0
    first = None
    for L in range(1, n + 1):
        for c in compositions(n, L):
            for q in range(0, L + 1):
                Y = waste_candidates(c, q)
                total += 1
                hit, sup = in_hull(c, Y)
                if hit:
                    members += 1
                    if first is None or (L, c) < (first[0], first[1]):
                        first = (L, c, q, sup)
                elif n <= 4:
                    r = separate_exact(c, Y)
                    exact_sep += (r is True)
    line = f"n={n}: (c, sign) types={total}, in hull={members}"
    if n <= 4:
        line += f", exact separating weights verified for {exact_sep}/{total - members}"
    if first:
        L, c, q, sup = first
        line += f"; e.g. counts over {L} values {c} (first {q} values <= 0) = convex comb. of {sup}"
    print(line)

print()
print("(B) audit of the package's n <= 4 induction (Table 1 weights, true signed key)")
table = {(0, 0, 0): [0, 0], (1, 1, 1): [0, 1, 0], (2, 1, 2): [0, 1, 0], (2, 2, 1): [0, 2, 3, 0],
         (3, 1, 3): [0, 1, 0], (3, 2, 1): [0, 1, 10, 0], (3, 2, 2): [0, 3, 4, 0], (3, 3, 1): [0, 1, 10, 15, 0]}


def true_key(y, signs):
    """y = tuple of value indices: 0 = -a, 1..s = z_j, s+1 = B. signs[j] = True if z_j > 0."""
    s = len(signs)
    val_pos = lambda i: (i == s + 1) or (1 <= i <= s and signs[i - 1])
    M = max(y)
    if M == 0:
        inter = []
    elif val_pos(M):
        inter = [x for x in y if 0 < x < M]
    else:  # M <= 0: entries in (-a, 0]
        inter = [x for x in y if x > 0]
    r = len(inter)
    sd = len(set(inter))
    rmax = inter.count(max(inter)) if inter else 0
    return (r, sd, rmax, 1 if val_pos(M) else 0)


def patterns(n):  # interior multiplicities of c(1) = (-a ... , z's, B), as in the package
    out = []
    for r in range(0, n):
        for s in range(0, r + 1):
            if s == 0 and r > 0:
                continue
            if s == 0:
                out.append(())
            else:
                for comp in compositions(r, s):
                    out.append(comp)
    return out


viol = []
for n in (2, 3, 4):
    for comp in patterns(n):
        s = len(comp)
        r = sum(comp)
        c = tuple([0] * (n - 1 - r) + [j + 1 for j in range(s) for _ in range(comp[j])] + [s + 1])
        if (n - 1 - r) < 0:
            continue
        key3 = (r, s, max([comp[-1]]) if s else 0) if s else (0, 0, 0)
        key3 = (r, s, comp[-1]) if s else (0, 0, 0)
        if key3 not in table:
            continue
        w = table[key3]
        for k_nonpos in range(0, s + 1):
            signs = tuple([False] * k_nonpos + [True] * (s - k_nonpos))
            kc = true_key(c, signs)
            ec = sum(w[x] for x in c)
            for y in itertools.combinations_with_replacement(range(s + 2), n):
                ey = sum(w[x] for x in y)
                if ey < ec and not (true_key(y, signs) < kc):
                    viol.append((n, c, signs, y, ey, ec, true_key(y, signs), kc))
print(f"claim 2 violations (e(y) < e(c) but key(y) not smaller): {len(viol)}")
seen = set()
for v in viol:
    n, c, signs, y, ey, ec, ky, kc = v
    tag = (n, c, signs)
    if tag in seen:
        continue
    seen.add(tag)
    print(f"  n={n} c={c} (z_j>0: {signs}) y={y}: e(y)={ey} < e(c)={ec}, key(y)={ky} >= key(c)={kc}")
print("index legend: 0 = -a, 1..s = interior values z_1 < ... < z_s, s+1 = B")

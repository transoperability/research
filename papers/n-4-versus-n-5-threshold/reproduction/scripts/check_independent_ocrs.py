"""Independent exact checker: single-sample, single-item online contention resolution.

Model: n elements arrive in a fixed order; element i is active with unknown
probability p_i, sum p_i <= 1; one independent sample Y_i per element.
A policy may use all samples and every activity bit seen so far.
All arithmetic is exact (Fraction) or integer fixed point rounded outward.

  A  n = 4, order known: eight-row table, C_i >= 1/2 on the whole simplex
  B  n = 4, order not known in advance: sixteen-row table, C_i >= 1/2
  C  n = 4, threshold policies only: balance <= 107545/215784 < 1/2
  D  n = 5, every online policy, even with known order: <= 323/647 and <= 272/545
  E  general n: upper bounds for n = 42, n = 82 and in the limit
  F  Lemma for the threshold deficit: four-term positivity, envelope signs
  G  Algorithm 3 >= 0.48424; shifted version (14/1000) >= 0.48567, by
     exhaustive interval subdivision of the continuous parameter region
  H  Algorithm 3 on (8/25, 60 copies of 17/1500): below the uniform limit

Usage: python3 check_independent_ocrs.py [--mutate K]   (K = 1..9, must fail)
"""
import sys
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

def _parse_mutate(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--mutate":
        try:
            k = int(argv[2])
        except ValueError:
            k = -1
        if 1 <= k <= 9:
            return k
    sys.stderr.write("Usage: python3 check_independent_ocrs.py [--mutate K]   (K = 1..9)\n")
    sys.exit(2)


MUT = _parse_mutate(sys.argv)
BAD = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info != "" else ""))
    if not ok:
        BAD.append(name)


# ---------- homogeneous polynomials in p_1..p_n and p_0 = 1 - sum p ----------
def pmul(a, b):
    r = {}
    for x, u in a.items():
        for y, v in b.items():
            k = tuple(s + t for s, t in zip(x, y))
            r[k] = r.get(k, 0) + u * v
    return r


def simplex_check(n, table, den):
    """Coefficients of C_i - 1/2 in the monomials of the simplex; min and count."""
    N = n + 1

    def e(j):
        return tuple(int(t == j) for t in range(N))
    p = [{e(j): 1} for j in range(n)]
    q = [{e(k): 1 for k in range(N) if k != j} for j in range(n)]
    one = {e(k): 1 for k in range(N)}
    low = []
    for i in range(n):
        tot = {}
        for S in product((0, 1), repeat=n):
            ps = {(0,) * N: 1}
            for j in range(n):
                ps = pmul(ps, p[j] if S[j] else q[j])
            for D, w in table[S].items():
                if D[i]:
                    r = ps
                    for j in range(i):
                        r = pmul(r, q[j] if D[j] else one)
                    for m, c in r.items():
                        tot[m] = tot.get(m, 0) + c * w
        deg = n + i
        worst = None
        for m in product(range(deg + 1), repeat=N):
            if sum(m) != deg:
                continue
            c, left = 1, deg
            for x in m:
                c *= comb(left, x)
                left -= x
            v = 2 * tot.get(m, 0) - den * c
            worst = v if worst is None else min(worst, v)
        low.append(worst)
    return low


def parse(rows, den, n):
    t = {}
    for S, r in rows.items():
        d = {}
        for tok in r.split():
            D, w = tok.split(":")
            d[tuple(map(int, D))] = int(w)
        t[tuple(map(int, S))] = d
    return t, all(sum(d.values()) == den for d in t.values()) and len(t) == 2 ** n


KNOWN = {
    "000": "0011:2 0111:1 1111:5", "100": "0111:4 1111:4",
    "010": "0011:4 1111:4", "110": "0011:2 0111:3 1111:3",
    "001": "0001:4 1111:4", "101": "0001:2 0101:2 0111:1 1111:3",
    "011": "0001:4 1011:2 0111:1 1111:1", "111": "0001:4 0101:2 1011:2"}
if MUT == 1:
    KNOWN["000"] = "0011:3 0111:1 1111:4"
full = {S + y: r for S, r in KNOWN.items() for y in "01"}
tab, stoch = parse(full, 8, 4)
low = simplex_check(4, tab, 8)
check("A1 rows are probability vectors", stoch)
check("A2 n=4 known order: all simplex coefficients of C_i - 1/2 >= 0", min(low) >= 0, low)

OPEN = {
    "0000": "0111:1 1011:1 1111:2", "0001": "0011:1 0101:1 1001:1 1111:1",
    "0010": "0001:1 0111:1 1011:1 1101:1", "0011": "0100:2 0101:1 1001:1",
    "0100": "0111:2 1011:2", "0101": "0011:2 0110:1 1011:1",
    "0110": "0001:2 0101:1 1011:1", "0111": "0101:1 0110:3",
    "1000": "0111:2 1111:2", "1001": "0010:2 0101:1 1111:1",
    "1010": "0001:2 0111:1 1101:1", "1011": "0101:4",
    "1100": "0011:2 0111:1 1011:1", "1101": "0001:4",
    "1110": "0001:2 0011:2", "1111": "0000:4"}
if MUT == 2:
    OPEN["1011"] = "0111:4"
tab, stoch = parse(OPEN, 4, 4)


def online(tab, n):
    # law of the first i+1 decisions must depend only on the samples of the first
    # i+1 arrivals and on the total number of active samples
    for i in range(n):
        seen = {}
        for S, d in tab.items():
            law = {}
            for D, w in d.items():
                law[D[:i + 1]] = law.get(D[:i + 1], 0) + w
            if seen.setdefault((S[:i + 1], sum(S)), law) != law:
                return False
    return True


low = simplex_check(4, tab, 4)
check("B1 rows are probability vectors", stoch)
check("B2 table is executable without knowing the order in advance", online(tab, 4))
check("B3 n=4 unknown order: all simplex coefficients of C_i - 1/2 >= 0", min(low) >= 0, low)


# ---------- duals ----------
def prob_s(P, S):
    r = F(1)
    for x, y in zip(P, S):
        r *= x if y else 1 - x
    return r


def dual_threshold(rows, n):
    W = sum(sum(w) for _, w in rows)
    tot = F(0)
    for S in product((0, 1), repeat=n):
        best = F(0)
        for t in range(n + 1):
            sc = F(0)
            for P, w in rows:
                r = prob_s(P, S)
                for i in range(t, n):
                    sc += w[i] * r
                    r *= 1 - P[i]
            best = max(best, sc)
        tot += best
    return tot / W


def dual_general(rows, n):
    """Maximum over all policies using the samples and all past activity bits."""
    W = sum(sum(w) for _, w in rows)

    def value(i, pr):
        if i == n or not any(pr):
            return F(0)
        idle = value(i + 1, [a * (1 - P[i]) for a, (P, _) in zip(pr, rows)])
        take = sum((w[i] * a for a, (_, w) in zip(pr, rows)), F(0))
        skip = value(i + 1, [a * P[i] for a, (P, _) in zip(pr, rows)])
        return idle + max(take, skip)
    return sum(value(0, [prob_s(P, S) for P, _ in rows])
               for S in product((0, 1), repeat=n)) / W


def rows_of(txt):
    out = []
    for line in txt.strip().split("\n"):
        a, b = line.split("|")
        out.append(([F(x) for x in a.split()], [int(x) for x in b.split()]))
    return out


R4 = rows_of("""1/2 1/2 0 0|50 17 33 0
1/2 0 1/2 0|67 33 0 67
0 1/2 1/2 0|67 0 33 67
1/3 1/3 1/3 0|0 113 113 339""")
if MUT == 3:
    R4[3][1][3] = 33
v = dual_threshold(R4, 4)
check("C  n=4 threshold policies", v == F(107545, 215784) and v < F(1, 2), v)

R5a = rows_of("""0 0 1/3 2/3 0|0 0 0 12 18
0 0 1/2 1/2 0|16 0 0 0 0
0 0 2/3 1/3 0|0 0 24 0 0
0 0 1 0 0|0 0 0 10 0
1/3 0 0 2/3 0|0 0 27 0 0
1/3 0 1/3 1/3 0|27 0 0 81 243
1/3 0 2/3 0 0|0 0 27 0 0
1/2 0 0 1/2 0|16 0 0 0 0
1/2 0 1/2 0 0|16 0 0 0 0
1/2 1/2 0 0 0|32 32 64 0 0
1 0 0 0 0|0 2 0 0 0""")
R5b = rows_of("""0 0 1/4 3/4 0|0 0 0 168 224
0 0 1/2 1/2 0|0 96 0 0 0
0 0 2/3 1/3 0|0 351 0 0 0
0 0 3/4 1/4 0|0 0 792 0 0
0 0 1 0 0|0 0 0 424 0
0 1/4 0 3/4 0|0 0 128 0 0
0 1/4 1/2 1/4 0|0 0 0 960 3840
0 1/4 3/4 0 0|0 0 768 0 0
0 1/3 0 2/3 0|0 0 243 0 0
0 1/3 2/3 0 0|0 0 243 0 0
0 1/2 0 1/2 0|0 240 0 0 0
0 1/2 1/4 1/4 0|0 0 0 192 768
0 1/2 1/2 0 0|0 504 0 0 0
0 2/3 0 1/3 0|0 27 0 0 0
0 1 0 0 0|0 0 0 0 40
1/2 1/2 0 0 0|768 768 1536 0 0""")
if MUT == 4:
    R5a[5][1][4] = 24
check("D0 every instance has total mass 1",
      all(sum(P) == 1 for P, _ in R4 + R5a + R5b))
v = dual_general(R5a, 5)
check("D1 n=5 all policies, 11 instances", v == F(323, 647) and v < F(1, 2), v)
v = dual_general(R5b, 5)
check("D2 n=5 all policies, 16 instances", v == F(272, 545) and v < F(1, 2), v)


# ---------- E: general n ----------
def expneg(x, lower):
    """Rational bound for e^{-x}, 0 <= x <= 2, by an alternating partial sum."""
    k = 25 if lower else 26
    return sum((-x) ** j / factorial(j) for j in range(k + 1))


def ub(E, p0, p1, q):
    return (E * (1 - q * p0) + q * p0) / (2 * q * p0 + E * (q * p1 + 2 - q))


def finite(m, r, q):
    b = 1 - (1 - q) / r
    return ub((1 - F(1, m)) ** (2 * m), (1 - q) * b ** r,
              q * b ** r + (1 - q) ** 2 * b ** (r - 1), q)


def limit(q):
    x = expneg(1 - q, True)
    return ub(expneg(F(2), True), (1 - q) * x, (q + (1 - q) ** 2) * x, q)


q0 = F(1, 2) if MUT == 5 else F(2, 5)
check("E1 m=2 prefix, three equal: 201/403", finite(2, 2, F(1, 3)) == F(201, 403))
a, b = finite(20, 20, q0), finite(40, 40, q0)
check("E2 n=42 bound < 0.496216", a < F(496216, 10 ** 6), float(a))
check("E3 n=82 bound < 0.496070", b < F(496070, 10 ** 6), float(b))
a, b = limit(q0), limit(F(49, 125))
check("E4 limit bounds < 0.495925 and < 0.495924",
      a < F(495925, 10 ** 6) and b < F(495924, 10 ** 6), (float(a), float(b)))


# ---------- F: threshold-deficit lemma ----------
def bern_pos(c, u0, u1, v0, v1, depth=0):
    """Positivity of sum c[i][j] u^i v^j on a box, by Bernstein coefficients."""
    du, dv = len(c) - 1, len(c[0]) - 1

    def shift(row, lo, hi, d):
        t = [sum(row[i] * comb(i, k) * lo ** (i - k) for i in range(k, d + 1)) * (hi - lo) ** k
             for k in range(d + 1)]
        return [sum(F(comb(k, i), comb(d, i)) * t[i] for i in range(k + 1)) for k in range(d + 1)]
    m = [shift(row, v0, v1, dv) for row in c]
    m = list(zip(*[shift(list(col), u0, u1, du) for col in zip(*m)]))
    if min(min(r) for r in m) > 0:
        return True
    if depth > 12:
        return False
    if depth % 2:
        h = (u0 + u1) / 2
        return bern_pos(c, u0, h, v0, v1, depth + 1) and bern_pos(c, h, u1, v0, v1, depth + 1)
    h = (v0 + v1) / 2
    return bern_pos(c, u0, u1, v0, h, depth + 1) and bern_pos(c, u0, u1, h, v1, depth + 1)


def falling(kmax):
    """1 - prod_{j<k}(1 - j u) as coefficient lists in u."""
    out, cur = {}, [1]
    for k in range(1, kmax + 1):
        j = k - 1
        new = cur + [0]
        for t in range(len(cur)):
            new[t + 1] -= j * cur[t]
        cur = new
        out[k] = [1 - cur[0]] + [-x for x in cur[1:]]
    return out


one_minus = falling(5)
P = [[F(0)] * 4 for _ in range(5)]      # (a2 - a3 + a4 - a5)/q^2, powers u^i q^j
for k in range(2, 6):
    for t, x in enumerate(one_minus[k]):
        if x:
            P[t][k - 2] += (-1) ** k * F(k - 1, 2 * factorial(k + 1)) * x
check("F1 leading four terms divisible by u", all(x == 0 for x in P[0]))
if MUT == 6:
    P[1][1] *= 2
check("F2 a2-a3+a4-a5 > 0 for every r >= 2 and 0 < q <= 1",
      bern_pos(P[1:], F(0), F(1, 2), F(0), F(1)))
# k(k+1) < (k-1)^2 (k+2) for k >= 3: with k = m+3 the gap is m^3 + 8m^2 + 17m + 8
check("F3 tail ratio polynomial identity",
      all((k - 1) ** 2 * (k + 2) - k * (k + 1) == (k - 3) ** 3 + 8 * (k - 3) ** 2 + 17 * (k - 3) + 8
          for k in range(3, 9)))
g3 = [[F(1, 4), F(-3, 10), F(1, 6), F(-5, 84)]]
check("F4 third derivative of the envelope gap > 0", bern_pos(g3, F(0), F(1), F(0), F(1)))
elo, ehi = expneg(F(1), True), expneg(F(1), False)
check("F5 envelope slope at 1 is negative", F(19, 4) * ehi - F(7, 4) < 0)
PHI = F(3, 2) * ehi - F(1, 2)
check("F6 Phi(1) = 3/(2e) - 1/2 < (1 - 1/e)/12", PHI < (1 - ehi) / 12, float(PHI))

# ---------- G: interval subdivision; numbers are integers over 2^40 ----------
B = 40
U = 1 << B


def up(x, y):
    return -((-x * y) >> B)


def dn(x, y):
    return (x * y) >> B


def exp_box(x):
    """(lo, hi) for 2^40 e^{-x/2^40}, 0 <= x <= 2*2^40."""
    lo = hi = tl = th = U
    for k in range(1, 22):
        tl, th = (tl * x) // (k * U), -((-th * x) // (k * U))
        if k & 1:
            lo, hi = lo - th, hi - tl
        else:
            lo, hi = lo + tl, hi + th
    return max(lo - 4, 0), hi + 4


G = 4096
KTAB = []                               # (-ln(1-M) - M)/M^2 rounded up, M = i/4096
for i in range(G // 2 + 1):
    s, pw = 0, U
    for j in range(40):
        s += -(-pw // (j + 2))
        pw = -((-pw * i) // G)
    KTAB.append(s + -((-pw * G) // (42 * (G - i))) + 1)
PHIU = int(PHI * U) + 1


def certify(target, delta, limit_boxes=600000):
    """Loss <= target for all a >= 0, b >= 0, a + b <= 1, 0 <= W <= min(a,b) b."""
    T = int(F(target) * U)
    d = int(F(delta) * U) + 1 if delta else 0
    stack, count = [(0, U, 0, U, 0, U >> 2)], 0
    while stack:
        a0, a1, b0, b1, w0, w1 = stack.pop()
        count += 1
        if count > limit_boxes:
            return None
        if a0 + b0 > U:
            continue
        A1, B1 = min(a1, U - b0), min(b1, U - a0)
        M = min(A1, B1, U >> 1)
        if w0 > up(M, B1):
            continue
        W1 = min(w1, up(M, B1))
        k = KTAB[-((-M * G) >> B)]
        g1 = exp_box(B1 + up(k, W1))[0]
        cub = up(up(up(A1, A1), U - a0), U - (a0 >> 1))
        c = U + dn(U - A1, B1) - cub + (3 * dn(a0, w0) >> 1)
        if B1:
            c += dn((3 * U - A1 - M) >> 1, (w0 * w0) // B1)
        loss = up(PHIU, U - dn(g1, max(c, 0)))
        if d:
            s0, s1 = a0 + b0, min(U, A1 + B1)
            sq = U + up(s1, s1)
            qs = []
            for x in (dn(U - A1, g1), up(U - a0, exp_box(b0)[1])):
                qs.append(up(up(x, x), sq) - dn(x, s0) + 1)
            # convex in x, so the maximum over the interval is at an endpoint
            m = max(qs)
            loss += up(d, m) if m > 0 else -dn(d - 1, -m)
        if loss <= T:
            continue
        wd = (a1 - a0, b1 - b0, 3 * (w1 - w0) >> 1)
        j = wd.index(max(wd))
        if wd[j] < 1 << 12:
            return None
        if j == 0:
            h = (a0 + a1) >> 1
            stack += [(a0, h, b0, b1, w0, w1), (h, a1, b0, b1, w0, w1)]
        elif j == 1:
            h = (b0 + b1) >> 1
            stack += [(a0, a1, b0, h, w0, w1), (a0, a1, h, b1, w0, w1)]
        else:
            h = (w0 + w1) >> 1
            stack += [(a0, a1, b0, b1, w0, h), (a0, a1, b0, b1, h, w1)]
    return count


t1 = F(1, 2) - (F(4844, 10 ** 4) if MUT == 7 else F(48424, 10 ** 5))
n1 = certify(t1, 0)
check("G1 Algorithm 3 balance >= 0.48424", n1 is not None, n1)
n2 = certify(F(1, 2) - F(48567, 10 ** 5), F(1, 1000) if MUT == 9 else F(14, 1000))
check("G2 shifted Algorithm 3 balance >= 0.48567", n2 is not None, n2)


# ---------- H: Algorithm 3 directly from its definition ----------
def sentinel(p):
    n, law, tail = len(p), [], [F(1)] * (len(p) + 1)
    memo = {}
    for i in range(n):
        if p[i] not in memo:
            d = [F(1)]
            for j in range(n):
                if j != i:
                    d = [(d[t] if t < len(d) else 0) * (1 - p[j]) + (d[t - 1] * p[j] if t else 0)
                         for t in range(len(d) + 1)]
            memo[p[i]] = p[i] * sum(x * (F(1, 2) if z == 0 else F(1, z + 1)) for z, x in enumerate(d))
        law.append(memo[p[i]])
    for i in range(n - 1, -1, -1):
        tail[i] = tail[i + 1] * (1 - p[i])
    return (1 - sum(law)) * tail[0] + sum(law[i] * tail[i + 1] for i in range(n))


big = F(1, 61) if MUT == 8 else F(8, 25)
v = sentinel([big] + [(1 - big) / 60] * 60)
poi = 1 - F(5, 2) * ehi + 3 * expneg(F(2), True)
check("H1 uniform limit 1 - 5/(2e) + 3/e^2 > 0.486307", poi > F(486307, 10 ** 6), float(poi))
check("H2 unequal instance on 61 elements is below the uniform limit", v < F(48583, 10 ** 5) and v < poi,
      float(v))

print("RESULT", "FAIL " + str(len(BAD)) if BAD else "PASS")
sys.exit(1 if BAD else 0)

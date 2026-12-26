"""Independent exact checker for an explicit Theta(sqrt n) consistent path system
and a topological-minor lift, written from the definitions of
D. Cizma and N. Linial, "Metric Approximations of Consistent Path Systems",
arXiv:2601.21982v2 (Definitions 2.1-2.3, Proposition 2.4, Lemma 4.2,
Open Problems 6.1 and 6.4).

Checks (all exact, integers / Fractions only):
  A  words of P_q on Z_n, n = q^2+1, X = {+-1, +-q}, m = q-1: well defined,
     4(q-1) axis words, (q-2)^2 one-letter words; full n x n path system is
     consistent (every subpath is the system path).
  B  Lemma 4.2 hypotheses for X = {+-1,+-q}, m = q-1, d = 2 (brute force).
  C  upper bound: graph metric of Cay(Z_n, {+-1,+-q}); exact max stretch over
     all ordered pairs equals (q-1)/2.
  D  lower bound without Proposition 2.5: a nonnegative combination of path
     inequalities and triangle inequalities of an arbitrary metric is checked
     coefficient by coefficient to equal (q-1)(S1+Sq) <= 2*stretch*(S1+Sq).
  E  extension to K_n (n not of the form q^2+1): consistency, and
     ((q-1)/2)^2 <= 4n.
  F  subdivision lift and leaf attachment: exhaustive over all consistent path
     systems on several small graphs and all edges used as one-edge paths.
  G  two-generator axis length in Z_n: max m over all pairs equals
     isqrt(n)-1 at n = q^2+1 and never exceeds isqrt(n)-1.

Usage: python3 -I -B check_independent_path_systems.py [--mutate K]   (K = 1..6)
Exit 0 iff every check passes.
"""
import sys
from fractions import Fraction
from itertools import combinations

MUT = 0


def isqrt(n):
    r = 0
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r


# ---------------------------------------------------------------- A
def pq_words(q):
    n = q * q + 1
    words = {}
    for gen in (1, n - 1, q, n - q):
        for l in range(1, q):
            y = (l * gen) % n
            if y in words:
                return n, None
            words[y] = (gen,) * l
    axis = len(words)
    for y in range(1, n):
        if y not in words:
            words[y] = (y,)
    if MUT == 2:
        words[2] = (2,)  # break subword closure: (1,1) shortened illegally
    return n, words, axis


def paths_from_words(n, words):
    P = {}
    for u in range(n):
        P[(u, u)] = (u,)
        for v in range(n):
            if u != v:
                seq = [u]
                for g in words[(v - u) % n]:
                    seq.append((seq[-1] + g) % n)
                P[(u, v)] = tuple(seq)
    return P


def consistent(V, P):
    for u in V:
        for v in V:
            p = P[(u, v)]
            if p[0] != u or p[-1] != v or len(set(p)) != len(p):
                return False
            if P[(v, u)] != tuple(reversed(p)):
                return False
            for i in range(len(p)):
                for j in range(i, len(p)):
                    if P[(p[i], p[j])] != p[i:j + 1]:
                        return False
    return True


# ---------------------------------------------------------------- B
def lemma42_hyp(q):
    n = q * q + 1
    m = q - 1
    X = (1, n - 1, q, n - q)
    for g in X:
        o = 1
        while (o * g) % n != 0:
            o += 1
        if o <= 2 * m:
            return False
    for g in X:
        for h in X:
            if h == g or (g + h) % n == 0:
                continue
            for i in range(-m, m + 1):
                for j in range(-m, m + 1):
                    if (i * g - j * h) % n == 0 and (i, j) != (0, 0):
                        return False
    # g^m as a sum of at most d = 2 elements of X
    for g in X:
        target = (m * g) % n
        if not any((a + b) % n == target for a in X for b in X):
            return False
    return True


# ---------------------------------------------------------------- C
def cayley_dist(n, gens):
    dist = [[-1] * n for _ in range(n)]
    for s in range(n):
        dist[s][s] = 0
        frontier = [s]
        k = 0
        while frontier:
            k += 1
            nxt = []
            for x in frontier:
                for g in gens:
                    y = (x + g) % n
                    if dist[s][y] < 0:
                        dist[s][y] = k
                        nxt.append(y)
            frontier = nxt
    return dist


def max_stretch(n, P, rho):
    best = Fraction(1)
    for (u, v), p in P.items():
        if u == v:
            continue
        L = sum(rho[p[i]][p[i + 1]] for i in range(len(p) - 1))
        r = Fraction(L, rho[u][v])
        if r > best:
            best = r
    return best


# ---------------------------------------------------------------- D
def key(a, b):
    return (a, b) if a < b else (b, a)


def add_ineq(acc, lhs, rhs, coeff_stretch_rhs, mult_stretch):
    """Add  sum(lhs) - [stretch?] * sum(rhs) <= 0 , scaled.  acc = (c0, c1):
    c0[pair] coefficient without stretch, c1[pair] coefficient of stretch."""
    c0, c1 = acc
    for e in lhs:
        if mult_stretch:
            c1[e] = c1.get(e, 0) + 1
        else:
            c0[e] = c0.get(e, 0) + 1
    for e in rhs:
        if mult_stretch or coeff_stretch_rhs:
            c1[e] = c1.get(e, 0) - 1
        else:
            c0[e] = c0.get(e, 0) - 1


def lower_certificate(q, P):
    n = q * q + 1
    c0, c1 = {}, {}
    acc = (c0, c1)
    for u in range(n):
        for step, short in ((1, (q, n - 1)), (q, (n - q, n - 1))):
            far = (u + (q - 1) * step) % n
            p = P[(u, far)]
            # path must be the axis path of q-1 equal steps
            if len(p) != q or any((p[i + 1] - p[i]) % n != step for i in range(q - 1)):
                return False
            # path inequality: rho(P) - stretch * rho(u, far) <= 0
            add_ineq(acc, [key(p[i], p[i + 1]) for i in range(q - 1)], [key(u, far)], True, False)
            # triangle inequality via the two-letter shortcut, times stretch:
            mid = (u + short[0]) % n
            if (mid + short[1]) % n != far:
                return False
            add_ineq(acc, [key(u, far)], [key(u, mid), key(mid, far)], False, True)
    S1 = {key(u, (u + 1) % n) for u in range(n)}
    Sq = {key(u, (u + q) % n) for u in range(n)}
    want0 = {e: q - 1 for e in S1 | Sq}
    want1 = {e: -2 for e in S1 | Sq}
    if MUT == 3:
        want1[key(0, 1)] = -1
    clean0 = {e: c for e, c in c0.items() if c != 0}
    clean1 = {e: c for e, c in c1.items() if c != 0}
    return clean0 == want0 and clean1 == want1 and len(S1 & Sq) == 0


# ---------------------------------------------------------------- F
def simple_paths(adj, s, t):
    out = []
    stack = [(s, (s,))]
    while stack:
        x, p = stack.pop()
        if x == t:
            out.append(p)
            continue
        for y in adj[x]:
            if y not in p:
                stack.append((y, p + (y,)))
    return out


def all_consistent(Vn, edges):
    adj = {v: [] for v in range(Vn)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    pairs = list(combinations(range(Vn), 2))
    options = [simple_paths(adj, a, b) for a, b in pairs]
    res = []

    def ok_partial(P):
        for (a, b), p in P.items():
            for i in range(len(p)):
                for j in range(i + 1, len(p)):
                    x, y = p[i], p[j]
                    sub = p[i:j + 1]
                    if (x, y) in P and P[(x, y)] != sub:
                        return False
                    if (y, x) in P and P[(y, x)] != tuple(reversed(sub)):
                        return False
        return True

    def rec(k, P):
        if k == len(pairs):
            full = dict(P)
            for v in range(Vn):
                full[(v, v)] = (v,)
            res.append(full)
            return
        a, b = pairs[k]
        for p in options[k]:
            P[(a, b)] = p
            P[(b, a)] = tuple(reversed(p))
            if ok_partial(P):
                rec(k + 1, P)
            del P[(a, b)]
            del P[(b, a)]

    rec(0, {})
    return res


def lift_subdivide(Vn, P, u, v):
    w = Vn
    Q = {}
    for (a, b), p in P.items():
        out = [p[0]]
        for i in range(len(p) - 1):
            if {p[i], p[i + 1]} == {u, v}:
                out.append(w)
            out.append(p[i + 1])
        Q[(a, b)] = tuple(out)
    Q[(w, w)] = (w,)
    for x in range(Vn):
        via_v = v in P[(u, x)]
        if MUT == 4:
            via_v = False
        p = (w,) + (Q[(v, x)] if via_v else Q[(u, x)])
        Q[(w, x)] = p
        Q[(x, w)] = tuple(reversed(p))
    return Vn + 1, Q


def attach_leaf(Vn, P, r):
    z = Vn
    Q = dict(P)
    Q[(z, z)] = (z,)
    for x in range(Vn):
        p = (z,) + P[(r, x)]
        Q[(z, x)] = p
        Q[(x, z)] = tuple(reversed(p))
    return Vn + 1, Q


# ---------------------------------------------------------------- G
def max_axis_two_gen(n):
    best = 0
    for g1 in range(1, n):
        for g2 in range(1, n):
            m = 0
            while True:
                l = m + 1
                seen = set()
                good = True
                for g in (g1, g2):
                    for s in (1, -1):
                        for k in range(1, l + 1):
                            y = (s * k * g) % n
                            if y == 0 or y in seen:
                                good = False
                            seen.add(y)
                if not good or 4 * l > n - 1:
                    break
                m = l
            if m > best:
                best = m
    return best


# ---------------------------------------------------------------- main
def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        MUT = int(sys.argv[2])
    fails = 0
    total = 0

    def rec(name, ok, info):
        nonlocal fails, total
        total += 1
        if not ok:
            fails += 1
        print(("PASS " if ok else "FAIL ") + name + " " + info)

    for q in range(3, 11):
        n, words, axis = pq_words(q)
        P = paths_from_words(n, words)
        okA = words is not None and axis == 4 * (q - 1) and (n - 1 - axis) == (q - 2) ** 2 \
            and consistent(range(n), P)
        rec("A_consistent_q%d" % q, okA, "n=%d axis_words=%d one_letter=%d" % (n, axis, n - 1 - axis))
        rec("B_lemma42_hyp_q%d" % q, lemma42_hyp(q), "X={+-1,+-%d} m=%d d=2" % (q, q - 1))
        rho = cayley_dist(n, (1, n - 1, q, n - q))
        s = max_stretch(n, P, rho)
        target = Fraction(q - 1, 2) if MUT != 1 else Fraction(q, 2)
        rec("C_upper_q%d" % q, s == max(Fraction(1), target), "max_stretch=%s" % s)
        rec("D_lower_cert_q%d" % q, lower_certificate(q, P), "stretch>=%s for every metric" % Fraction(q - 1, 2))

    for n in (11, 12, 13, 15, 18, 20, 26, 30):
        q = isqrt(n - 1)
        n0 = q * q + 1
        _, words, _ = pq_words(q)
        P0 = paths_from_words(n0, words)
        P = {}
        for u in range(n):
            for v in range(n):
                if u < n0 and v < n0:
                    P[(u, v)] = P0[(u, v)]
                elif u == v:
                    P[(u, v)] = (u,)
                else:
                    P[(u, v)] = (u, v)
        okE = consistent(range(n), P) and (q - 1) * (q - 1) <= 16 * n
        rec("E_extend_n%d" % n, okE, "q=%d lower=(q-1)/2=%s" % (q, Fraction(q - 1, 2)))

    graphs = {
        "K4": (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        "C5": (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        "K23": (5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
        "W4": (5, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3)]),
    }
    for name, (Vn, E) in graphs.items():
        systems = all_consistent(Vn, E)
        lifts = 0
        okF = len(systems) > 0
        for P in systems:
            for a, b in E:
                if P[(a, b)] != (a, b):
                    continue
                V2, Q = lift_subdivide(Vn, P, a, b)
                V3, R = attach_leaf(V2, Q, a)
                lifts += 1
                if not (consistent(range(V2), Q) and consistent(range(V3), R)):
                    okF = False
                for x in range(Vn):
                    for y in range(Vn):
                        if tuple(t for t in Q[(x, y)] if t != Vn) != P[(x, y)]:
                            okF = False
        rec("F_lift_" + name, okF, "systems=%d lifts=%d" % (len(systems), lifts))

    for n in range(5, 39):
        b = max_axis_two_gen(n)
        L = isqrt(n)
        want_eq = (L * L + 1 == n)
        bound = L - 1 if MUT != 5 else L - 2
        okG = b <= bound and ((not want_eq) or b == L - 1)
        if MUT == 6 and n == 17:
            okG = b == L
        rec("G_axis_n%d" % n, okG, "max_m=%d isqrt=%d" % (b, L))

    print("SUMMARY total=%d fail=%d" % (total, fails))
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

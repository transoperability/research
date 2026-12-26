#!/usr/bin/env python3
"""
independent_check_wild_matching.py

Independent checker for the note on wild-matching Ramsey numbers
(arXiv:2612.40025v1, Crawford, Dawkins, Heath, Henderschedt, Schwieder).
Written separately from verify_wild_matching_ramsey.py; standard library only,
no file access, no network.

Definitions (as in arXiv:2612.40025v1, p. 2): K_n carries a maximum matching M
coloured wild; every other edge gets one of k colours.  A copy of G_i is
"coloured i" if each of its edges is colour i or wild.  r_M(G_1..G_k) is the
least n such that every such colouring has some G_i coloured i.  Because all
maximum matchings of K_n are equivalent under Sym(n), M is fixed as
{01, 23, 45, ...}.

Checks
  A  exhaustive search (own backtracking, path-search pruning) for cycle targets
  B  srg(16,6,2,2): both graphs, and full F_2 solvability of the condition
     "every 4-cycle has odd lift sign" (Gaussian elimination over all 4-cycles)
  C  spectral case analysis of Lemma 2A for 3 <= k <= 100000
  D  Singer perfect-difference-set colourings with the wild matching x ~ -x
  E  Theorem 1A blow-up constructions
  F  arithmetic of Corollary 2B (pigeonhole + deletion)
Exit code 0 iff every check matches the expected value.
"""
import sys
from itertools import combinations, permutations
from math import isqrt

FAIL = []


def report(tag, ok, detail):
    print("%s %s %s" % (tag, "OK" if ok else "MISMATCH", detail))
    if not ok:
        FAIL.append(tag)


# ---------------------------------------------------------------- A
def avoid_exists(n, lengths):
    """True iff K_n with wild matching {2i,2i+1} admits a colouring of the other
    edges with len(lengths) colours and no cycle C_{lengths[c]} coloured c."""
    k = len(lengths)
    wild = set((2 * i, 2 * i + 1) for i in range(n // 2))
    edges = [(u, v) for v in range(n) for u in range(v) if (u, v) not in wild]
    # adjacency per colour as bit masks, wild edges present in every colour
    adj = [[0] * n for _ in range(k)]
    for (u, v) in wild:
        for c in range(k):
            adj[c][u] |= 1 << v
            adj[c][v] |= 1 << u
    same = len(set(lengths)) == 1

    def path_exists(A, s, t, steps, used):
        # is there a path s -> t with exactly `steps` edges avoiding `used`?
        if steps == 1:
            return (A[s] >> t) & 1 == 1
        m = A[s] & ~used & ~(1 << t)
        while m:
            b = m & -m
            x = b.bit_length() - 1
            m ^= b
            if path_exists(A, x, t, steps - 1, used | b):
                return True
        return False

    def closes_cycle(c, u, v):
        L = lengths[c]
        A = adj[c]
        return path_exists(A, u, v, L - 1, (1 << u) | (1 << v))

    def bt(i, maxc):
        if i == len(edges):
            return True
        u, v = edges[i]
        top = min(k - 1, maxc + 1) if same else k - 1
        for c in range(top + 1):
            A = adj[c]
            A[u] |= 1 << v
            A[v] |= 1 << u
            if not closes_cycle(c, u, v):
                if bt(i + 1, max(maxc, c)):
                    return True
            A[u] &= ~(1 << v)
            A[v] &= ~(1 << u)
        return False

    # a target made only of wild edges cannot occur (matching has no cycle)
    return bt(0, -1)


def check_A():
    cases = [
        # (n, cycle lengths, expected avoid_exists)
        (7, (4, 4, 4), True), (8, (4, 4, 4), False),      # r_M(C4;3) = 8
        (5, (5, 5), True), (6, (5, 5), False),            # r_M(C5,C5) = 6
        (6, (5, 6), True), (7, (5, 6), False),            # r_M(C5,C6) = 7
        (7, (5, 7), True), (8, (5, 7), False),            # r_M(C5,C7) = 8
        (8, (5, 8), True), (9, (5, 8), False),            # r_M(C5,C8) = 9 (extension)
        (4, (3, 3), True), (5, (3, 3), False),            # sanity: r_M(3,3) = 5 (paper p.8)
        (5, (4, 5), True), (6, (4, 5), False),            # sanity: r_M(C4,C5) = 6 (paper Cor 4.2)
    ]
    for n, Ls, exp in cases:
        got = avoid_exists(n, Ls)
        report("A_n%d_C%s" % (n, "_C".join(map(str, Ls))), got == exp,
               "avoiding colouring exists=%s (expected %s)" % (got, exp))


# ---------------------------------------------------------------- B
def rook(u, v):
    return u != v and (u // 4 == v // 4 or u % 4 == v % 4)


SHR = {(1, 0), (3, 0), (0, 1), (0, 3), (1, 1), (3, 3)}


def shrikhande(u, v):
    return ((v // 4 - u // 4) % 4, (v % 4 - u % 4) % 4) in SHR


def is_srg16622(adj):
    for u in range(16):
        if adj(u, u) or sum(1 for v in range(16) if adj(u, v)) != 6:
            return False
        for v in range(16):
            if adj(u, v) != adj(v, u):
                return False
            if u != v and sum(1 for w in range(16) if adj(u, w) and adj(v, w)) != 2:
                return False
    return True


def odd_signing_exists(adj):
    E = [(u, v) for u in range(16) for v in range(u + 1, 16) if adj(u, v)]
    idx = dict((e, i) for i, e in enumerate(E))
    rhs = 1 << len(E)
    pivots = {}
    count = 0
    for Q in combinations(range(16), 4):
        a = Q[0]
        for p in permutations(Q[1:]):
            if p[0] > p[2]:
                continue
            cyc = (a,) + p
            if not all(adj(cyc[i], cyc[(i + 1) % 4]) for i in range(4)):
                continue
            count += 1
            row = rhs
            for i in range(4):
                x, y = cyc[i], cyc[(i + 1) % 4]
                row ^= 1 << idx[(min(x, y), max(x, y))]
            for b in range(len(E) - 1, -1, -1):
                if (row >> b) & 1:
                    if b in pivots:
                        row ^= pivots[b]
                    else:
                        pivots[b] = row
                        break
            else:
                if row:
                    return False, count
    return True, count


def check_B():
    for name, adj, k4 in (("L2(4)", rook, True), ("Shrikhande", shrikhande, False)):
        s = is_srg16622(adj)
        has_k4 = any(all(adj(x, y) for x, y in combinations(Q, 2))
                     for Q in combinations(range(16), 4))
        sol, cnt = odd_signing_exists(adj)
        report("B_" + name, s and has_k4 == k4 and not sol,
               "srg(16,6,2,2)=%s K4=%s four-cycles-read-before-contradiction=%d odd-signing-solvable=%s" % (s, has_k4, cnt, sol))


# ---------------------------------------------------------------- C
def check_C(kmax=100000):
    surv = []
    for k in range(3, kmax + 1):
        n = k * k - k + 2
        h = n // 2
        r1, r2 = isqrt(k - 2), isqrt(k)
        sq1, sq2 = r1 * r1 == k - 2, r2 * r2 == k
        w = isqrt(k * (k - 2))
        if w * w == k * (k - 2):
            report("C_nonsquare", False, "k(k-2) square at k=%d" % k)
        sixT = n * (k - 1) if k % 2 else n * k
        cands = []
        if sq1 and k % r1 == 0:
            cands.append((-k // r1, 0))
        if sq2 and k % r2 == 0:
            cands.append((0, -k // r2))
        for a, b in cands:
            # a = m+ - m- with m+ + m- = h-1 ; b = r+ - r- with r+ + r- = h
            if abs(a) > h - 1 or (a + h - 1) % 2 or abs(b) > h or (b + h) % 2:
                continue
            tr3 = k ** 3 + (a * (k - 2) * r1 if sq1 else 0) + (b * k * r2 if sq2 else 0)
            if tr3 == sixT:
                surv.append(k)
    report("C_spectral_survivors", surv == [6], "k in [3,%d] surviving tr A = 0 and tr A^3 = 6T: %s" % (kmax, surv))


# ---------------------------------------------------------------- D
def perfect_difference_set(q):
    N = q * q + q + 1
    k = q + 1

    def rec(D, start, diffs):
        if len(D) == k:
            return D
        for x in range(start, N):
            new = set()
            ok = True
            for a in D:
                for d in ((x - a) % N, (a - x) % N):
                    if d in diffs or d in new:
                        ok = False
                        break
                    new.add(d)
                if not ok:
                    break
            if ok:
                r = rec(D + [x], x + 1, diffs | new)
                if r:
                    return r
        return None
    return rec([0, 1], 2, {1, N - 1}), N


def c4_free(n, E):
    nb = [0] * n
    for u, v in E:
        nb[u] |= 1 << v
        nb[v] |= 1 << u
    for u in range(n):
        for v in range(u + 1, n):
            x = nb[u] & nb[v]
            if x & (x - 1):
                return False
    return True


def check_D():
    for q in (2, 3, 4, 5, 7, 8):
        D, N = perfect_difference_set(q)
        M = [(x, N - x) for x in range(1, (N - 1) // 2 + 1)]
        Ms = set(M)
        S = dict((a, set((x - a) % N for x in D)) for a in D)
        classes = dict((a, list(M)) for a in D)
        good = True
        for u in range(N):
            for v in range(u + 1, N):
                if (u, v) in Ms:
                    continue
                cs = [a for a in D if (u + v) % N in S[a]]
                if len(cs) != 1:
                    good = False
                    continue
                classes[cs[0]].append((u, v))
        good = good and all(c4_free(N, classes[a]) for a in D)
        report("D_singer_q%d" % q, good,
               "k=%d: K_%d with wild matching x~-x, no C4 in any colour => r_M(C4;%d) >= %d"
               % (q + 1, N, q + 1, N + 1))


# ---------------------------------------------------------------- E
def clique_free(n, E, t):
    nb = [0] * n
    for u, v in E:
        nb[u] |= 1 << v
        nb[v] |= 1 << u

    def grow(cand, need):
        if need == 0:
            return True
        while cand:
            b = cand & -cand
            x = b.bit_length() - 1
            cand ^= b
            if grow(cand & nb[x], need - 1):
                return True
        return False
    return not grow((1 << n) - 1, t)


def blowup(psi, N, t):
    m = t - 1
    V = m * N
    # greedy maximum matching using only cross-block pairs
    W = []
    used = set()
    order = sorted(range(V), key=lambda x: (x % N, x // N))
    for x in order:
        if x in used:
            continue
        for y in order:
            if y != x and y not in used and y // N != x // N:
                W.append((min(x, y), max(x, y)))
                used.add(x)
                used.add(y)
                break
    Ws = set(W)
    ok_matching = len(W) == V // 2 and all(a // N != b // N for a, b in W)
    classes = [[(j * N + u, j * N + v) for j in range(m) for (u, v) in Ec] + W for Ec in psi]
    classes.append([(x, y) for x in range(V) for y in range(x + 1, V)
                    if x // N != y // N and (x, y) not in Ws] + W)
    return V, classes, ok_matching


def check_E():
    C5 = [tuple(sorted((i, (i + 1) % 5))) for i in range(5)]
    C5c = [tuple(sorted((i, (i + 2) % 5))) for i in range(5)]
    V, cl, okm = blowup([C5, C5c], 5, 3)
    report("E_K3_k3", okm and all(clique_free(V, E, 3) for E in cl),
           "K_%d avoids K3 in 3 colours => r_M(K3;3) >= %d (= 2 r(3,3) - 1)" % (V, V + 1))
    QR = {1, 2, 4, 8, 9, 13, 15, 16}
    P = [(u, v) for u in range(17) for v in range(u + 1, 17) if (v - u) % 17 in QR]
    Pc = [(u, v) for u in range(17) for v in range(u + 1, 17) if (v - u) % 17 not in QR]
    V, cl, okm = blowup([P, Pc], 17, 4)
    report("E_K4_k3", okm and all(clique_free(V, E, 4) for E in cl),
           "K_%d avoids K4 in 3 colours => r_M(K4;3) >= %d (= 3(r(4,4)-1)+1)" % (V, V + 1))

    def gmul(a, b):
        r = 0
        for i in range(4):
            if (b >> i) & 1:
                r ^= a << i
        for i in range(7, 3, -1):
            if (r >> i) & 1:
                r ^= 0b10011 << (i - 4)
        return r
    pw = [1]
    for _ in range(14):
        pw.append(gmul(pw[-1], 2))
    lg = dict((pw[i], i) for i in range(15))
    cls = [[], [], []]
    for u in range(16):
        for v in range(u + 1, 16):
            cls[lg[u ^ v] % 3].append((u, v))
    base = all(clique_free(16, E, 3) for E in cls)
    V, cl, okm = blowup(cls, 16, 3)
    report("E_K3_k4", base and okm and all(clique_free(V, E, 3) for E in cl),
           "K_%d avoids K3 in 4 colours => r_M(K3;4) >= %d (= 2 r(3,3,3) - 1)" % (V, V + 1))


# ---------------------------------------------------------------- F
def check_F():
    ok = True
    for k in range(3, 2001):
        q = k - 1
        n = k * k - k + 2
        nonwild = n * (n - 1) // 2 - n // 2
        need = -(-nonwild // k) + n // 2          # ceil pigeonhole + wild matching
        if n % 2 or need != k * n // 2:
            ok = False
        after = need - q                           # delete a vertex of degree <= q
        if after != q * (q + 1) * (q + 1) // 2 + 1:
            ok = False
        if (k + 1) * (k - 1) <= n - 1:             # forced regularity step
            ok = False
    report("F_cor2B_arithmetic", ok, "pigeonhole/deletion identities for 3<=k<=2000")


def main():
    check_A()
    check_B()
    check_C()
    check_D()
    check_E()
    check_F()
    print("RESULT", "ALL_OK" if not FAIL else "MISMATCH " + ",".join(FAIL))
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())

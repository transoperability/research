# Independent check of the cycle results of the v1.1 addendum on wild-matching Ramsey numbers
# (Crawford, Dawkins, Heath, Henderschedt, Schwieder, arXiv:2612.40025v1).
#
# Definition used (paper p. 2): r_M(G1,G2) is the least n such that in every red/blue colouring of
# E(K_n) - M, where M is a maximum matching coloured wild, there is a copy of G1 whose edges are all
# red or wild, or a copy of G2 whose edges are all blue or wild. All maximum matchings of K_n are
# equivalent under relabelling, so M = {01, 23, 45, ...} is fixed (vertex n-1 unmatched if n is odd).
#
# Standard library only. No file access, no network. Run: python3 -I independent_check_cycles_v1_1.py
import itertools
import sys

FAIL = []


def check(name, ok):
    print(("OK   " if ok else "FAIL ") + name)
    if not ok:
        FAIL.append(name)


def matching(n):
    return {(2 * i, 2 * i + 1) for i in range(n // 2)}


def adj_from(n, edges):
    adj = [0] * n
    for (u, v) in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def has_cycle(n, adj, L):
    """Exact test for a cycle of length exactly L (L >= 3): DFS with the start as minimum vertex."""
    sys.setrecursionlimit(10000)

    def ext(start, cur, used, depth):
        if depth == L:
            return (adj[cur] >> start) & 1 == 1
        cand = adj[cur] & ~used & ~((1 << (start + 1)) - 1)
        while cand:
            lb = cand & -cand
            cand ^= lb
            nxt = lb.bit_length() - 1
            if ext(start, nxt, used | lb, depth + 1):
                return True
        return False

    for st in range(n):
        if ext(st, st, 1 << st, 1):
            return True
    return False


def colour_graphs(n, red_nonM):
    M = matching(n)
    red = set(red_nonM) | M
    blue = {(i, j) for i in range(n) for j in range(i + 1, n) if (i, j) not in red} | M
    return M, adj_from(n, red), adj_from(n, blue)


# ---------------------------------------------------------------- 1. Theorem 4.1 of the source paper: lower bound
def paper_lower_colouring(s, t):
    """Construction in the proof of Theorem 4.1 (p. 13): |A| = floor((s-1)/3), |B| = t-1."""
    a = (s - 1) // 3
    n = t + a - 1
    M = matching(n)
    # choose A as vertices {0, 2, 4, ...}? We need at most one M-edge crossing; take A = whole M-pairs first.
    A = set()
    i = 0
    while len(A) + 2 <= a:
        A |= {2 * i, 2 * i + 1}
        i += 1
    if len(A) < a:
        A.add(2 * i)  # its partner 2i+1 lies in B: the single crossing wild edge (or unmatched vertex)
    red = [(u, v) for u in range(n) for v in range(u + 1, n)
           if (u, v) not in M and ((u in A) != (v in A))]
    return n, red


for (s, t) in [(5, 5), (5, 8), (6, 6), (6, 9), (7, 7), (9, 9)]:
    n, red = paper_lower_colouring(s, t)
    M, R, B = colour_graphs(n, red)
    check("Thm 4.1 colouring K_%d has no red C_%d and no blue C_%d" % (n, s, t),
          not has_cycle(n, R, s) and not has_cycle(n, B, t))

# ---------------------------------------------------------------- 2. K_7 witness for r_M(C6,C6) >= 8
red7 = [(0, 2), (0, 3), (0, 6), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 6), (3, 6)]  # + M = {01,23,45}
M, R, B = colour_graphs(7, red7)
check("package K_7 colouring: no red C6, no blue C6", not has_cycle(7, R, 6) and not has_cycle(7, B, 6))

# ---------------------------------------------------------------- 3. diagonal family, s = 3j
def diagonal_family(j):
    """s = 3j, n = 4j - 1. Y = {1, 3, ..., 2j-1} (partners of the first j matching edges), X = rest.
    Red = all non-M edges inside X (|X| = s - 1). Blue = everything else. Blue cycles use the j hubs of Y
    and segments inside X of size <= 2, with only j - 1 matching edges inside X: length <= 3j - 1."""
    s = 3 * j
    n = 4 * j - 1
    M = matching(n)
    Y = {2 * i + 1 for i in range(j)}
    X = [v for v in range(n) if v not in Y]
    red = [(u, v) for u in X for v in X if u < v and (u, v) not in M]
    return s, n, red


for j in range(2, 5):
    s, n, red = diagonal_family(j)
    M, R, B = colour_graphs(n, red)
    check("diagonal family s=%d: K_%d has no red C_%d and no blue C_%d, so r_M(C%d,C%d) >= %d"
          % (s, n, s, s, s, s, n + 1), not has_cycle(n, R, s) and not has_cycle(n, B, s))


# ---------------------------------------------------------------- 4. exhaustive: no avoiding colouring
def exhaustive_avoid(n, s, t):
    """Pure backtracking over the non-matching edges with complete cycle bookkeeping.
    Returns True iff an avoiding colouring exists."""
    M = matching(n)
    E = [(i, j) for i in range(n) for j in range(i + 1, n) if (i, j) not in M]
    eid = {e: k for k, e in enumerate(E)}

    def cycles(L):
        out = []
        for S in itertools.combinations(range(n), L):
            a0 = S[0]
            for p in itertools.permutations(S[1:]):
                if p[0] < p[-1]:
                    c = (a0,) + p
                    es = [tuple(sorted((c[i], c[(i + 1) % L]))) for i in range(L)]
                    out.append([eid[e] for e in es if e not in M])
        return out

    cyc = [cycles(s), cycles(t)]           # colour 0 = red avoids C_s, colour 1 = blue avoids C_t
    need = [[len(c) for c in cyc[0]], [len(c) for c in cyc[1]]]
    inc = [[[] for _ in E], [[] for _ in E]]
    for col in (0, 1):
        for ci, c in enumerate(cyc[col]):
            for e in c:
                inc[col][e].append(ci)
    cnt = [[0] * len(cyc[0]), [0] * len(cyc[1])]
    # order edges so that cycles fill up early: lexicographic order by vertex works well here
    order = list(range(len(E)))
    sym = (s == t)

    def place(k):
        if k == len(order):
            return True
        e = order[k]
        cols = (0,) if (sym and k == 0) else (0, 1)
        for col in cols:
            bad = False
            touched = []
            for ci in inc[col][e]:
                cnt[col][ci] += 1
                touched.append(ci)
                if cnt[col][ci] == need[col][ci]:
                    bad = True
                    break
            if not bad and place(k + 1):
                return True
            for ci in touched:
                cnt[col][ci] -= 1
        return False

    return place(0)


check("exhaustive: K_6 admits no colouring avoiding red C5 / blue C5 (r_M(C5,C5) <= 6)",
      not exhaustive_avoid(6, 5, 5))
check("exhaustive: K_7 admits a colouring avoiding red C6 / blue C6", exhaustive_avoid(7, 6, 6))
check("exhaustive: K_8 admits no colouring avoiding red C6 / blue C6 (r_M(C6,C6) <= 8)",
      not exhaustive_avoid(8, 6, 6))
check("exhaustive: K_8 admits no colouring avoiding red C6 / blue C7 (r_M(C6,C7) <= 8)",
      not exhaustive_avoid(8, 6, 7))


# ---------------------------------------------------------------- 5. step-1 witness R_s^*
def step1_witness(s):
    a = (s - 1) // 3
    h = a + 1
    b = s - 2 * h
    D = s + 2 * a - 3
    t = 4 * s + a - 11
    n = t + a
    M = matching(n)
    H = [2 * i for i in range(h)]
    A = {2 * h + 2 * i for i in range(D - 1)}
    red = set()
    for x in H:
        for v in range(n):
            if v != x and v not in A:
                red.add(tuple(sorted((x, v))))
    red -= M
    return s, n, h, b, D, t, M, H, A, sorted(red)


for s in range(5, 10):
    s, n, h, b, D, t, M, H, A, red = step1_witness(s)
    Mx, R, B = colour_graphs(n, red)
    degs_ok = all(bin(B[x]).count("1") == D for x in H)
    alive = sum(1 for (u, v) in M if u not in H and u not in A)  # pairs disjoint from H and A
    no_red = not has_cycle(n, R, s)
    red_s1 = has_cycle(n, R, s - 1)
    blue_ct = has_cycle(n, B, t)
    check("R_%d^*: n=%d, %d vertices of blue degree D=%d, alive matching edges=%d (=b-1=%d), "
          "no red C_%d, red C_%d present, blue C_%d PRESENT (so not a Ramsey colouring)"
          % (s, n, h, D, alive, b - 1, s, s - 1, t),
          degs_ok and alive == b - 1 and no_red and red_s1 and blue_ct)

# ---------------------------------------------------------------- 6. integer inequalities of the long-cycle proof
ok = True
for s in range(5, 3001):
    a = (s - 1) // 3
    h = a + 1
    b = s - 2 * h
    D = s + 2 * a - 3
    t = 4 * s + a - 10
    n = t + a
    ok &= 1 <= b <= h
    ok &= 2 * (n // 2) - 2 * h - 2 * (b - 1) - 2 * (D - 1) >= 1          # step 1, matching gaps
    ok &= n - (s - 1) - (2 * D - 1) >= 1                                # step 1, single-vertex gaps
    ok &= D + 1 - a - (s - 2) + 1 >= h                                  # both sides of a cut have >= h
    ok &= (t - (s - 2) + 1) // 2 >= s - h                               # larger side >= s - h
    ok &= n // 2 - a - (s - 2) >= s - 3                                 # matching edges left inside sides
    ok &= (s - 3) - (b - 1) >= b and 2 * ((s - 3) - (b - 1)) >= s - h   # swap case
    t1 = t - 1                                                          # one below: step 1 fails
    n1 = t1 + a
    ok &= 2 * (n1 // 2) - 2 * h - 2 * (b - 1) - 2 * (D - 1) == 0
check("long-cycle proof inequalities for 5 <= s <= 3000 (and step-1 count is exactly 0 one below)", ok)

# ---------------------------------------------------------------- 7. C4 arithmetic at q = 5, 8
ok = True
for q in (5, 8):
    k = q + 1
    n = k * k - k + 2
    total = (n * (n - 1)) // 2 - n // 2 + k * (n // 2)
    ok &= total % k == 0 and total // k - q > (q * (q + 1) ** 2) // 2 and n - 1 == q * q + q + 1
check("C4 at q=5,8: densest class minus a vertex of degree <= k-1 exceeds q(q+1)^2/2", ok)

print("RESULT " + ("ALL_OK" if not FAIL else "FAILED: %d" % len(FAIL)))
sys.exit(1 if FAIL else 0)

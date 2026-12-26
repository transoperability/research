"""Independent checker: prime-power level for Zhuk's Lemma 4.6/4.7 and
the loops L_{p^a} = (Z_q x Z_p, *) with q = p^(a-1),
(x,b)*(y,c) = (x+y mod q, b+c+[x=1 and y=1] mod p).

Checks (exit code 0 iff all pass):
  A  k_pp(n) <= floor(n/2); equality iff n <= 3 or n in {2^a, 2^a+1}; sample values
  B  min ratio k_pp(n)/floor(n/2) over 8 <= n <= 20000 stays above 1/2
  C  lower-bound arithmetic: for 2 <= n <= 200 and the maximising p^a with a >= 2,
     b = p^(a-1) * prod_{q<=n, q!=p} q^(e_q) has N_n | C(b,j) for 1 <= j < p^(a-1)
     and p^a does not divide b
  D  every loop of order 4 is an abelian group (exhaustive over Latin squares)
  E  L_{p^a} for p^a in {8, 9, 16, 25, 27}: loop, central fibre, non-associative,
     |Mlt| = p^q * q, kernel of the action on Z_q = all fibre translations (p^q),
     lower central series length = q exactly
  F  all normalised central extensions of Z4, V4 by Z2 (all nilpotent loops of order 8
     up to the choice of cocycle) and of Z3 by Z3 (all nilpotent loops of order 9):
     max class of Mlt = 4 (order 8) and 3 (order 9)
"""
import sys
from math import comb, gcd
from itertools import permutations, product

FAILS = []


def report(tag, ok, info):
    print(("PASS " if ok else "FAIL ") + tag + " " + str(info))
    if not ok:
        FAILS.append(tag)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def kpp(n):
    best = 1
    for p in range(2, n + 1):
        if is_prime(p):
            e = p
            while e * p <= n:
                e *= p
            best = max(best, e // p)
    return best


# ---------------- A ----------------
okA = True
for n in range(2, 3000):
    k, h = kpp(n), n // 2
    pow2 = n >= 1 and (n & (n - 1)) == 0
    pow2p1 = n >= 2 and ((n - 1) & (n - 2)) == 0
    if k > h:
        okA = False
    if (k == h) != (n <= 3 or pow2 or pow2p1):
        okA = False
table = {6: 2, 7: 2, 15: 4, 31: 9, 63: 16, 127: 32, 8: 4, 9: 4, 16: 8, 27: 9}
vals = {n: kpp(n) for n in table}
okA = okA and all(vals[n] == table[n] for n in table)
report("A kpp_vs_half", okA, vals)

# ---------------- B ----------------
r_min, n_min = 2.0, 0
for n in range(8, 20001):
    r = kpp(n) / (n // 2)
    if r < r_min:
        r_min, n_min = r, n
report("B min_ratio_above_half", r_min > 0.5, (n_min, round(r_min, 4)))

# ---------------- C ----------------
okC = True
cnt = 0
for n in range(2, 201):
    k = kpp(n)
    if k == 1:
        continue
    primes = [q for q in range(2, n + 1) if is_prime(q)]
    N = 1
    for q in primes:
        N *= q
    cand = []
    for p in primes:
        e = p
        while e * p <= n:
            e *= p
        if e // p == k:
            cand.append((p, e))
    p, pa = cand[0]
    b = k
    for q in primes:
        if q != p:
            t = q
            while t <= k:
                t *= q
            b *= t
    if b % pa == 0:
        okC = False
    for j in range(1, k):
        if comb(b, j) % N != 0:
            okC = False
    cnt += 1
report("C lucas_crt_block", okC, cnt)


# ---------------- loop / group utilities ----------------
def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    r = [0] * len(a)
    for i, v in enumerate(a):
        r[v] = i
    return tuple(r)


def closure(gens, n):
    e = tuple(range(n))
    seen = {e}
    frontier = [e]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
        frontier = nxt
    return seen


def lcs_lengths(G, n, gens):
    """gamma_{i+1} = normal closure of {[a, s] : a in gamma_i, s in gens}."""
    sizes = [len(G)]
    cur = G
    while len(cur) > 1:
        comms = set()
        for a in cur:
            ia = inverse(a)
            for s in gens:
                comms.add(compose(compose(ia, inverse(s)), compose(a, s)))
        work = set(comms)
        changed = True
        while changed:
            changed = False
            for c in list(work):
                for s in gens:
                    d = compose(compose(inverse(s), c), s)
                    if d not in work:
                        work.add(d)
                        changed = True
        nxt = closure(list(work), n)
        if len(nxt) == len(cur):
            return None, sizes
        sizes.append(len(nxt))
        cur = nxt
    return len(sizes) - 1, sizes


def mlt_gens(table, n):
    gens = []
    for a in range(n):
        gens.append(tuple(table[a][x] for x in range(n)))
        gens.append(tuple(table[x][a] for x in range(n)))
    return gens


def mlt(table, n):
    return closure(mlt_gens(table, n), n)


def is_loop(table, n):
    for i in range(n):
        if sorted(table[i]) != list(range(n)):
            return False
        if sorted(table[j][i] for j in range(n)) != list(range(n)):
            return False
    return all(table[0][x] == x and table[x][0] == x for x in range(n))


# ---------------- D ----------------
rows = [r for r in permutations(range(4))]
loops4 = 0
okD = True
for r1 in rows:
    if r1[0] != 1:
        continue
    for r2 in rows:
        if r2[0] != 2:
            continue
        for r3 in rows:
            if r3[0] != 3:
                continue
            t = [list(range(4)), list(r1), list(r2), list(r3)]
            if not is_loop(t, 4):
                continue
            loops4 += 1
            for x, y, z in product(range(4), repeat=3):
                if t[t[x][y]][z] != t[x][t[y][z]] or t[x][y] != t[y][x]:
                    okD = False
report("D order4_loops_abelian_groups", okD and loops4 == 4, loops4)


# ---------------- E ----------------
def family_table(p, a):
    q = p ** (a - 1)
    n = p * q
    t = [[0] * n for _ in range(n)]
    for u in range(n):
        x, b = divmod(u, p)
        for v in range(n):
            y, c = divmod(v, p)
            f = 1 if (x == 1 and y == 1) else 0
            t[u][v] = ((x + y) % q) * p + (b + c + f) % p
    return t, q, n


okE = True
infoE = {}
for (p, a) in [(2, 3), (3, 2), (2, 4), (5, 2), (3, 3)]:
    t, q, n = family_table(p, a)
    loop_ok = is_loop(t, n)
    centre_ok = True
    for z in range(p):
        for u in range(n):
            for v in range(n):
                if t[t[z][u]][v] != t[z][t[u][v]] or t[t[u][z]][v] != t[u][t[z][v]] \
                        or t[t[u][v]][z] != t[u][t[v][z]] or t[z][u] != t[u][z]:
                    centre_ok = False
    nonassoc = any(t[t[u][v]][w] != t[u][t[v][w]]
                   for u in range(n) for v in range(n) for w in range(n))
    G = mlt(t, n)
    fibre = [g for g in G if all(g[u] // p == u // p for u in range(n))]
    fibre_trans = all(len({(g[x * p + b] - b) % p for b in range(p)}) == 1
                      for g in fibre for x in range(q))
    cl, sizes = lcs_lengths(G, n, mlt_gens(t, n))
    ok = (loop_ok and centre_ok and nonassoc and len(G) == p ** q * q
          and len(fibre) == p ** q and fibre_trans and cl == q)
    infoE[p ** a] = (len(G), cl, sizes if n <= 16 else len(sizes))
    okE = okE and ok
report("E family_Mlt_wreath_class", okE, infoE)


# ---------------- F ----------------
def ext_table(Q, p, f):
    m = len(Q)
    n = m * p
    t = [[0] * n for _ in range(n)]
    for u in range(n):
        x, b = divmod(u, p)
        for v in range(n):
            y, c = divmod(v, p)
            t[u][v] = Q[x][y] * p + (b + c + f[x][y]) % p
    return t, n


Z4 = [[(i + j) % 4 for j in range(4)] for i in range(4)]
V4 = [[i ^ j for j in range(4)] for i in range(4)]
Z3 = [[(i + j) % 3 for j in range(3)] for i in range(3)]
results = {}
for name, Q, p in [("Z4", Z4, 2), ("V4", V4, 2), ("Z3", Z3, 3)]:
    m = len(Q)
    cells = [(x, y) for x in range(1, m) for y in range(1, m)]
    best = 0
    for vals in product(range(p), repeat=len(cells)):
        f = [[0] * m for _ in range(m)]
        for (x, y), v in zip(cells, vals):
            f[x][y] = v
        t, n = ext_table(Q, p, f)
        cl, _ = lcs_lengths(mlt(t, n), n, mlt_gens(t, n))
        if cl is None:
            best = 99
        else:
            best = max(best, cl)
    results[name] = best
okF = results == {"Z4": 4, "V4": 3, "Z3": 3}
report("F exhaustive_order8_order9", okF, results)

print("RESULT", "ALL_PASS" if not FAILS else "FAILED " + ",".join(FAILS))
sys.exit(0 if not FAILS else 1)

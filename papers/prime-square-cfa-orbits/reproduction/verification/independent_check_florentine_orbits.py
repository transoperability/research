"""Independent exact checker for the prime-square circular Florentine array note
(Wu-Wang-Zha, arXiv:2612.41127v1, Lemma 4.2 orbit framework).

Definitions are taken from the paper:
  * CFA (Sec. 2.2): rows pi_i are permutations of Z_N; an ordered pair of distinct
    symbols occurs at a given nonzero circular distance in at most one row.
  * H_p = {u^p mod p^2 : u unit} (eq. 32); orbit conditions i), ii) of Lemma 4.2.
Orbits are computed by brute force (minimum of the H_p-orbit), not through any
logarithm, so this file does not share code or formulas with the submitted verifiers.
Standard library only; no file access, no network.  Exit code 0 iff all checks pass.
"""
import sys
import random

FAIL = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAIL.append(name)


def setup(p):
    p2 = p * p
    H = sorted({pow(u, p, p2) for u in range(1, p2) if u % p})
    reps = sorted({min(h * x % p2 for h in H) for x in range(1, p2)})
    oid = [None] * p2
    for x in range(1, p2):
        oid[x] = reps.index(min(h * x % p2 for h in H))
    return p2, H, reps, oid


def full_system(vec, oid):
    s = set()
    for x in vec:
        if x == 0 or oid[x] in s:
            return False
        s.add(oid[x])
    return len(s) == len(vec)


def lemma42(T, p):
    p2, H, reps, oid = setup(p)
    for i in range(len(T)):
        if not full_system([x % p2 for x in T[i]], oid):
            return False
        for h in range(i + 1, len(T)):
            if not full_system([(a - b) % p2 for a, b in zip(T[i], T[h])], oid):
                return False
    return True


def cfa_from_matrix(T, p):
    """Build rho_i by eq. (36) with representatives reps, return pi_i = rho_i^{-1}."""
    p2, H, reps, oid = setup(p)
    pis = []
    for row in T:
        rho = [None] * p2
        rho[0] = 0
        for j, r in enumerate(reps):
            for c in H:
                rho[c * r % p2] = c * row[j] % p2
        if sorted(rho) != list(range(p2)):
            return None
        pi = [0] * p2
        for x in range(p2):
            pi[rho[x]] = x
        pis.append(pi)
    return pis


def is_cfa(pis, N):
    """Direct definition: each (a,b,d) with d != 0 appears in at most one row."""
    seen = set()
    for pi in pis:
        if sorted(pi) != list(range(N)):
            return False
        for j in range(N):
            for d in range(1, N):
                key = (pi[j], pi[(j + d) % N], d)
                if key in seen:
                    return False
                seen.add(key)
    return True


WWZ_T = [[1, 2, 3, 4, 6, 7, 9, 12], [19, 38, 8, 27, 16, 35, 24, 32],
         [42, 32, 39, 25, 2, 1, 41, 27], [16, 18, 34, 8, 26, 14, 11, 17],
         [4, 36, 40, 30, 17, 21, 8, 6], [38, 48, 37, 40, 39, 42, 27, 8],
         [13, 40, 4, 10, 1, 28, 5, 37]]
T5 = [[11, 21, 6, 1, 16, 10], [17, 7, 22, 2, 12, 15], [3, 8, 13, 23, 18, 5],
      [14, 9, 4, 19, 24, 20], [5, 11, 7, 13, 19, 21]]
T7D = [[43, 1, 8, 15, 36, 22, 29, 42], [16, 44, 23, 2, 37, 30, 9, 35],
       [24, 45, 17, 38, 3, 10, 31, 21], [18, 4, 39, 25, 32, 11, 46, 7],
       [33, 26, 19, 12, 40, 5, 47, 28], [20, 34, 48, 13, 6, 27, 41, 14],
       [14, 15, 44, 45, 11, 12, 6, 1]]
B8 = [[0] * 7, [0, 1, 2, 3, 4, 5, 6], [0, 2, 4, 6, 1, 3, 5], [0, 4, 1, 5, 2, 6, 3]]
B9 = [[0] * 7, [0, 1, 2, 3, 4, 5, 6], [0, 2, 1, 6, 8, 7, 3], [0, 4, 8, 7, 5, 3, 2],
      [0, 5, 7, 2, 1, 6, 4], [0, 7, 3, 5, 2, 4, 1]]


def explicit_arrays():
    for name, T, p in (("paper T (eq.37), 7x49", WWZ_T, 7), ("note T_5, 5x25", T5, 5),
                       ("note T_7^DAP, 7x49", T7D, 7)):
        check(name + ": Lemma 4.2 conditions", lemma42(T, p))
        pis = cfa_from_matrix(T, p)
        check(name + ": direct CFA definition, all distances", pis is not None and is_cfa(pis, p * p))


def pdm(B, P):
    for i in range(len(B)):
        for h in range(i + 1, len(B)):
            d = [(a - b) % P for a, b in zip(B[i], B[h])]
            if len(set(d)) != len(d):
                return False
    return True


def witt(p):
    p2 = p * p
    tau = {r: pow(r, p, p2) for r in range(1, p)}
    prod = 1
    for r in range(2, p):
        prod = prod * (1 - tau[r]) % p2

    def Lg(x):  # Fermat-quotient style digit, used only for this identity
        return ((1 - pow(x, p - 1, p2)) % p2) // p % p
    dbl = sum(Lg((tau[j] - tau[u]) % p2) for u in range(1, p) for j in range(1, p) if j != u) % p
    return prod == p - 1, dbl == 1


def extension_exists(base, p, oid):
    p2 = p * p
    m = p + 1
    k = len(base)

    def dfs(col, ux, ud):
        if col == m:
            return True
        for v in range(1, p2):
            o = oid[v]
            if ux >> o & 1:
                continue
            nd = []
            ok = True
            for i in range(k):
                d = (v - base[i][col]) % p2
                if d == 0 or (ud[i] >> oid[d] & 1):
                    ok = False
                    break
                nd.append(ud[i] | 1 << oid[d])
            if ok and dfs(col + 1, ux | 1 << o, nd):
                return True
        return False
    return dfs(0, 0, [0] * k)


def scalar_family_test(p, trials, rng):
    """Theorem 1B: {c_u T0} (c_u units, distinct mod p) admits no extra row."""
    p2, H, reps, oid = setup(p)
    m = p + 1
    allok = True
    for _ in range(trials):
        perm = list(range(m))
        rng.shuffle(perm)
        T0 = [rng.choice(H) * reps[perm[j]] % p2 for j in range(m)]
        cs = [(u + p * rng.randrange(p)) % p2 for u in range(1, p)]
        fam = [[cu * x % p2 for x in T0] for cu in cs]
        if not lemma42(fam, p):
            return False, "base family invalid"
        if extension_exists(fam, p, oid):
            allok = False
        # positive control: dropping one scaled row must allow an extension (p >= 5)
        if p >= 5 and not extension_exists(fam[:-1], p, oid):
            return False, "control failed"
    return allok, "ok"


def p3_exhaustive():
    p2, H, reps, oid = setup(3)
    r0 = reps[:]
    rows = []

    def gen(c, cur, used):
        if c == 4:
            if full_system([(a - b) % 9 for a, b in zip(cur, r0)], oid):
                rows.append(cur[:])
            return
        for v in range(1, 9):
            if oid[v] not in used:
                gen(c + 1, cur + [v], used | {oid[v]})
    gen(0, [], frozenset())
    pairs = sum(1 for i in range(len(rows)) for j in range(i + 1, len(rows))
                if full_system([(a - b) % 9 for a, b in zip(rows[i], rows[j])], oid))
    return len(rows), pairs


def dap_shadow_counterexample():
    """Two-row H_5-equivariant CFA whose mod-5 shadow is not of dual-affine-plane form."""
    p = 5
    p2, H, reps, oid = setup(p)
    r0 = [1, 6, 11, 16, 21, 5]      # unit columns all = 1 mod 5, p-multiple in last column
    r1 = [7, 2, 4, 5, 16, 17]
    valid = lemma42([r0, r1], p)
    sh = [x % p for x in r1[:5]]
    # r0 has residue 1 on every unit column, so no column scaling other than the
    # identity preserves it; a DAP word with v != 0 must be a permutation of F_p there.
    not_dap = r1[5] % p != 0 and sorted(sh) != list(range(p))
    return valid and not_dap and is_cfa(cfa_from_matrix([r0, r1], p), 25)


def fiber_check(T, p, pi, c, d, D0, sign):
    """Rows with p-multiple in last column: sign*L(T_{u,j}) = u^{-1}(c_u pi(j) + d_u), T_{u,inf} = D0(u) p,
    with L(x) = (1 - x^(p-1))/p mod p as defined in the note."""
    p2 = p * p

    def Lg(x):
        return ((1 - pow(x, p - 1, p2)) % p2) // p % p
    for idx in range(p - 1):
        row = T[idx]
        u = row[0] % p
        if any(x % p != u for x in row[:p]):
            return False
        if row[p] != D0[u - 1] * p:
            return False
        for j in range(p):
            if sign * Lg(row[j]) % p != pow(u, -1, p) * (c[u - 1] * pi[j] + d[u - 1]) % p:
                return False
    return True


def main():
    rng = random.Random(20261225)
    explicit_arrays()
    check("B_8 (4x7 over Z_8) distinct row differences", pdm(B8, 8))
    check("B_9 (6x7 over Z_9) distinct row differences", pdm(B9, 9))
    primes = [q for q in range(3, 200) if all(q % r for r in range(2, q))]
    check("Witt-carry product and double sum, all odd primes < 200",
          all(all(witt(q)) for q in primes))
    for p, tr in ((3, 5), (5, 5), (7, 3)):
        ok, msg = scalar_family_test(p, tr, rng)
        check("Theorem 1B, random scalar families, p=%d (%s)" % (p, msg), ok)
    n, pairs = p3_exhaustive()
    check("p=3: %d rows compatible with row0, %d compatible pairs (max 2 rows)" % (n, pairs),
          n == 21 and pairs == 0)
    check("DAP-shadow claim fails: explicit 2-row H_5 CFA with non-affine shadow",
          dap_shadow_counterexample())
    st = ([2, 3, 4, 5, 1, 6, 0], [6, 3, 4, 2, 1, 5], [3, 3, 0, 3, 3, 1], [6, 5, 3, 1, 4, 2])
    check("T_7^DAP rows 0..5 do NOT match stated (pi,c,d,D_0) with the note's own sign of L",
          not fiber_check(T7D, 7, *st, sign=1))
    check("T_7^DAP rows 0..5 match stated (pi,c,d,D_0) with L replaced by -L",
          fiber_check(T7D, 7, *st, sign=-1))
    print("RESULT", "ALL PASS" if not FAIL else "FAILED: %d" % len(FAIL))
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())

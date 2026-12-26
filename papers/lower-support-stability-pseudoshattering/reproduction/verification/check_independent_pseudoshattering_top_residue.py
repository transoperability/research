"""Independent check of the top-residue claims k = bq + b - 1 for cyclic cliques
(Alon-Sivashankar, "Pseudoshattering Pairs", arXiv:2606.25055v1).

Written from the statements only, without reading the package's own verifiers.
Checks:
  1. Section 4.2 (PDF p.10): U_{b,r}(q) / N_b(k) = r!/(b-1)! prod_{m=r+1}^{b-1}(m + r/q),
     equal to 1 exactly at r = b - 1 (and r = 0), above 1 for 1 <= r <= b - 2.
  2. Appendix A (PDF p.17): R_5 = 21/20, R_6 = 9/4, so S_3(5) = 20/21.
  3. The stability sum S_b(q) and the thresholds q0(b), b = 3..12; S_b(q) < 1 on a long
     range past 5*ceil(log2 b) + 5 for b = 4..40.
  4. Theorem 1: psi(e) = b*e mod k maps every balanced boundary set to a contiguous b-arc,
     and every packing of q disjoint balanced boundary sets leaves gaps at distances
     q + 1 + c_r (c_r >= 0, sum c_r = q); gap set determines the packing.
  5. Theorem 2 conclusion, by brute force over packings at the partition level:
     Case A (two level sets with excess): Omega and rot01(Omega) are never both good.
     Case B (one level set carries all excess): Omega, sigma, tau, tau*sigma are never all good.
  Mutations M1-M3 must FAIL.
Usage: python3 -I -B check_independent_pseudoshattering_top_residue.py
"""
import sys
import math
import itertools
from fractions import Fraction

FAILS = []


def need(cond, label):
    if not cond:
        FAILS.append(label)
    return cond


def clog2(b):
    L = 0
    while (1 << L) < b:
        L += 1
    return L


# ---------- 1. full-support circular bound vs construction (PDF p.10) ----------
def N_b(b, k):
    q, r = divmod(k, b)
    s = [q] * (b - r) + [q + 1] * r
    out, used = 1, 0
    for i in range(b - 1):
        out *= math.comb(k - used - 1, s[i] - 1)
        used += s[i]
    return out


def U_b(b, k):
    q, r = divmod(k, b)
    return Fraction(q * math.factorial(k - 1),
                    math.factorial(b - 1) * math.factorial(q) ** (b - r) * math.factorial(q + 1) ** r)


def ratio_formula(b, q, r):
    v = Fraction(math.factorial(r), math.factorial(b - 1))
    for m in range(r + 1, b):
        v *= m + Fraction(r, q)
    return v


def check1():
    n = 0
    for b in range(3, 8):
        for q in range(1, 7):
            for r in range(0, b):
                k = b * q + r
                ratio = U_b(b, k) / N_b(b, k)
                if r >= 1:
                    need(ratio == ratio_formula(b, q, r), f"c1 formula b={b} q={q} r={r}")
                if r in (0, b - 1):
                    need(ratio == 1, f"c1 exact b={b} q={q} r={r}")
                else:
                    need(ratio > 1, f"c1 gap b={b} q={q} r={r}")
                n += 1
    return n


# ---------- 2/3. stability sum ----------
def mu(t, k):
    Q, rho = divmod(k, t)
    return math.factorial(t - 1) * math.factorial(Q) ** (t - rho) * math.factorial(Q + 1) ** rho


def L_bt(b, t):
    return 2 if b == 3 else max(4, t - 1)


def S(b, q, Lfun=L_bt):
    k = b * q + b - 1
    w = math.factorial(b - 1) * math.factorial(q) * math.factorial(q + 1) ** (b - 1)
    return sum(Fraction(Lfun(b, t) * (k // t) * (q + 2) * w, mu(t, k)) for t in range(2, b - 1 + 1))


def R_q(q):
    k = 3 * q + 2
    n, m = k // 2, (k + 1) // 2
    return Fraction(math.factorial(n) * math.factorial(m),
                    4 * n * (q + 2) * math.factorial(q) * math.factorial(q + 1) ** 2)


def q0_of(b, top):
    """least q0 with S_b(q) < 1 for all q0 <= q <= top"""
    q0 = top
    while q0 >= 1 and S(b, q0) < 1:
        q0 -= 1
    return q0 + 1


CLAIMED_Q0 = {3: 5, 4: 7, 5: 7, 6: 8, 7: 8, 8: 9, 9: 9, 10: 10, 11: 10, 12: 10}


def check2_3():
    need(R_q(5) == Fraction(21, 20), "c2 R5")
    need(R_q(6) == Fraction(9, 4), "c2 R6")
    need(S(3, 5) == Fraction(20, 21), "c2 S3(5)")
    need(all(S(3, q) == 1 / R_q(q) for q in range(1, 30)), "c2 S3=1/R")
    got = {}
    for b in range(3, 13):
        top = 5 * clog2(b) + 5 + 60
        got[b] = q0_of(b, top)
    need(got == CLAIMED_Q0, f"c3 q0 table {got}")
    for b in range(4, 41):
        T = 5 * clog2(b) + 5
        need(all(S(b, q) < 1 for q in range(T, T + 80)), f"c3 universal b={b}")
        k = lambda q: b * q + b - 1
        # mu_t decreasing in t (support hierarchy) at the threshold
        need(all(mu(t, k(T)) > mu(t + 1, k(T)) for t in range(2, b - 1)), f"c3 mu chain b={b}")
    return got


# ---------- 4. psi automorphism and gap structure ----------
def T_set(i, b, q):
    k = b * q + b - 1
    return frozenset([(i) % k] + [(i + q + m * (q + 1)) % k for m in range(b - 1)])


def packings(b, q, forbidden):
    """all sets of q pairwise disjoint balanced boundary sets avoiding 'forbidden' edges"""
    k = b * q + b - 1
    cand = [i for i in range(k) if not (T_set(i, b, q) & forbidden)]
    out = []

    def rec(start, used, chosen):
        if len(chosen) == q:
            out.append(tuple(chosen))
            return
        for j in range(start, len(cand)):
            T = T_set(cand[j], b, q)
            if not (T & used):
                rec(j + 1, used | T, chosen + [cand[j]])
    rec(0, frozenset(), [])
    return out


def check4():
    n_pack = 0
    for b in range(3, 7):
        for q in range(1, 4):
            k = b * q + b - 1
            for i in range(k):
                img = sorted((b * e) % k for e in T_set(i, b, q))
                s = (b * (i + q)) % k
                need(sorted((s + j) % k for j in range(b)) == img, f"c4 arc b={b} q={q} i={i}")
            seen = {}
            for P in packings(b, q, frozenset()):
                used = frozenset().union(*[T_set(i, b, q) for i in P])
                G = sorted(set(range(k)) - used)
                need(len(G) == b - 1, "c4 gap size")
                d = [((G[(j + 1) % len(G)] - G[j]) % k) or k for j in range(len(G))]
                need(all(x >= q + 1 for x in d) and sum(x - q - 1 for x in d) == q, f"c4 gaps b={b} q={q}")
                need(tuple(G) not in seen, "c4 gap set determines packing")
                seen[tuple(G)] = P
                n_pack += 1
            # converse: every (b-1)-set with all gaps >= q+1 is realised
            for G in itertools.combinations(range(k), b - 1):
                d = [((G[(j + 1) % len(G)] - G[j]) % k) or k for j in range(len(G))]
                if all(x >= q + 1 for x in d):
                    need(G in seen, f"c4 converse b={b} q={q} G={G}")
    return n_pack


# ---------- 5. Theorem 2 conclusion by brute force ----------
def partition_of(order, i, b, q):
    """level-set partition (as ground elements) of the balanced word with index i on cyclic order"""
    k = len(order)
    blocks, pos = [], i + 1
    for ln in [q] + [q + 1] * (b - 1):
        blocks.append(frozenset(order[(pos + d) % k] for d in range(ln)))
        pos += ln
    return frozenset(blocks)


def forest(P, Q):
    P, Q = list(P), list(Q)
    parent = list(range(len(P) + len(Q)))

    def f(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, X in enumerate(P):
        for c, Y in enumerate(Q):
            if X & Y:
                ra, rc = f(a), f(len(P) + c)
                if ra == rc:
                    return False
                parent[ra] = rc
    return True


def conflict(P, Q):
    return P != Q and forest(P, Q)


def good_packings(order, blocks_pos, b, q):
    """blocks_pos: list of (start,len) of z's level sets on positions; returns list of packings as partitions"""
    k = len(order)
    dz = frozenset(((s + ln - 1) % k) for s, ln in blocks_pos)
    return [frozenset(partition_of(order, i, b, q) for i in P) for P in packings(b, q, dz)]


def compatible(*packs):
    words = set().union(*packs)
    return not any(conflict(x, y) for x, y in itertools.combinations(words, 2))


def compositions(b, q, t):
    """level-set sizes a_r = d_r(q+1)+c_r with d_r>=1, sum d = b-1, sum c = q, c_r <= q"""
    for d in itertools.product(range(1, b), repeat=t):
        if sum(d) != b - 1:
            continue
        for c in itertools.product(range(q + 1), repeat=t):
            if sum(c) == q:
                yield [d[r] * (q + 1) + c[r] for r in range(t)], list(c)


def layout(sizes):
    pos, out = 0, []
    for s in sizes:
        out.append((pos, s))
        pos += s
    return out


def rot01(order, lay):
    o = list(order)
    for (s, ln) in lay[:2]:
        seg = o[s:s + ln]
        o[s:s + ln] = seg[-1:] + seg[:-1]
    return o


def check5(cases, phiA=rot01):
    nA = nB = 0
    okA = okB = True
    for (b, q) in cases:
        k = b * q + b - 1
        for t in range(2, b):
            for sizes, c in compositions(b, q, t):
                # every cyclic arrangement of the t blocks (block 0 fixed first)
                for perm in itertools.permutations(range(1, t)):
                    ordr = [0] + list(perm)
                    sz = [sizes[r] for r in ordr]
                    cc = [c[r] for r in ordr]
                    lay = layout(sz)
                    base = list(range(k))
                    if sum(1 for x in cc if x >= 1) >= 2:
                        # Case A: rotate so that an adjacent pair with excess is first
                        for j in range(t):
                            if cc[j] >= 1 and cc[(j + 1) % t] >= 1 and (t > 2 or j == 0):
                                sz2 = sz[j:] + sz[:j]
                                lay2 = layout(sz2)
                                A = good_packings(base, lay2, b, q)
                                o2 = phiA(base, lay2)
                                B = good_packings(o2, lay2, b, q)
                                for P in A:
                                    for Q in B:
                                        if compatible(P, Q):
                                            okA = False
                                nA += 1
                    else:
                        # Case B: put the excess block last; sigma rotates it left, tau reverses the rest
                        j = cc.index(q)
                        sz2 = sz[j + 1:] + sz[:j + 1]
                        lay2 = layout(sz2)
                        s0, L = lay2[-1]
                        o0 = list(range(k))
                        o1 = o0[:s0] + o0[s0 + 1:] + [o0[s0]]
                        tau = lambda o: o[:s0][::-1] + o[s0:]
                        # tau reverses the complement, so the level-set lengths reverse as well
                        layr = layout(sz2[:-1][::-1] + [sz2[-1]])
                        packs = [good_packings(o0, lay2, b, q), good_packings(o1, lay2, b, q),
                                 good_packings(tau(o0), layr, b, q), good_packings(tau(o1), layr, b, q)]
                        for combo in itertools.product(*packs):
                            if compatible(*combo):
                                okB = False
                        nB += 1
    return okA, okB, nA, nB


def main():
    n1 = check1()
    print(f"CHECK 1 residue-ratio formula (PDF p.10): {n1} (b,q,r) cases", "PASS" if not FAILS else "FAIL")
    got = check2_3()
    print(f"CHECK 2 R5=21/20, R6=9/4, S3(5)=20/21 (PDF p.17); CHECK 3 q0 = {got}",
          "PASS" if not FAILS else "FAIL")
    npk = check4()
    print(f"CHECK 4 psi-arcs + gap rigidity: {npk} packings", "PASS" if not FAILS else "FAIL")
    cases = [(3, 1), (3, 2), (3, 3), (3, 4), (4, 1), (4, 2), (4, 3), (5, 1), (5, 2), (6, 1)]
    okA, okB, nA, nB = check5(cases)
    need(okA and okB, "c5 theorem 2")
    print(f"CHECK 5 Theorem 2 brute force on {cases}: caseA orders={nA} ok={okA}, caseB orders={nB} ok={okB}",
          "PASS" if not FAILS else "FAIL")

    # ---- mutations: each must FAIL ----
    m1_okA, _, _, _ = check5([(3, 2), (4, 2)], phiA=lambda o, lay: list(o))
    m1 = not m1_okA                       # identity map: Omega and Omega are both good -> must detect
    m2 = S(3, 4) >= 1                     # claiming q0(3)=4 must fail
    m3 = U_b(4, 4 * 3 + 2) != N_b(4, 4 * 3 + 2)  # claiming exactness at r=b-2 must fail
    m4 = q0_of(4, 80) != 6                # claiming q0(4)=6 with L_{4,t}=4 must fail
    print(f"MUTATIONS (True = mutation correctly rejected): M1 identity-pairing={m1} "
          f"M2 q0(3)=4={m2} M3 r=b-2 exact={m3} M4 q0(4)=6={m4}")
    need(m1 and m2 and m3 and m4, "mutations")
    if FAILS:
        print("FAILED:", FAILS[:10])
        return 1
    print("ALL INDEPENDENT CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

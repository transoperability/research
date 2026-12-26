# Independent checker: hypergraph extensions of node-stable projections and
# sorted-greedy Lipschitz extensions (arXiv:2611.33672v1, footnote 1, p. 2).
# Standard library only: math, fractions, itertools, sys.
# Exit code 0 iff every check passes.

import sys
import math
import itertools
from fractions import Fraction

FAILS = []


def check(name, cond):
    if not cond:
        FAILS.append(name)


# ---------------------------------------------------------------- helpers
class Lcg:
    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFF

    def nxt(self, m):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s % m


def sorted_greedy_count(edges, D):
    # Algorithm 3 with unit weights: scan edges in lexicographic order of sorted tuples,
    # keep an edge iff every endpoint has counter < D.
    order = sorted(tuple(sorted(e)) for e in edges)
    cnt = {}
    kept = 0
    for e in order:
        if all(cnt.get(v, 0) < D for v in e):
            for v in e:
                cnt[v] = cnt.get(v, 0) + 1
            kept += 1
    return kept


# ------------------------------------------------- A. hypertree T_{r,D,L}
def build_tree(r, D, L):
    # Labels: dummy leaves first (smallest), then root, then tree levels.
    # Sorted-tuple lexicographic order then puts all dummy edges first and
    # tree edges in level order, as the construction requires.
    n_level = [1] + [D * (r - 1) ** j for j in range(1, L + 2)]
    n_internal = sum(n_level[1:L + 1])
    n_dummy_leaves = n_internal * (D - 1) * (r - 1)
    lab = n_dummy_leaves
    levels = []
    for j in range(L + 2):
        levels.append(list(range(lab, lab + n_level[j])))
        lab += n_level[j]
    edges = []
    leaf = 0
    for j in range(1, L + 1):
        for u in levels[j]:
            for _ in range(D - 1):
                edges.append(tuple([u] + list(range(leaf, leaf + r - 1))))
                leaf += r - 1
    root = levels[0][0]
    for b in range(D):
        edges.append(tuple([root] + levels[1][b * (r - 1):(b + 1) * (r - 1)]))
    for j in range(1, L + 1):
        for i, u in enumerate(levels[j]):
            edges.append(tuple([u] + levels[j + 1][i * (r - 1):(i + 1) * (r - 1)]))
    return lab, root, edges, levels


def is_linear(edges):
    for a, b in itertools.combinations(edges, 2):
        if len(set(a) & set(b)) >= 2:
            return False
    return True


def section_a():
    rows = 0
    for r in (2, 3, 4, 5):
        for D in (1, 2, 3):
            for L in range(1, 6):
                n, root, edges, levels = build_tree(r, D, L)
                if len(edges) > 4000:
                    continue
                e_minus = [e for e in edges if root not in e]
                delta = sorted_greedy_count(edges, D) - sorted_greedy_count(e_minus, D)
                num = D * (1 + (-1) ** L * (r - 1) ** (L + 1))
                check("A_formula r%d D%d L%d" % (r, D, L), r * delta == num)
                check("A_linear r%d D%d L%d" % (r, D, L), is_linear(edges))
                check("A_maxdeg r%d D%d L%d" % (r, D, L),
                      max(sum(1 for e in edges if v in e) for v in range(n)) <= D + 1 or r == 2)
                if r == 2:
                    check("A_graph_lipschitz D%d L%d" % (D, L), abs(delta) <= D)
                elif L >= 2:
                    check("A_violation r%d D%d L%d" % (r, D, L), abs(delta) > D)
                if r == 3 and D == 1:
                    check("A_n r3 D1 L%d" % L, n == 2 ** (L + 2) - 1)
                rows += 1
                print("A r=%d D=%d L=%d n=%d delta=%d" % (r, D, L, n, delta))
    # graphs: random small graphs keep |delta| <= D (Day-Li-Lyu); hypergraphs do not
    g = Lcg(7)
    worst2 = 0
    for trial in range(400):
        n = 7
        D = 1 + g.nxt(2)
        es = [p for p in itertools.combinations(range(n), 2) if g.nxt(3) == 0]
        v = g.nxt(n)
        d = sorted_greedy_count(es, D) - sorted_greedy_count([e for e in es if v not in e], D)
        worst2 = max(worst2, abs(d) - D)
    check("A_random_graphs_lipschitz", worst2 <= 0)
    print("A rows=%d random_graph_worst_excess=%d" % (rows, worst2))


# ------------------------------------- B. Theorem 1 coupling + factor r
def real_run(n, edges, tau, rmax):
    # Algorithm 1 main loop (all subsets of size 2..rmax in lexicographic order) with
    # deterministic per-vertex flag cutoffs tau(u) in [D, D_hat] (good-event abstraction).
    eset = set(tuple(sorted(e)) for e in edges)
    c = [0] * n
    kept = []
    for k in range(2, rmax + 1):
        for s in itertools.combinations(range(n), k):
            if s in eset and all(c[u] < tau[u] for u in s):
                kept.append(s)
                for u in s:
                    c[u] += 1
    return kept


def adversary_run(n, edges_full, vstar, tau, rmax, b):
    # Concurrent-composition adversary of Claim 3.8, lifted to hyperedges: identical pairs on
    # subsets avoiding v*, the pair (0,1) to every u in s minus v* when s is an edge of H' and
    # all flags (including the simulated t(v*)) are down. Returns the induced output on V minus v*
    # and the number of differing pairs per mechanism.
    eset = set(tuple(sorted(e)) for e in edges_full)
    c = [0] * n
    cstar = 0
    kept = []
    differing = [0] * n
    for k in range(2, rmax + 1):
        for s in itertools.combinations(range(n), k):
            if vstar not in s:
                if s in eset and all(c[u] < tau[u] for u in s):
                    kept.append(s)
                    for u in s:
                        c[u] += 1
            else:
                others = [u for u in s if u != vstar]
                if s in eset and cstar < tau[vstar] and all(c[u] < tau[u] for u in others):
                    cstar += 1
                    for u in others:
                        differing[u] += 1
                        c[u] += b
    return kept, differing


def random_linear(n, r, m, g):
    es = []
    tries = 0
    while len(es) < m and tries < 4000:
        tries += 1
        k = 2 + g.nxt(r - 1)
        e = tuple(sorted(set(g.nxt(n) for _ in range(k))))
        if len(e) < 2 or e in es:
            continue
        if all(len(set(e) & set(f)) <= 1 for f in es):
            es.append(e)
    return es


def max_bounded(edges, D):
    best = 0
    m = len(edges)
    for mask in range(1 << m):
        cnt = {}
        ok = True
        size = 0
        for i in range(m):
            if mask >> i & 1:
                size += 1
                for v in edges[i]:
                    cnt[v] = cnt.get(v, 0) + 1
                    if cnt[v] > D:
                        ok = False
        if ok and size > best:
            best = size
    return best


def section_b():
    g = Lcg(2026)
    runs = 0
    for trial in range(150):
        r = 3 + g.nxt(2)
        n = 8 + g.nxt(3)
        D = 1 + g.nxt(2)
        D_hat = D + 1 + g.nxt(3)
        es = random_linear(n, r, 6 + g.nxt(8), g)
        vstar = 0
        tau = [D + g.nxt(D_hat - D + 1) for _ in range(n)]
        h_only = [e for e in es if vstar not in e]
        out0, diff0 = adversary_run(n, es, vstar, tau, r, 0)
        out1, diff1 = adversary_run(n, es, vstar, tau, r, 1)
        real0 = real_run(n, h_only, tau, r)
        real1 = [e for e in real_run(n, es, tau, r) if vstar not in e]
        check("B_branch0_is_H %d" % trial, out0 == real0)
        check("B_branch1_is_Hprime %d" % trial, out1 == real1)
        for diff in (diff0, diff1):
            check("B_one_diff_per_mech %d" % trial, max(diff) <= 1)
            check("B_sparsity %d" % trial, sum(diff) <= (r - 1) * D_hat)
        acc_star = sum(1 for e in real_run(n, es, tau, r) if vstar in e)
        check("B_cap %d" % trial, acc_star <= D_hat)
        kept_full = real_run(n, es, tau, r)
        check("B_omitted_has_saturated %d" % trial, all(
            any(sum(1 for f in kept_full if u in f) >= D for u in e)
            for e in es if tuple(sorted(e)) not in kept_full))
        if len(es) <= 14:
            check("B_factor_r %d" % trial, max_bounded(es, D) <= r * len(kept_full))
        runs += 1
    # linearity is needed: a pair {v*, u} in two accepted hyperedges sends two differing pairs to u
    es = [(0, 1, 2), (0, 1, 3)]
    _, diff = adversary_run(4, es, 0, [3, 3, 3, 3], 3, 1)
    check("B_nonlinear_needs_two", diff[1] == 2)
    print("B random linear runs=%d nonlinear_diff_at_u=%d" % (runs, diff[1]))


# ------------------------------------------ C. Theorem 2 sunflower bound
def sunflower(r, D, c, K):
    lab = K + 1
    edges = []
    for _ in range(D - c):
        edges.append(tuple([0] + list(range(lab, lab + r - 1))))
        lab += r - 1
    for i in range(1, K + 1):
        for _ in range(c):
            edges.append(tuple([0, i] + list(range(lab, lab + r - 2))))
            lab += r - 2
    return lab, edges


def section_c():
    for (r, D, c, K) in [(3, 2, 1, 5), (3, 4, 2, 5), (3, 5, 5, 6), (4, 6, 3, 5), (5, 3, 3, 7), (3, 7, 4, 9)]:
        n, edges = sunflower(r, D, c, K)
        codeg = 0
        for u, v in itertools.combinations(range(n), 2):
            codeg = max(codeg, sum(1 for e in edges if u in e and v in e))
        check("C_codeg %d%d%d%d" % (r, D, c, K), codeg == c)
        for i in range(1, K + 1):
            sub = [e for e in edges if not any(1 <= x <= K and x != i for x in e)]
            deg = max(sum(1 for e in sub if v in e) for v in range(n))
            check("C_single_petal_bounded %d" % i, deg == D)
        for D_hat in range(D + 1, D + 3 * c + 2):
            # largest number M of petals whose c edges all survive together with the background
            M = max([m for m in range(K + 1) if (D - c) + m * c <= D_hat])
            check("C_counting", M * c <= D_hat - D + c)
    # parameter chain with exact rationals: eps = 1/q, delta = eps/4
    for q in range(8, 401):
        eps = Fraction(1, q)
        K = q // 2 + 1
        t = K - 1
        x = t * eps
        check("C_x_half q%d" % q, x <= Fraction(1, 2))
        exp_up = 1 / (1 - x)  # e^x <= 1/(1-x) for 0 <= x < 1
        check("C_exp_le_2 q%d" % q, exp_up <= 2)
        delta_term = sum((1 / (1 - j * eps)) for j in range(t)) * (eps / 4)
        check("C_delta_term q%d" % q, delta_term <= Fraction(1, 4) + Fraction(1, 10 ** 9) and t * 2 * (eps / 4) <= Fraction(1, 4))
        for c in (1, 2, 7):
            # smallest integer slack S with 1 <= 2*(S+c)/(c*K) + 1/4
            S = 0
            while not (1 <= Fraction(2 * (S + c), c * K) + Fraction(1, 4)):
                S += 1
            check("C_slack q%d c%d" % (q, c), 8 * S >= (3 * K - 8) * c)
            check("C_c_over_16eps q%d c%d" % (q, c), Fraction(S) > c / (16 * eps))
    print("C sunflower and parameter chain checked for q=8..400")


# --------------------------------------------- D. LP certificate (sanity)
def section_d():
    for r in (3, 4):
        for D in (1, 2):
            for L in (1, 2, 3, 4):
                n, root, edges, levels = build_tree(r, D, L)
                if len(edges) > 1500:
                    continue
                lvl_of = {}
                for j, vs in enumerate(levels):
                    for v in vs:
                        lvl_of[v] = j
                ydual = set(v for v in lvl_of if 1 <= lvl_of[v] <= L and (L - lvl_of[v]) % 2 == 0)
                for drop_root in (False, True):
                    es = [e for e in edges if not (drop_root and root in e)]
                    w = []
                    z = []
                    for e in es:
                        tree = all(v in lvl_of for v in e)
                        if not tree:
                            w.append(1)
                            z.append(0 if e[0] in ydual else 1)
                        else:
                            pl = lvl_of[e[0]]
                            w.append(1 if (L - pl) % 2 == 0 else 0)
                            z.append(1 if (pl == 0 and L % 2 == 0) else 0)
                    deg = {}
                    for e, we in zip(es, w):
                        for v in e:
                            deg[v] = deg.get(v, 0) + we
                    check("D_primal", all(dv <= D for dv in deg.values()))
                    check("D_dual", all(sum(1 for v in e if v in ydual) + ze >= 1 for e, ze in zip(es, z)))
                    p = sum(w)
                    d = D * len(ydual) + sum(z)
                    check("D_gap0 r%d D%d L%d" % (r, D, L), p == d)
                    if drop_root:
                        p0 = p
                    else:
                        p1 = p
                check("D_diff r%d D%d L%d" % (r, D, L), p1 - p0 == (D if L % 2 == 0 else 0))
                print("D r=%d D=%d L=%d LP(H')=%d LP(H)=%d" % (r, D, L, p1, p0))


def main():
    section_a()
    section_b()
    section_c()
    section_d()
    if FAILS:
        print("FAIL %d: %s" % (len(FAILS), ", ".join(FAILS[:10])))
        sys.exit(1)
    print("ALL CHECKS PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()

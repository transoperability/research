"""Independent exact checker for the finite steps of a note on distributed
estimation of set-disjointness (Gopalan-Meka-Raghavendra-Singhal-Wigderson,
arXiv:2511.21015v2, Section 1.4) combined with the gap-majority lemma of
Sawettamalya-Yu (arXiv:2607.07396v1, Theorem 1.3 and Theorem 6.2).

What this file checks (all exact, integers and fractions only):
  C1  tag embedding <u(i), v(j)> = Ham(i, j) and DISJ_2b(u(i), v(j)) = [i = j]
  C2  diagonal collapse E_{p,q}[DISJ_n] = (1/t^2) sum_i DISJ_m(x_i, y_i),
      exhaustive for t in {2, 3}, m = 2, and the +-1 rewriting
  C3  gap margin with eps <= 1/(250 t^{3/2}) and gap 0.01 sqrt(t), and the
      choice t = floor((250 eps)^{-2/3})
  C4  median amplification: 5-run median three times, and a 47-run median
  C5  discrepancy of DISJ_n: n monochromatic rectangles cover DISJ = 0;
      the case split max(|2p-1|, (1-p)/n) >= 1/(2n+1);
      exact minimum for n = 1 (1/3) and n = 2 (2/9, primal + dual certificate),
      so the bound 1/(2n+1) is not the true minimum at n = 2
  C6  SINK o XOR: at most one sink, sink indicator = sum of m equality tests,
      identity submatrix of size 2^{m-1}, exact rank via Walsh transform
  C7  error allocation eps_i ~ a_i^{2/5} attains S^{5/3}/eps^{2/3}, two-term
      Hoelder inequality on a grid
What it does NOT check: any communication lower bound. The lower bound
itself rests on the cited gap-majority lemma and is not machine-checked.

Usage: python3 -I -B check_independent_distributed_estimation.py [--mutate K]
Exit code 0 iff every check passes.  K in 1..5 injects one fault (expect 1).
"""

import sys
from fractions import Fraction
from itertools import product

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3", "4", "5"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stderr.write("usage: check_independent_distributed_estimation.py [--mutate {1,2,3,4,5}]\n")
    sys.exit(2)

RESULTS = []


def report(name, ok, info):
    RESULTS.append(ok)
    sys.stdout.write(("PASS " if ok else "FAIL ") + name + " | " + info + "\n")


# ---------------------------------------------------------------- C1
def tag_pair(i, b):
    u = []
    v = []
    for r in range(b):
        bit = (i >> r) & 1
        u.extend([bit, 1 - bit])
        if MUT == 1:
            v_bits = [bit, 1 - bit]
        else:
            v_bits = [1 - bit, bit]
        v.append(v_bits)
    return u, [x for pair in v for x in pair]


def dot(a, c):
    return sum(x * y for x, y in zip(a, c))


def check_tags():
    ok = True
    pairs = 0
    for b in range(1, 7):
        for i in range(2 ** b):
            ui, _ = tag_pair(i, b)
            for j in range(2 ** b):
                _, vj = tag_pair(j, b)
                ham = bin(i ^ j).count("1")
                d = dot(ui, vj)
                if d != ham or ((d == 0) != (i == j)):
                    ok = False
                pairs += 1
    report("C1_tag_dot_equals_hamming", ok, "b=1..6, pairs=" + str(pairs))


# ---------------------------------------------------------------- C2
def disj(a, c):
    return 1 if dot(a, c) == 0 else 0


def check_collapse():
    ok = True
    cases = 0
    m = 2
    blocks = list(product([0, 1], repeat=m))
    for t in (2, 3):
        b = max(1, (t - 1).bit_length())
        tags = [tag_pair(i, b) for i in range(t)]
        for xs in product(blocks, repeat=t):
            for ys in product(blocks, repeat=t):
                big_x = [list(tags[i][0]) + list(xs[i]) for i in range(t)]
                big_y = [list(tags[j][1]) + list(ys[j]) for j in range(t)]
                total = Fraction(0)
                for i in range(t):
                    for j in range(t):
                        total += Fraction(disj(big_x[i], big_y[j]), t * t)
                diag = Fraction(sum(disj(xs[i], ys[i]) for i in range(t)), t * t)
                pm = sum(1 - 2 * disj(xs[i], ys[i]) for i in range(t))
                pm_form = Fraction(1, 2 * t) - Fraction(pm, 2 * t * t)
                if total != diag or total != pm_form:
                    ok = False
                cases += 1
    report("C2_diagonal_collapse_exhaustive", ok, "t=2,3 m=2 cases=" + str(cases))


# ---------------------------------------------------------------- C3
def icbrt_floor(x):
    lo, hi = 0, 1
    while hi ** 3 <= x:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** 3 <= x:
            lo = mid
        else:
            hi = mid
    return lo


def check_gap():
    ok = True
    const = 200 if MUT == 2 else 250
    for s in (10, 20, 40, 100, 200, 1000):
        t = s * s
        eps = Fraction(1, const * t * s)
        gap = Fraction(s, 100)                 # 0.01 sqrt(t)
        e_yes_max = Fraction(1, 2 * t) - gap / (2 * t * t)
        e_no_min = Fraction(1, 2 * t) + gap / (2 * t * t)
        if not (e_yes_max + eps < Fraction(1, 2 * t)):
            ok = False
        if not (e_no_min - eps > Fraction(1, 2 * t)):
            ok = False
    sel_ok = True
    for k in (250, 1000, 4096, 10 ** 5, 3 * 10 ** 6, 10 ** 9):
        eps = Fraction(1, k)
        inv = 1 / (250 * eps)                  # = k/250
        # t = floor(inv^{2/3}) = largest t with t^3 <= inv^2
        t = icbrt_floor(inv.numerator ** 2 // inv.denominator ** 2)
        while (t + 1) ** 3 * inv.denominator ** 2 <= inv.numerator ** 2:
            t += 1
        while t ** 3 * inv.denominator ** 2 > inv.numerator ** 2:
            t -= 1
        t = max(t, 1)
        if not ((250 * eps) ** 2 * t ** 3 <= 1):
            sel_ok = False
    report("C3_gap_margin_strict", ok, "t=s^2, s in {10..1000}, const=" + str(const))
    report("C3_t_selection_eps_le_0004_t^-1.5", sel_ok, "6 eps values")


# ---------------------------------------------------------------- C4
def binom_tail(runs, p):
    need = runs // 2 + 1
    tot = Fraction(0)
    for k in range(need, runs + 1):
        c = 1
        for a in range(k):
            c = c * (runs - a) // (a + 1)
        tot += c * p ** k * (1 - p) ** (runs - k)
    return tot


def check_amp():
    runs = 3 if MUT == 5 else 5
    p0 = Fraction(1, 3)
    g1 = binom_tail(runs, p0)
    g2 = binom_tail(runs, g1)
    g3 = binom_tail(runs, g2)
    poly_ok = binom_tail(5, p0) == 10 * p0 ** 3 - 15 * p0 ** 4 + 6 * p0 ** 5
    report("C4_median5_polynomial", poly_ok and binom_tail(5, p0) == Fraction(17, 81),
           "g(1/3)=" + str(binom_tail(5, p0)))
    report("C4_three_stage_below_1pct", g3 < Fraction(1, 100),
           "runs=" + str(runs) + " g3~" + str(g3.numerator * 10 ** 7 // g3.denominator) + "e-7")
    b47 = binom_tail(47, p0)
    report("C4_47_run_median_below_1pct", b47 < Fraction(1, 100),
           "tail*10^6~" + str(b47.numerator * 10 ** 6 // b47.denominator))


# ---------------------------------------------------------------- C5
def sign_disj(n):
    size = 2 ** n
    return [[1 if (x & y) == 0 else -1 for y in range(size)] for x in range(size)]


def max_rect(mu, f, size):
    best = Fraction(0)
    for amask in range(1, 2 ** size):
        rows = [x for x in range(size) if (amask >> x) & 1]
        col = [sum(mu[x][y] * f[x][y] for x in rows) for y in range(size)]
        pos = sum(c for c in col if c > 0)
        neg = -sum(c for c in col if c < 0)
        best = max(best, pos, neg)
    return best


def check_disc():
    cover_ok = True
    for n in (1, 2, 3):
        size = 2 ** n
        f = sign_disj(n)
        for x in range(size):
            for y in range(size):
                inside = any(((x >> r) & 1) and ((y >> r) & 1) for r in range(n))
                if inside != (f[x][y] == -1):
                    cover_ok = False
    report("C5_cover_by_n_monochromatic_rectangles", cover_ok, "n=1,2,3")

    split_ok = True
    for n in range(1, 31):
        for den in (2 * n + 1, 97, 360):
            for a in range(den + 1):
                p = Fraction(a, den)
                if max(abs(2 * p - 1), (1 - p) / n) < Fraction(1, 2 * n + 1):
                    split_ok = False
    report("C5_case_split_bound", split_ok, "n=1..30")

    # n = 1: witness mu = (0, 1/3, 1/3, 1/3) gives exactly 1/3 = 1/(2n+1)
    f1 = sign_disj(1)
    th = Fraction(1, 3)
    mu1 = [[Fraction(0), th], [th, th]]
    report("C5_n1_minimum_is_1/3", max_rect(mu1, f1, 2) == Fraction(1, 3),
           "max=" + str(max_rect(mu1, f1, 2)))

    # n = 2: primal witness with discrepancy 2/9 and a dual certificate >= 2/9
    f2 = sign_disj(2)
    ni = Fraction(1, 9)
    cells = {(0, 3): ni, (1, 2): 2 * ni, (1, 3): ni, (2, 1): ni, (2, 2): ni,
             (3, 0): ni, (3, 1): ni, (3, 2): ni}
    mu2 = [[cells.get((x, y), Fraction(0)) for y in range(4)] for x in range(4)]
    primal = max_rect(mu2, f2, 4)
    target = Fraction(1, 5) if MUT == 3 else Fraction(2, 9)
    report("C5_n2_primal_witness", sum(sum(r) for r in mu2) == 1 and primal == target,
           "max=" + str(primal))
    dual = {(7, 7): ni, (10, 10): -3 * ni, (11, 13): ni, (12, 12): -3 * ni, (13, 11): ni}
    dual_ok = sum(abs(w) for w in dual.values()) == 1
    worst = None
    for x in range(4):
        for y in range(4):
            val = Fraction(0)
            for (am, bm), w in dual.items():
                if (am >> x) & 1 and (bm >> y) & 1:
                    val += w * f2[x][y]
            worst = val if worst is None else min(worst, val)
    dual_ok = dual_ok and worst == Fraction(2, 9)
    report("C5_n2_dual_certificate", dual_ok, "min cell value=" + str(worst))
    report("C5_n2_bound_1/5_not_tight", Fraction(2, 9) > Fraction(1, 5) and dual_ok,
           "min_mu Disc(DISJ_2)=2/9 > 1/5")


# ---------------------------------------------------------------- C6
def edges(m):
    return [(u, v) for u in range(m) for v in range(u + 1, m)]


def sink_count_and_eqsum(m, z, es):
    # bit k of z = 1 means edge es[k]=(u,v), u<v, points u -> v
    out = [0] * m
    for k, (u, v) in enumerate(es):
        if (z >> k) & 1:
            out[u] += 1
        else:
            out[v] += 1
    sinks = sum(1 for w in range(m) if out[w] == 0)
    eqsum = 0
    for w in range(m):
        match = True
        for k, (u, v) in enumerate(es):
            if w in (u, v):
                want = 1 if v == w else 0          # into w
                if MUT == 4 and w == 0:
                    want = 1 - want
                if ((z >> k) & 1) != want:
                    match = False
        eqsum += 1 if match else 0
    return sinks, eqsum


def walsh_rank(m):
    es = edges(m)
    nb = len(es)
    vals = []
    for z in range(2 ** nb):
        s, _ = sink_count_and_eqsum(m, z, es)
        vals.append(s)
    h = 1
    a = list(vals)
    while h < len(a):
        for i in range(0, len(a), 2 * h):
            for j in range(i, i + h):
                x, y = a[j], a[j + h]
                a[j], a[j + h] = x + y, x - y
        h *= 2
    return sum(1 for c in a if c != 0)


def check_sink():
    ok = True
    for m in range(3, 7):
        es = edges(m)
        for z in range(2 ** len(es)):
            s, e = sink_count_and_eqsum(m, z, es)
            if s > 1 or s != e:
                ok = False
    report("C6_sink_unique_and_eq_sum", ok, "m=3..6 all tournaments")

    sub_ok = True
    for m in range(4, 7):
        es = edges(m)
        base = 0
        for k, (u, v) in enumerate(es):
            if u >= 1:
                nxt_u = u + 1 if u + 1 < m else 1
                nxt_v = v + 1 if v + 1 < m else 1
                if v == nxt_u:
                    base |= 1 << k                 # u -> v
                elif u == nxt_v:
                    pass                           # v -> u
        e0 = [k for k, (u, v) in enumerate(es) if u == 0]
        ones = 0
        for xa in range(2 ** (m - 1)):
            row_hits = 0
            for yb in range(2 ** (m - 1)):
                zz = base
                diff = xa ^ yb
                for idx, k in enumerate(e0):
                    if (diff >> idx) & 1:
                        zz |= 1 << k
                s, _ = sink_count_and_eqsum(m, zz, es)
                row_hits += s
            if row_hits != 1:
                sub_ok = False
            ones += row_hits
        if ones != 2 ** (m - 1):
            sub_ok = False
    report("C6_permutation_submatrix_2^(m-1)", sub_ok, "m=4,5,6")
    r4 = walsh_rank(4)
    r5 = walsh_rank(5)
    report("C6_rank_lower_bound", r4 >= 8 and r5 >= 16,
           "rank(m=4)=" + str(r4) + " rank(m=5)=" + str(r5))


# ---------------------------------------------------------------- C7
def check_allocation():
    ok = True
    for ks in ((1, 1), (1, 2, 3), (2, 2, 5, 1), (1, 1, 1, 1, 1, 1)):
        big_s = sum(k * k for k in ks)                 # sum a_i^{2/5}, a_i = k_i^5
        for j in (1, 2, 5):
            eps = Fraction(big_s, j ** 3)
            cost = Fraction(0)
            for k in ks:
                eps_i = eps * k * k / big_s
                ratio = Fraction(k ** 5) / eps_i       # = (k j)^3
                root = k * j
                if ratio != root ** 3:
                    ok = False
                cost += root * root                    # ratio^{2/3}
            if cost != big_s * j * j:                  # S^{5/3} / eps^{2/3}
                ok = False
            if sum(eps * k * k / big_s for k in ks) != eps:
                ok = False
    report("C7_allocation_attains_S^(5/3)/eps^(2/3)", ok, "4 weight vectors x 3 eps")
    hold = True
    for x1, x2, y1, y2 in product(range(0, 6), repeat=4):
        if (x1 ** 3 * y1 ** 2 + x2 ** 3 * y2 ** 2) ** 5 > (x1 ** 5 + x2 ** 5) ** 3 * (y1 ** 5 + y2 ** 5) ** 2:
            hold = False
    report("C7_two_term_hoelder_grid", hold, "0..5^4")


def main():
    check_tags()
    check_collapse()
    check_gap()
    check_amp()
    check_disc()
    check_sink()
    check_allocation()
    n_pass = sum(1 for r in RESULTS if r)
    sys.stdout.write("SUMMARY passed=" + str(n_pass) + " total=" + str(len(RESULTS))
                     + " mutate=" + str(MUT) + "\n")
    sys.exit(0 if n_pass == len(RESULTS) else 1)


if __name__ == "__main__":
    main()

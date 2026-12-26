#!/usr/bin/env python3
"""
Pure-stdlib exact rational + outward-rounded Fraction interval verifier for:
  overhang-exact-certificates (arXiv:2611.37113v1 Open Problem 3 & Appendix C extension)
Zero assertions, zero external dependencies, zero float pass/fail comparisons.
"""
import json
import os
import sys
import time
from fractions import Fraction

SHIFT = 100
SCALE = 1 << SHIFT
ZERO = Fraction(0)
HALF = Fraction(1, 2)
ONE = Fraction(1)
TOL_WIDTH = Fraction(1, 10**15)


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    raise SystemExit(1)


def iv_round(iv):
    lo, hi = iv
    lo_n = (lo.numerator * SCALE) // lo.denominator
    hi_n = -((-hi.numerator * SCALE) // hi.denominator)
    return (Fraction(lo_n, SCALE), Fraction(hi_n, SCALE))


def iv_add(a, b):
    return iv_round((a[0] + b[0], a[1] + b[1]))


def iv_sub(a, b):
    return iv_round((a[0] - b[1], a[1] - b[0]))


def iv_mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return iv_round((min(p), max(p)))


def iv_div(a, b):
    if b[0] <= ZERO:
        fail("Division by interval spanning <= 0: %s" % (b,))
    return iv_mul(a, (ONE / b[1], ONE / b[0]))


def iv_c(q):
    return (q, q)


def eval_spine_iv(x_iv, k):
    t = [iv_c(ZERO), x_iv]
    half_iv = iv_c(HALF)
    for s in range(1, k):
        t.append(iv_div(iv_mul(t[s], t[s]), iv_add(t[s - 1], half_iv)))
    return t


def eval_S_hat_iv(x_iv, k):
    t = eval_spine_iv(x_iv, k)
    one_iv = iv_c(ONE)
    half_iv = iv_c(HALF)
    S = iv_c(ZERO)
    for r in range(1, k + 1):
        S = iv_add(S, iv_sub(one_iv, iv_div(iv_add(t[r - 1], half_iv), t[r])))
    return S, t


def verify_pillar1_case(N_key, rec):
    N = int(N_key)
    if rec.get("N") != N:
        fail("Mismatched N in record %s" % N_key)
    opt_k = int(rec["opt_k"])
    v_vec = [int(v) for v in rec["v_vec"]]
    roots = rec["roots"]

    if len(v_vec) != opt_k - 1 or any(v < 0 for v in v_vec) or sum(v_vec) != N - 2 * opt_k:
        fail("N=%d invalid v_vec=%s for k=%d" % (N, v_vec, opt_k))

    if set(roots) != {str(K) for K in range(2, N + 1)}:
        fail("N=%d unexpected set of spine heights" % N)

    S_map = {}
    t_opt_iv = None
    N_frac = Fraction(N)
    for K in range(2, N + 1):
        pair = roots.get(str(K))
        if not pair or len(pair) != 2:
            fail("N=%d missing root bracket for K=%d" % (N, K))
        lo = Fraction(pair[0])
        hi = Fraction(pair[1])
        if not (HALF <= lo < hi <= N_frac):
            fail("N=%d K=%d root bracket out of domain" % (N, K))
        t_lo = eval_spine_iv(iv_c(lo), K)[K]
        t_hi = eval_spine_iv(iv_c(hi), K)[K]
        if not (t_lo[1] < N_frac < t_hi[0]):
            fail("N=%d K=%d root not strictly bracketed" % (N, K))
        S_K, t_K = eval_S_hat_iv((lo, hi), K)
        S_map[K] = S_K
        if K == opt_k:
            t_opt_iv = t_K

    best_S = S_map[opt_k]
    if not (best_S[0] > ONE):
        fail("N=%d S_best <= 1" % N)
    min_sep = None
    for K in range(2, N + 1):
        if K == opt_k:
            continue
        sep = best_S[0] - S_map[K][1]
        if sep <= ZERO:
            fail("N=%d K=%d interval overlaps opt_k=%d (sep=%s)" % (N, K, opt_k, sep))
        if min_sep is None or sep < min_sep:
            min_sep = sep

    # Construction verification
    k = opt_k
    one_iv = iv_c(ONE)
    half_iv = iv_c(HALF)
    om_iv = [None] + [iv_sub(iv_sub(t_opt_iv[r], t_opt_iv[r - 1]), one_iv) for r in range(1, k + 1)]
    for r in range(1, k + 1):
        if om_iv[r][0] <= ZERO:
            fail("N=%d om[%d] <= 0" % (N, r))

    d_iv = [None] + [iv_div(iv_add(om_iv[r], half_iv), t_opt_iv[r]) for r in range(1, k + 1)]
    for r in range(1, k + 1):
        if d_iv[r][0] <= ZERO or d_iv[r][1] >= ONE:
            fail("N=%d d[%d] outside (0,1): %s" % (N, r, d_iv[r]))

    x_pos = [None] * (k + 1)
    x_pos[k] = iv_sub(d_iv[k], one_iv)
    for r in range(k - 1, 0, -1):
        x_pos[r] = iv_add(x_pos[r + 1], d_iv[r])

    oh_iv = iv_add(x_pos[1], one_iv)
    if max(oh_iv[0], best_S[0]) > min(oh_iv[1], best_S[1]) or (oh_iv[1] - oh_iv[0]) >= TOL_WIDTH:
        fail("N=%d overhang interval inconsistent with S*(N)" % N)

    u_iv = [None] * (k + 1)
    u_iv[k] = iv_c(ZERO)
    for r in range(k - 1, 1, -1):
        u_iv[r] = iv_sub(iv_sub(iv_add(u_iv[r + 1], om_iv[r + 1]), one_iv), iv_c(Fraction(v_vec[r - 1])))
    u_iv[1] = iv_sub(one_iv, om_iv[1])
    for r in range(1, k):
        if u_iv[r][0] <= ZERO:
            fail("N=%d u[%d] <= 0" % (N, r))

    y_seeds = [Fraction(s) for s in rec["y_seeds"]]
    if len(y_seeds) != k - 1:
        fail("N=%d len(y_seeds) mismatch" % N)
    p_seeds = {int(rk): Fraction(rv) for rk, rv in rec["p_seeds"].items()}
    active = [r for r in range(1, k) if v_vec[r - 1] > 0]

    tau_iv = [None] * (k + 1)
    tau_iv[k] = iv_c(ZERO)
    for r in range(k - 1, 1, -1):
        rhs = iv_sub(iv_add(tau_iv[r + 1], iv_mul(om_iv[r + 1], x_pos[r + 1])), iv_c(y_seeds[r - 1] + HALF))
        if v_vec[r - 1] > 0:
            if r not in p_seeds:
                fail("N=%d missing p_seed for r=%d" % (N, r))
            rhs = iv_sub(rhs, iv_c(Fraction(v_vec[r - 1]) * p_seeds[r]))
        tau_iv[r] = rhs

    M1_iv = iv_sub(iv_add(tau_iv[2], iv_mul(om_iv[2], x_pos[2])), iv_c(y_seeds[0] + HALF))
    p_all = {}
    if v_vec[0] > 0:
        if rec["z1_seed"] is None:
            fail("N=%d z1_seed missing for v1>0" % N)
        z1_iv = iv_c(Fraction(rec["z1_seed"]))
        p1_iv = iv_div(iv_sub(M1_iv, iv_mul(u_iv[1], z1_iv)), iv_c(Fraction(v_vec[0])))
        p_all[1] = p1_iv
        for r, q in p_seeds.items():
            p_all[r] = iv_c(q)
    else:
        z1_iv = iv_div(M1_iv, u_iv[1])
        for r, q in p_seeds.items():
            p_all[r] = iv_c(q)

    XB0p_iv = iv_add(iv_mul(u_iv[1], z1_iv), iv_mul(om_iv[1], x_pos[1]))

    # Verify exact contact interval inclusions (strict interior with margin > 0)
    def must_inside(pt_iv, c_iv, desc):
        gap_l = pt_iv[0] - (c_iv[1] - HALF)
        gap_r = (c_iv[0] + HALF) - pt_iv[1]
        if gap_l <= ZERO or gap_r <= ZERO:
            fail("N=%d contact outside support %s: gap_l=%s gap_r=%s" % (N, desc, gap_l, gap_r))

    for r in range(1, k):
        # B'_r rests on B_{r+1} at left edge x_{r+1}, must be inside B'_r = [y_{r-1}, y_{r-1}+1]
        must_inside(x_pos[r + 1], iv_c(y_seeds[r - 1] + HALF), "Bp%d->B%d" % (r, r + 1))
    for r in range(2, k):
        P_r = iv_div(tau_iv[r], u_iv[r])
        must_inside(P_r, iv_c(y_seeds[r - 2] + HALF), "Bp%d->Bp%d (top)" % (r - 1, r))
        must_inside(P_r, iv_c(y_seeds[r - 1] + HALF), "Bp%d->Bp%d (bot)" % (r - 1, r))
    must_inside(z1_iv, XB0p_iv, "B0p->Bp1 (top)")
    must_inside(z1_iv, iv_c(y_seeds[0] + HALF), "B0p->Bp1 (bot)")
    must_inside(x_pos[1], XB0p_iv, "B0p->B1 (top)")
    for r in active:
        must_inside(p_all[r], iv_c(y_seeds[r - 1] + HALF), "T%d->Bp%d" % (r, r))

    # Build all N blocks and verify zero overlaps + same-layer and non-supporting adjacent-layer clearances
    blocks = {}
    for r in range(1, k + 1):
        blocks["B%d" % r] = (k - r + 1, iv_add(x_pos[r], half_iv), set() if r == k else {"B%d" % (r + 1)})
    for r in range(1, k):
        supp = {"B%d" % (r + 1)} if r == k - 1 else {"B%d" % (r + 1), "Bp%d" % (r + 1)}
        blocks["Bp%d" % r] = (k - r + 1, iv_c(y_seeds[r - 1] + HALF), supp)
    blocks["B0p"] = (k + 1, XB0p_iv, {"B1", "Bp1"})
    for r in active:
        for s in range(1, v_vec[r - 1] + 1):
            sup = {"Bp%d" % r} if s == 1 else {"T%d_%d" % (r, s - 1)}
            blocks["T%d_%d" % (r, s)] = (k - r + 1 + s, p_all[r], sup)

    if len(blocks) != N:
        fail("N=%d block count mismatch: %d" % (N, len(blocks)))

    root_name = "B%d" % k
    if {name for name, (layer, _, _) in blocks.items() if layer == 1} != {root_name}:
        fail("N=%d table does not have a unique root" % N)
    root_center = blocks[root_name][1]
    if not (-HALF < root_center[0] and root_center[1] < HALF):
        fail("N=%d root does not contain the table contact" % N)
    top_lo = blocks["B1"][1][0]
    if any(top_lo <= center[1] for name, (_, center, _) in blocks.items() if name != "B1"):
        fail("N=%d declared spine does not end at the rightmost block" % N)

    by_L = {}
    for b, (L, c_iv, sup) in blocks.items():
        by_L.setdefault(L, []).append((b, c_iv, sup))

    min_clr = None
    for L, items in by_L.items():
        items_s = sorted(items, key=lambda z: z[1][0], reverse=True)
        for i in range(len(items_s) - 1):
            gap = items_s[i][1][0] - items_s[i + 1][1][1] - ONE
            if gap <= ZERO:
                fail("N=%d same-layer sep fail L=%d (%s vs %s)" % (N, L, items_s[i][0], items_s[i + 1][0]))
            if min_clr is None or gap < min_clr:
                min_clr = gap
        if (L - 1) in by_L:
            for b, c_iv, sup in items:
                for b2, c2_iv, _ in by_L[L - 1]:
                    if b2 not in sup:
                        sep_pos = max(c_iv[0] - c2_iv[1], c2_iv[0] - c_iv[1]) - ONE
                        if sep_pos <= ZERO:
                            fail("N=%d non-supporting overlap L=%d/%d (%s vs %s)" % (N, L, L - 1, b, b2))
                        if min_clr is None or sep_pos < min_clr:
                            min_clr = sep_pos

    if min_clr <= Fraction(1849, 100000):
        fail("N=%d clearance lower bound must exceed 0.01849" % N)
    return best_S, min_sep, min_clr


def verify_pillar2_case(N_key, rec, S_star_hi):
    N = int(N_key)
    profile = [int(x) for x in rec["profile"]]
    if sum(profile) != N or profile[0] != 1 or max(profile) < 3:
        fail("Pillar 2 N=%d invalid non-spinal profile %s" % (N, profile))
    top_b = int(rec["top_block"])
    edges = [tuple(e) for e in rec["edges"]]
    F = [Fraction(s) for s in rec["F"]]
    P = [Fraction(s) for s in rec["P"]]
    ne = len(edges)
    if len(F) != ne or len(P) != ne or len(set(edges)) != ne:
        fail("Pillar 2 N=%d edge vector length mismatch" % N)
    if any(f <= ZERO for f in F):
        fail("Pillar 2 N=%d non-positive force" % N)

    layers = []
    bbl = []
    idx = 0
    for l, cnt in enumerate(profile):
        bbl.append([])
        for _ in range(cnt):
            bbl[-1].append(idx)
            layers.append(l)
            idx += 1

    in_list = [[] for _ in range(N)]
    out_list = [[] for _ in range(N)]
    for e_idx, (a, b) in enumerate(edges):
        if not (0 <= a < N and 0 <= b < N) or layers[a] != layers[b] + 1:
            fail("Pillar 2 N=%d edge (%d,%d) wrong layers %d->%d" % (N, a, b, layers[a], layers[b]))
        in_list[a].append(e_idx)
        out_list[b].append(e_idx)

    # Non-spinal structure check: at least one split-load or multi-edge fan-out in DAG
    split_nodes = sum(1 for i in range(N) if len(in_list[i]) >= 2)
    if split_nodes == 0:
        fail("Pillar 2 N=%d DAG has zero load splits" % N)

    # Exact force balance for all blocks
    for i in range(1, N):
        net_f = sum((F[e] for e in in_list[i]), ZERO) - ONE - sum((F[e] for e in out_list[i]), ZERO)
        if net_f != ZERO:
            fail("Pillar 2 N=%d non-zero force residual on block %d: %s" % (N, i, net_f))
    if ONE + sum((F[e] for e in out_list[0]), ZERO) != Fraction(N):
        fail("Pillar 2 N=%d total weight on root != N" % N)

    # Exact center-of-block coordinates from moment balance
    X = [
        sum((F[e] * P[e] for e in in_list[i]), ZERO) - sum((F[e] * P[e] for e in out_list[i]), ZERO)
        for i in range(N)
    ]
    if sum(X, ZERO) != ZERO:
        fail("Pillar 2 N=%d global COM != 0: %s" % (N, sum(X, ZERO)))
    if not (-HALF < X[0] < HALF):
        fail("Pillar 2 N=%d root block 0 misses table contact x=0: %s" % (N, X[0]))

    # Contact & overlap checks
    for e_idx, (a, b) in enumerate(edges):
        if ONE - abs(X[a] - X[b]) <= ZERO:
            fail("Pillar 2 N=%d non-positive edge overlap (%d,%d)" % (N, a, b))
        if not (X[a] - HALF < P[e_idx] < X[a] + HALF and X[b] - HALF < P[e_idx] < X[b] + HALF):
            fail("Pillar 2 N=%d contact %d outside block bounds" % (N, e_idx))

    # Same-layer separation (decreasing left-to-right within each layer)
    for l, row in enumerate(bbl):
        for i in range(len(row) - 1):
            if X[row[i]] - X[row[i + 1]] - ONE <= ZERO:
                fail("Pillar 2 N=%d same-layer separation failed layer %d" % (N, l))

    # All non-supporting adjacent-layer pairs
    edge_set = set(edges)
    for l in range(1, len(bbl)):
        for a in bbl[l]:
            for b in bbl[l - 1]:
                if (a, b) not in edge_set:
                    if abs(X[a] - X[b]) - ONE <= ZERO:
                        fail("Pillar 2 N=%d non-supporting collision (%d,%d)" % (N, a, b))

    if not 0 <= top_b < N or X[top_b] != max(X):
        fail("Pillar 2 N=%d declared rightmost block mismatch" % N)
    overhang = X[top_b] + HALF
    margin_over_Sstar = overhang - S_star_hi
    if margin_over_Sstar <= ZERO:
        fail("Pillar 2 N=%d overhang %s does not strictly beat S*_hi %s" % (N, overhang, S_star_hi))

    return overhang, margin_over_Sstar


def main():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "witnesses_overhang_20261201.json")
    with open(wpath, "r") as f:
        data = json.load(f)

    p1 = data["pillar1_spinal"]
    expected_p1 = ["16"] + [str(n) for n in range(20, 32)]
    if sorted(p1.keys(), key=int) != expected_p1:
        fail("Unexpected Pillar 1 keys: %s" % list(p1.keys()))

    S_star_intervals = {}
    for nk in expected_p1:
        best_S, min_sep, min_clr = verify_pillar1_case(nk, p1[nk])
        S_star_intervals[int(nk)] = best_S

    n31 = p1["31"]
    bound31 = S_star_intervals[31]
    if (n31["opt_k"] != 9 or n31["v_vec"] != [0,13,0,0,0,0,0,0]
            or not (Fraction("2.6767356106640") < bound31[0] <= bound31[1]
                    < Fraction("2.6767356106641"))):
        fail("The N=31 spine or overhang does not match the stated witness")

    p2 = data["pillar2_nonspinal"]
    if sorted(p2.keys(), key=int) != ["20", "30"]:
        fail("Unexpected Pillar 2 keys: %s" % list(p2.keys()))

    oh20, m20 = verify_pillar2_case("20", p2["20"], S_star_intervals[20][1])
    oh30, m30 = verify_pillar2_case("30", p2["30"], S_star_intervals[30][1])

    dt = time.time() - t0
    sys.stdout.write(
        "OVERHANG_PASS p1_ctrl=16 p1_new=20..31(count=12) p2_nonspinal=N20(oh=%.6f>+%.6f),N30(oh=%.6f>+%.6f) time=%.2fs\n"
        % (float(oh20), float(m20), float(oh30), float(m30), dt)
    )


if __name__ == "__main__":
    main()

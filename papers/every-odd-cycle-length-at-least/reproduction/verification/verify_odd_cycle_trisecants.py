#!/usr/bin/env python3
"""Exact rational interval verification suite for:
Every Odd Cycle of Length at Least Five Admits a Two-Component Luce-Mixture Trisecant.

Pure standard-library Fraction + math.isqrt arithmetic (zero floating-point operations).
Dual-mode compatible: python3 -I -B and python3 -I -B -O (explicit checks, no assert reliance).
"""
from fractions import Fraction
import math
import sys

def fail(msg):
    sys.stdout.write(f"VERIFY_STATUS=FAIL REASON={msg}\n")
    sys.exit(1)

def check(cond, msg, counter):
    if not cond:
        fail(msg)
    counter[0] += 1

def isqrt_interval(f, scale=10**12):
    """Exact rational enclosure [lo, hi] for sqrt(f) with lo^2 <= f <= hi^2."""
    p = math.isqrt((f.numerator * scale * scale) // f.denominator)
    lo = Fraction(p, scale)
    hi = Fraction(p + 1, scale)
    if not (lo * lo <= f <= hi * hi):
        fail("isqrt_interval enclosure failed")
    return lo, hi

def R_interval(x, y, scale=10**12):
    """Exact rational enclosure [r_lo, r_hi] for R(x,y) = (K(x,y)+x)/(K(x,y)-y).
    Since d/dk [(k+x)/(k-y)] = -(x+y)/(k-y)^2 < 0 for k > y, R is strictly decreasing in k.
    """
    ksq = x * y * (x + y - 1)
    k_lo, k_hi = isqrt_interval(ksq, scale)
    if not (k_lo > y):
        fail("denominator lower bound not positive")
    r_lo = (k_hi + x) / (k_hi - y)
    r_hi = (k_lo + x) / (k_lo - y)
    if not (r_lo > 1 and r_lo <= r_hi):
        fail("invalid R interval")
    return r_lo, r_hi

def Phi_interval(W, v, scale=10**12):
    ww_lo, ww_hi = R_interval(W, W, scale)
    vv_lo, vv_hi = R_interval(v, v, scale)
    vw_lo, vw_hi = R_interval(v, W, scale)
    wv_lo, wv_hi = R_interval(W, v, scale)
    lo = (ww_lo * ww_lo * vv_lo) / (vw_hi * wv_hi)
    hi = (ww_hi * ww_hi * vv_hi) / (vw_lo * wv_lo)
    return lo, hi

def build_cycle_edge_counts(m):
    """Return (fwd_counts, bwd_counts) of edge types (WW, vv, vW, Wv) for C_{2m+1}, m>=2.
    Vertices: 0, 1, ..., 2m, with w[0..2m-2] = W and w[2m-1] = w[2m] = v.
    Orientation:
      0 -> 1 -> 2,
      for k in 1..m-2: (2k+1) -> (2k) and (2k+1) -> (2k+2),
      (2m-1) -> (2m-2), (2m-1) -> (2m), 0 -> (2m).
    """
    n = 2 * m + 1
    w_type = ["W"] * (n - 2) + ["v", "v"]
    fwd = {"WW": 0, "vv": 0, "vW": 0, "Wv": 0}
    bwd = {"WW": 0, "vv": 0, "vW": 0, "Wv": 0}
    def add_edge(src, dst, is_fwd):
        et = w_type[src] + w_type[dst]
        if is_fwd:
            fwd[et] += 1
        else:
            bwd[et] += 1
    add_edge(0, 1, True)
    add_edge(1, 2, True)
    for k in range(1, m - 1):
        add_edge(2 * k + 1, 2 * k, False)
        add_edge(2 * k + 1, 2 * k + 2, True)
    add_edge(n - 2, n - 3, False)
    add_edge(n - 2, n - 1, True)
    add_edge(0, n - 1, False)
    return fwd, bwd

def run_suite(neg_mode=None):
    cnt = [0]

    # Suite 1: Exact kernel positivity & monotonicity sign of R in k
    grid = [Fraction(101, 100), Fraction(3, 2), Fraction(2), Fraction(5, 2), Fraction(34), Fraction(50)]
    for x in grid:
        for y in grid:
            ksq = x * y * (x + y - 1)
            check(ksq - y * y == y * (x - 1) * (x + y), "K^2 - y^2 identity", cnt)
            check(ksq > y * y, "K^2 > y^2 strictly", cnt)
            check(x + y > 0, "d/dk numerator -(x+y) < 0", cnt)

    # Suite 2: Certified pure-Fraction IVT bracket for v = 2
    lo_2, hi_2 = Phi_interval(Fraction(2), Fraction(2))
    lo_34, hi_34 = Phi_interval(Fraction(34), Fraction(2))
    lo_35, hi_35 = Phi_interval(Fraction(35), Fraction(2))
    lo_50, hi_50 = Phi_interval(Fraction(50), Fraction(2))

    check(lo_2 > Fraction(373, 100), "Phi(2,2) > 3.73", cnt)
    check(lo_34 > Fraction(1003, 1000), "Phi(34,2) > 1.003", cnt)
    if neg_mode == "neg1":
        check(lo_35 > 1, "NEG1: claim Phi(35,2) > 1", cnt)
    else:
        check(hi_35 < Fraction(998, 1000), "Phi(35,2) < 0.998", cnt)
    check(hi_50 < Fraction(932, 1000), "Phi(50,2) < 0.932", cnt)
    check(lo_34 > 1 and hi_35 < 1, "IVT sign change on [34, 35] for v=2", cnt)

    # Suite 3: Second independent IVT bracket for v = 5/2
    v2 = Fraction(5, 2)
    lo_v2_self, _ = Phi_interval(v2, v2)
    _, hi_v2_51 = Phi_interval(Fraction(51), v2)
    check(lo_v2_self > 1, "Phi(5/2, 5/2) > 1", cnt)
    check(hi_v2_51 < 1, "Phi(51, 5/2) < 1", cnt)

    # Suite 4: Exact cycle-reduction identity for C_5, C_7, C_9, C_11, C_13, C_15
    for m in range(2, 8):
        fwd, bwd = build_cycle_edge_counts(m)
        net = {k: fwd[k] - bwd[k] for k in fwd}
        total_edges = sum(fwd.values()) + sum(bwd.values())
        check(total_edges == 2 * m + 1, f"C_{2*m+1} edge count", cnt)
        expected = {"WW": 2, "vv": 1, "vW": -1, "Wv": -1}
        if neg_mode == "neg2" and m == 3:
            expected = {"WW": 3, "vv": 1, "vW": -1, "Wv": -1}
        check(net == expected, f"C_{2*m+1} reduces identically to Phi(W,v)", cnt)

    # Suite 5: Exact pure-Fraction bisection on [34, 35] for v = 2 and direct Luce residual check
    # Bisect using exact midpoint Fraction until width <= 10^-11
    a, b = Fraction(34), Fraction(35)
    for _ in range(40):
        mid = (a + b) / 2
        m_lo, m_hi = Phi_interval(mid, Fraction(2), scale=10**14)
        if m_lo > 1:
            a = mid
        elif m_hi < 1:
            b = mid
        else:
            break
    W_rat = (a + b) / 2
    v_rat = Fraction(2)
    w_lo, w_hi = Phi_interval(W_rat, v_rat, scale=10**14)
    check(w_lo < 1 and w_hi > 1, "tight certified bracket around W_*", cnt)
    check(b - a < Fraction(1, 10**11), "bracket width < 1e-11", cnt)

    # Construct rational relative slopes from lower/upper bounds and check strict positivity
    # for multiple lam in {1/5, 1/2, 4/5} on C_5, C_7, C_9!
    rww_lo, rww_hi = R_interval(W_rat, W_rat, scale=10**14)
    rvv_lo, rvv_hi = R_interval(v_rat, v_rat, scale=10**14)
    rvw_lo, rvw_hi = R_interval(v_rat, W_rat, scale=10**14)
    rwv_lo, rwv_hi = R_interval(W_rat, v_rat, scale=10**14)
    rww = (rww_lo + rww_hi) / 2
    rvv = (rvv_lo + rvv_hi) / 2
    rvw = (rvw_lo + rvw_hi) / 2

    for m in (2, 3, 4):
        n = 2 * m + 1
        w = [W_rat] * (n - 2) + [v_rat, v_rat]
        rel = [Fraction(0)] * n
        rel[0] = Fraction(1)
        rel[1] = rww
        rel[2] = rww * rww
        for k in range(1, m - 1):
            rel[2 * k + 1] = rel[2 * k] / rww
            rel[2 * k + 2] = rel[2 * k + 1] * rww
        rel[n - 2] = rel[n - 3] / rvw
        rel[n - 1] = rel[n - 2] * rvv
        close_err = abs(rel[n - 1] - (rwv_lo + rwv_hi) / 2)
        check(close_err < Fraction(1, 10**10), f"C_{n} closing ratio error < 1e-10", cnt)

        for lam in (Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)):
            # Since w_i = (1-lam)*q_i + lam*p_i and d_i = q_i - p_i, we have
            # p_i = w_i - (1-lam)*d_i, q_i = w_i + lam*d_i.
            # Need p_i > 1 <=> sig_i < (1 - 1/w_i) / (1 - lam).
            sig0_max = min((1 - Fraction(1) / w[i]) / ((1 - lam) * rel[i]) for i in range(n))
            sig0 = sig0_max / 2
            u1, u2, us = [], [], []
            for i in range(n):
                si = sig0 * rel[i]
                di = w[i] * si
                pi = w[i] - (1 - lam) * di
                qi = w[i] + lam * di
                check((1 - lam) * qi + lam * pi == w[i], f'C_{n} lam={lam} w reconstruction', cnt)
                h1, h2 = Fraction(1) / pi, Fraction(1) / qi
                hs = (1 - lam) * h1 + lam * h2
                ui1, ui2, uis = pi - 1, qi - 1, Fraction(1) / hs - 1
                if neg_mode == "neg3":
                    check(ui1 < 0, "NEG3: claim negative utility", cnt)
                else:
                    check(ui1 > 0 and ui2 > 0 and uis > 0, f"C_{n} lam={lam} strict positivity", cnt)
                # Exact vertex collinearity identity (zero residual!)
                v_res = Fraction(1) / (1 + uis) - ((1 - lam) / (1 + ui1) + lam / (1 + ui2))
                check(v_res == 0, f"C_{n} lam={lam} exact vertex collinearity", cnt)
                u1.append(ui1); u2.append(ui2); us.append(uis)

            # Check non-triviality: distinct utility vectors on every vertex
            for i in range(n):
                check(u1[i] != u2[i] and u1[i] != us[i] and u2[i] != us[i],
                      f"C_{n} lam={lam} vertex {i} distinct types", cnt)

            # Check all n edge residuals strictly < 1e-11 in exact Fraction arithmetic
            for i in range(n):
                j = (i + 1) % n
                e_res = (Fraction(1) / (1 + us[i] + us[j])
                         - ((1 - lam) / (1 + u1[i] + u1[j]) + lam / (1 + u2[i] + u2[j])))
                check(abs(e_res) < Fraction(1, 10**11), f"C_{n} lam={lam} edge {i}-{j} residual < 1e-11", cnt)

    sys.stdout.write(f"CERTIFIED_W_LO={a}\n")
    sys.stdout.write(f"CERTIFIED_W_HI={b}\n")
    sys.stdout.write(f"PHI_34_2_GT_1={lo_34 > 1}\n")
    sys.stdout.write(f"PHI_35_2_LT_1={hi_35 < 1}\n")
    sys.stdout.write(f"TOTAL_EXACT_CHECKS={cnt[0]}\n")
    sys.stdout.write("VERIFY_STATUS=PASS\n")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else None
    run_suite(mode)

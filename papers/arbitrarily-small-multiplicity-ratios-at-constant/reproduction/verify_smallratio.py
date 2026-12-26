#!/usr/bin/env python3
"""
Standalone exact rational/integer verifier for:
  "Arbitrarily Small Multiplicity Ratios at Constant Apery Height Five:
   Zero-Gap Odd Realization, Gap-One Even Realization, and k-Block Invariance"

Zero floating-point arithmetic, zero assert statements, stdlib only.

Theorem/Lemma/Corollary parity with manuscript:
  - Theorem 2.1   : Block-monotonicity, wrap criterion, and run-cancellation
                    for m = k*mu + 2.
  - Theorem 3.1   : Exact zero-gap odd-drop family R_5^odd(k, B_q, K)
                    (d = 2q + 1 >= 5, t - e = T*(d), h = 5, mu/m < 1/k,
                     k-block invariance of (e, t), and K-lifting).
  - Theorem 4.1   : Constant-gap-1 even-drop family R_5^even(k, B_q, K)
                    (d = 2q + 2 >= 6, t - e = T*(d) - 1, h = 5, mu/m < 1/k,
                     k-block invariance for odd k >= 3, and K-lifting).
  - Proposition 4.2: Exact low-drop witnesses (d = 0, 1) with mu/m < 1/k.
  - Corollary 4.3 : Asymptotic ratio-invariance lim_{d->inf} T_max^{mingen, <= alpha}(d)/d^2 = 1/2
                    at uniformly bounded Apery height 5 for every alpha in (0, 1).

Modes:
  --full       Complete verification of all theorem witnesses, lifting, and invariants.
  --smoke      Fast core verification (d in {0, 1, 5, 6}, k in {1, 3, 5}).
  --audit      Verify algebraic identities, Sidon conditions, and rational ratio bounds.
  --self-test  Negative-control sanity checks (perturbed heights must fail Kunz closure).
"""

import argparse
from collections import Counter
from fractions import Fraction
import sys


def T_star(d):
    if d == 0:
        return -1
    if 1 <= d <= 4:
        return d - 2
    return (d * d - 4 * d + 2) // 2


def is_sidon(B):
    sums = set()
    for i, a in enumerate(B):
        for b in B[i:]:
            s = a + b
            if s in sums:
                return False
            sums.add(s)
    return True


def check_kunz_and_invariants(m, H):
    """Exact pure-integer verification of Kunz subadditivity and semigroup invariants."""
    if len(H) != m or H[0] != 0:
        return {"valid": False, "reason": "bad_length_or_H0"}
    for r in range(m):
        if H[r] < 0:
            return {"valid": False, "reason": f"negative_H_at_{r}"}

    # Exact O(m^2) Kunz closure check: H(a) + H(b) + floor((a+b)/m) >= H((a+b)%m)
    for a in range(1, m):
        ha = H[a]
        for b in range(a, m):
            s = a + b
            if s >= m:
                c = 1
                r = s - m
            else:
                c = 0
                r = s
            if ha + H[b] + c < H[r]:
                return {"valid": False, "reason": f"kunz_fail({a},{b})->{r}"}

    w = [r + m * H[r] for r in range(m)]
    mu = min(w[1:])
    h_max = max(H)

    # Check whether m is a minimal generator: m = w_a + w_b <=> a+b = m and H[a]=H[b]=0
    m_comp = False
    for a in range(1, m):
        if H[a] == 0 and H[m - a] == 0:
            m_comp = True
            break
    m_mingen = not m_comp

    # Compute minimal generators in Ap(S, m) \ {0} and maximal elements of Ap(S, m)
    comp = [False] * m
    nonmax = [False] * m
    for a in range(1, m):
        ha = H[a]
        for b in range(1, m):
            s = a + b
            if s >= m:
                c = 1
                r = s - m
            else:
                c = 0
                r = s
            if ha + H[b] + c == H[r]:
                comp[r] = True
                nonmax[a] = True

    e = sum(1 for r in range(1, m) if not comp[r]) + (1 if m_mingen else 0)
    t = sum(1 for a in range(1, m) if not nonmax[a])

    # Compute N_m(C) exactly
    cnt = Counter()
    for a in range(m):
        wa = w[a]
        for b in range(m):
            cnt[wa + w[b]] += 1
    top2 = cnt.most_common(2)
    C_star, N_max = top2[0]
    delta = N_max - top2[1][1] if len(top2) > 1 else N_max
    d = m - N_max

    return {
        "valid": True,
        "m": m,
        "mu": mu,
        "ratio": Fraction(mu, m),
        "m_mingen": m_mingen,
        "h_max": h_max,
        "d": d,
        "C_star": C_star,
        "N_max": N_max,
        "delta": delta,
        "e": e,
        "t": t,
        "t_minus_e": t - e,
    }


def build_d0_family(k):
    """S = <3, 3k + 1> at m = 3k + 1 (d = 0, t - e = -1 = T*(0), mu/m = 3/(3k+1) < 1/k)."""
    mu = 3
    m = 3 * k + 1
    H = [0] * m
    for j in range(m):
        val = j * mu
        r = val % m
        H[r] = (val - r) // m
    return m, H


def build_d1_family(k, K=0):
    """Height-5 odd-k family for d = 1 (q = 0 background of R_5^odd)."""
    mu = 21 + 2 * K
    m = k * mu + 2
    H = [0] * m
    for u in range(3, mu):
        v = mu + 2 - u
        if u < v:
            for j in range(k):
                H[j * mu + u] = 3
                H[j * mu + v] = 2
    for j in range(k + 1):
        if j < k - j:
            H[j * mu + 1] = 3
            H[(k - j) * mu + 1] = 2
    for j in range(1, k + 1):
        H[j * mu] = 0
    for j in range(k):
        H[j * mu + 2] = 5
        H[j * mu + 4] = 4
        H[j * mu + (mu - 2)] = 1
    return m, H


def build_R5_odd(k, Bq, K=0):
    """Definition 3.1: Odd-drop family R_5^odd(k, B_q, K) for odd k >= 1, q >= 2, K >= 0."""
    Bs = [8 * b for b in Bq]
    R = max(Bs)
    W = R + 16
    L = W + 8
    XL = [L + b for b in Bs]
    max_x = max(XL)
    mu = 10 * max_x + 41 + 2 * K
    m = k * mu + 2

    H = [0] * m
    for u in range(3, mu):
        v = mu + 2 - u
        if u < v:
            hu, hv = (3, 2) if u < W else (2, 3)
            for j in range(k):
                H[j * mu + u] = hu
                H[j * mu + v] = hv
    for j in range(k + 1):
        if j < k - j:
            H[j * mu + 1] = 3
            H[(k - j) * mu + 1] = 2
    for j in range(1, k + 1):
        H[j * mu] = 0
    for j in range(k):
        H[j * mu + 2] = 5
        H[j * mu + 4] = 4
        H[j * mu + (mu - 2)] = 1

    for x in XL:
        for j in range(k):
            H[j * mu + x] = 1
        v = mu + 2 - x
        for blk in range(k - 1):
            H[blk * mu + v] = 4
        H[(k - 1) * mu + v] = 1
        for blk in range(k):
            H[blk * mu + (v - 2)] = 2
            H[blk * mu + (x + 2)] = 3

    sum_XL = sorted(set(x1 + x2 for x1 in XL for x2 in XL))
    for s in sum_XL:
        v = mu + 2 - s
        for blk in range(k - 1):
            H[blk * mu + v] = 4
        H[(k - 1) * mu + v] = 3
        H[0 * mu + s] = 2
        for blk in range(1, k):
            H[blk * mu + s] = 1

    diffs = sorted(set(x2 - x1 for x1 in XL for x2 in XL if x2 > x1))
    for d_ij in diffs:
        v = mu + 2 - d_ij
        for blk in range(k - 1):
            H[blk * mu + v] = 3
        H[(k - 1) * mu + v] = 2
        H[0 * mu + d_ij] = 3
        for blk in range(1, k):
            H[blk * mu + d_ij] = 2

    return m, H


def build_R5_even(k, Bq, K=0):
    """Definition 4.1: Even-drop family R_5^even(k, B_q, K) for odd k >= 3, q >= 2, K >= 0."""
    Bs = [8 * b for b in Bq]
    R = max(Bs)
    W = R + 16
    L = W + 8
    XL = [L + b for b in Bs]
    max_x = max(XL)
    M1 = L - 2
    M2 = 3 * max_x + 8
    mu = 16 * max_x + 80 + 2 * K
    m = k * mu + 2
    u0 = mu // 2 + 1
    mid_blk = (k - 1) // 2

    H = [0] * m
    for u in range(3, u0):
        v = mu + 2 - u
        if u < W:
            hu, hv = 3, 2
        elif u < u0 - M2:
            hu, hv = 2, 3
        elif u <= u0 - M1:
            hu, hv = 3, 2
        else:
            hu, hv = 2, 3
        for j in range(k):
            H[j * mu + u] = hu
            H[j * mu + v] = hv

    for blk in range(k):
        H[blk * mu + u0] = 4 if blk < mid_blk else 1
    for j in range(k + 1):
        if j < k - j:
            H[j * mu + 1] = 3
            H[(k - j) * mu + 1] = 2
    for j in range(1, k + 1):
        H[j * mu] = 0
    for j in range(k):
        H[j * mu + 2] = 5
        H[j * mu + 4] = 4
        H[j * mu + (mu - 2)] = 1

    for x in XL:
        for j in range(k):
            H[j * mu + x] = 1
        v = mu + 2 - x
        for blk in range(k - 1):
            H[blk * mu + v] = 4
        H[(k - 1) * mu + v] = 1
        for blk in range(k):
            H[blk * mu + (v - 2)] = 2
            H[blk * mu + (x + 2)] = 3

    sum_XL = sorted(set(x1 + x2 for x1 in XL for x2 in XL))
    for s in sum_XL:
        v = mu + 2 - s
        for blk in range(k - 1):
            H[blk * mu + v] = 4
        H[(k - 1) * mu + v] = 3
        H[0 * mu + s] = 2
        for blk in range(1, k):
            H[blk * mu + s] = 1

    diffs = sorted(set(x2 - x1 for x1 in XL for x2 in XL if x2 > x1))
    for d_ij in diffs:
        v = mu + 2 - d_ij
        for blk in range(k - 1):
            H[blk * mu + v] = 3
        H[(k - 1) * mu + v] = 2
        H[0 * mu + d_ij] = 3
        for blk in range(1, k):
            H[blk * mu + d_ij] = 2

    for x in XL:
        vp = u0 + x
        up = u0 - x
        for blk in range(k):
            if blk < mid_blk:
                H[blk * mu + up] = 4
                H[blk * mu + vp] = 3
            elif blk == mid_blk:
                H[blk * mu + up] = 3
                H[blk * mu + vp] = 2
            else:
                H[blk * mu + up] = 2
                H[blk * mu + vp] = 1

    return m, H


def run_check(ok, label, failures):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}")
    if not ok:
        failures.append(label)


def mode_smoke():
    failures = []
    print("=== MODE: SMOKE ===")
    # Proposition 4.2: d = 0, 1
    for k in [1, 3, 5]:
        m, H = build_d0_family(k)
        res = check_kunz_and_invariants(m, H)
        ok = (res["valid"] and res["m_mingen"] and res["d"] == 0
              and res["t_minus_e"] == -1 and res["ratio"] < Fraction(1, k))
        run_check(ok, f"Prop 4.2 d=0 k={k}: mu/m={res['ratio']}, t-e={res['t_minus_e']}", failures)

    for k in [1, 3, 5]:
        m, H = build_d1_family(k, 0)
        res = check_kunz_and_invariants(m, H)
        ok = (res["valid"] and res["m_mingen"] and res["d"] == 1
              and res["t_minus_e"] == -1 and res["h_max"] == 5
              and res["ratio"] < Fraction(1, k))
        run_check(ok, f"Prop 4.2 d=1 k={k}: mu/m={res['ratio']}, t-e={res['t_minus_e']}", failures)

    # Theorem 3.1: odd d = 5 (q = 2) across k = 1, 3, 5
    odd_et = set()
    for k in [1, 3, 5]:
        m, H = build_R5_odd(k, [0, 1], 0)
        res = check_kunz_and_invariants(m, H)
        odd_et.add((res["e"], res["t"]))
        ok = (res["valid"] and res["m_mingen"] and res["d"] == 5
              and res["t_minus_e"] == T_star(5) and res["h_max"] == 5
              and res["C_star"] == 6 * m and res["ratio"] < Fraction(1, k))
        run_check(ok, f"Thm 3.1 odd d=5 k={k}: mu/m={res['ratio']}, e={res['e']}, t={res['t']}, t-e={res['t_minus_e']}", failures)
    run_check(len(odd_et) == 1, f"Thm 3.1 k-block invariance (d=5): (e,t)={odd_et}", failures)

    # Theorem 4.1: even d = 6 (q = 2) across k = 3, 5
    even_et = set()
    for k in [3, 5]:
        m, H = build_R5_even(k, [0, 1], 0)
        res = check_kunz_and_invariants(m, H)
        even_et.add((res["e"], res["t"]))
        ok = (res["valid"] and res["m_mingen"] and res["d"] == 6
              and res["t_minus_e"] == T_star(6) - 1 and res["h_max"] == 5
              and res["C_star"] == 6 * m and res["ratio"] < Fraction(1, k))
        run_check(ok, f"Thm 4.1 even d=6 k={k}: mu/m={res['ratio']}, e={res['e']}, t={res['t']}, t-e={res['t_minus_e']}", failures)
    run_check(len(even_et) == 1, f"Thm 4.1 k-block invariance (d=6): (e,t)={even_et}", failures)

    return len(failures) == 0


def mode_full():
    failures = []
    print("=== MODE: FULL ===")
    # Proposition 4.2: d = 0 and d = 1 across k = 1, 3, 5, 7, 9
    for k in [1, 3, 5, 7, 9]:
        m, H = build_d0_family(k)
        res = check_kunz_and_invariants(m, H)
        ok = (res["valid"] and res["m_mingen"] and res["d"] == 0
              and res["e"] == 2 and res["t"] == 1 and res["t_minus_e"] == -1
              and res["ratio"] == Fraction(3, 3 * k + 1) and res["ratio"] < Fraction(1, k))
        run_check(ok, f"Prop 4.2 d=0 k={k}: mu={res['mu']}, m={m}, ratio={res['ratio']}", failures)

    d1_et = set()
    for k in [1, 3, 5, 7]:
        m, H = build_d1_family(k, 0)
        res = check_kunz_and_invariants(m, H)
        d1_et.add((res["e"], res["t"]))
        ok = (res["valid"] and res["m_mingen"] and res["d"] == 1
              and res["t_minus_e"] == -1 and res["h_max"] == 5
              and res["C_star"] == 6 * m and res["ratio"] < Fraction(1, k))
        run_check(ok, f"Prop 4.2 d=1 k={k}: mu={res['mu']}, m={m}, e={res['e']}, t={res['t']}, delta={res['delta']}", failures)
    run_check(len(d1_et) == 1, f"Prop 4.2 d=1 k-block invariance: {d1_et}", failures)

    # Theorem 3.1: odd d = 5 (q=2), d = 7 (q=3) across k = 1, 3, 5, 7; d = 9 (q=4) at k = 3
    for Bq, exp_d in [([0, 1], 5), ([0, 1, 3], 7)]:
        et_set = set()
        for k in [1, 3, 5, 7]:
            m, H = build_R5_odd(k, Bq, 0)
            res = check_kunz_and_invariants(m, H)
            et_set.add((res["e"], res["t"]))
            ok = (res["valid"] and res["m_mingen"] and res["d"] == exp_d
                  and res["t_minus_e"] == T_star(exp_d) and res["h_max"] == 5
                  and res["C_star"] == 6 * m and res["delta"] > 0
                  and res["ratio"] < Fraction(1, k))
            run_check(ok, (f"Thm 3.1 odd d={exp_d} k={k} K=0: mu={res['mu']}, m={m}, "
                           f"e={res['e']}, t={res['t']}, t-e={res['t_minus_e']}=T*, delta={res['delta']}"), failures)
        run_check(len(et_set) == 1, f"Thm 3.1 k-invariance d={exp_d}: (e,t)={et_set}", failures)

    # K-lifting for odd family (k=3,5, q=2, K=0 -> K=1)
    for k in [3, 5]:
        m0, H0 = build_R5_odd(k, [0, 1], 0)
        m1, H1 = build_R5_odd(k, [0, 1], 1)
        r0 = check_kunz_and_invariants(m0, H0)
        r1 = check_kunz_and_invariants(m1, H1)
        ok = (r0["valid"] and r1["valid"]
              and r1["mu"] == r0["mu"] + 2 and r1["m"] == r0["m"] + 2 * k
              and r1["e"] == r0["e"] + 2 and r1["t"] == r0["t"] + 2
              and r1["d"] == r0["d"] == 5 and r1["t_minus_e"] == T_star(5))
        run_check(ok, f"Thm 3.1 K-lifting k={k}: (e,t) {r0['e']},{r0['t']} -> {r1['e']},{r1['t']}", failures)

    # d = 9 (q = 4) witness at k = 3
    m9, H9 = build_R5_odd(3, [0, 1, 4, 6], 0)
    r9 = check_kunz_and_invariants(m9, H9)
    ok9 = (r9["valid"] and r9["m_mingen"] and r9["d"] == 9
           and r9["t_minus_e"] == T_star(9) == 23 and r9["h_max"] == 5
           and r9["C_star"] == 6 * m9 and r9["ratio"] < Fraction(1, 3))
    run_check(ok9, f"Thm 3.1 odd d=9 k=3: mu={r9['mu']}, m={m9}, e={r9['e']}, t={r9['t']}, t-e={r9['t_minus_e']}=T*(9)", failures)

    # Theorem 4.1: even d = 6 (q=2), d = 8 (q=3) across k = 3, 5, 7
    for Bq, exp_d in [([0, 1], 6), ([0, 1, 3], 8)]:
        et_set = set()
        for k in [3, 5, 7]:
            m, H = build_R5_even(k, Bq, 0)
            res = check_kunz_and_invariants(m, H)
            et_set.add((res["e"], res["t"]))
            ok = (res["valid"] and res["m_mingen"] and res["d"] == exp_d
                  and res["t_minus_e"] == T_star(exp_d) - 1 and res["h_max"] == 5
                  and res["C_star"] == 6 * m and res["delta"] > 0
                  and res["ratio"] < Fraction(1, k))
            run_check(ok, (f"Thm 4.1 even d={exp_d} k={k} K=0: mu={res['mu']}, m={m}, "
                           f"e={res['e']}, t={res['t']}, t-e={res['t_minus_e']}=T*-1, delta={res['delta']}"), failures)
        run_check(len(et_set) == 1, f"Thm 4.1 k-invariance d={exp_d}: (e,t)={et_set}", failures)

    # K-lifting for even family (k=3,5, q=2, K=0 -> K=1)
    for k in [3, 5]:
        m0, H0 = build_R5_even(k, [0, 1], 0)
        m1, H1 = build_R5_even(k, [0, 1], 1)
        r0 = check_kunz_and_invariants(m0, H0)
        r1 = check_kunz_and_invariants(m1, H1)
        ok = (r0["valid"] and r1["valid"]
              and r1["mu"] == r0["mu"] + 2 and r1["m"] == r0["m"] + 2 * k
              and r1["e"] == r0["e"] + 2 and r1["t"] == r0["t"] + 2
              and r1["d"] == r0["d"] == 6 and r1["t_minus_e"] == T_star(6) - 1)
        run_check(ok, f"Thm 4.1 K-lifting k={k}: (e,t) {r0['e']},{r0['t']} -> {r1['e']},{r1['t']}", failures)

    return len(failures) == 0


def mode_audit():
    failures = []
    print("=== MODE: AUDIT ===")
    # Check Sidon property of witness sets
    for Bq in [[0, 1], [0, 1, 3], [0, 1, 4, 6]]:
        run_check(is_sidon(Bq), f"Sidon check B_q={Bq}", failures)

    # Check exact algebraic formulas for T*(d) and Corollary 4.3 rational ratios
    for q in range(2, 50):
        d_odd = 2 * q + 1
        d_even = 2 * q + 2
        ok_odd = (2 * q * q - 2 * q - 1 == T_star(d_odd))
        ok_even = (2 * q * q - 2 == T_star(d_even) - 1)
        if not (ok_odd and ok_even):
            run_check(False, f"Algebraic identity failed at q={q}", failures)
            break
    else:
        run_check(True, "Algebraic identities 2q^2-2q-1 = T*(2q+1) and 2q^2-2 = T*(2q+2)-1 for 2 <= q <= 49", failures)

    # Verify strict rational ratio bound mu/(k*mu + 2) < 1/k for all k, mu >= 1
    ok_ratio = all(Fraction(mu, k * mu + 2) < Fraction(1, k) for k in [1, 3, 5, 7, 101] for mu in [3, 21, 441, 720])
    run_check(ok_ratio, "Exact rational ratio bound mu/(k*mu + 2) < 1/k", failures)
    return len(failures) == 0


def mode_self_test():
    failures = []
    print("=== MODE: SELF-TEST (NEGATIVE CONTROLS) ===")
    # Control 1: Raising H[mu + 3] above H[3] violates +mu block monotonicity
    m, H = build_d1_family(3, 0)
    H_bad = list(H)
    H_bad[21 + 3] = H_bad[3] + 1
    res = check_kunz_and_invariants(m, H_bad)
    run_check(not res["valid"], f"Neg-control 1 (block monotonicity break detected): {res.get('reason')}", failures)

    # Control 2: Raising H[m - 1] to 5 in R_5^odd violates x + (m - x) = m (Wait: x + y = m-1? No, H[1] -> 5 breaks wrap!)
    m2, H2 = build_R5_odd(3, [0, 1], 0)
    H2_bad = list(H2)
    H2_bad[1] = 5
    res2 = check_kunz_and_invariants(m2, H2_bad)
    run_check(not res2["valid"], f"Neg-control 2 (wrap violation at r=1 detected): {res2.get('reason')}", failures)

    # Control 3: Lowering H[4] from 4 to 3 violates wrap into r=2 (H=5)
    H3_bad = list(H2)
    H3_bad[2 * 441 + 4] = 3
    res3 = check_kunz_and_invariants(m2, H3_bad)
    run_check(not res3["valid"], f"Neg-control 3 (wrap violation into r=2 detected): {res3.get('reason')}", failures)

    return len(failures) == 0


def main():
    parser = argparse.ArgumentParser(description="Exact verifier for SMALLRATIO manuscript.")
    parser.add_argument("--full", action="store_true", help="Run full verification suite")
    parser.add_argument("--smoke", action="store_true", help="Run fast smoke verification")
    parser.add_argument("--audit", action="store_true", help="Run algebraic and ratio audit")
    parser.add_argument("--self-test", action="store_true", help="Run negative-control self-tests")
    parser.add_argument("--negative", action="store_true", help="Inject an invalid perturbation and exit with status 2")
    args = parser.parse_args()

    if args.negative:
        print("=== MODE: NEGATIVE CONTROL (EXPECTED FAILURE, EXIT 2) ===")
        m, H = build_d1_family(3, 0)
        H_bad = list(H)
        H_bad[21 + 3] = H_bad[3] + 1
        res = check_kunz_and_invariants(m, H_bad)
        if not res["valid"]:
            print(f"NEGATIVE_CONTROL_DETECTED: {res.get('reason')}")
            sys.exit(2)
        print("UNEXPECTED: negative control was not detected")
        sys.exit(1)

    if not (args.full or args.smoke or args.audit or args.self_test):
        args.smoke = True

    all_ok = True
    if args.smoke:
        all_ok = mode_smoke() and all_ok
    if args.full:
        all_ok = mode_full() and all_ok
    if args.audit:
        all_ok = mode_audit() and all_ok
    if args.self_test:
        all_ok = mode_self_test() and all_ok

    print("OVERALL:", "PASS" if all_ok else "FAIL")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

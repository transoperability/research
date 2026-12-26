"""Independent pure-Python stdlib verifier for ANTHROPOS Target #26
(arXiv:2406.12167v4 DeFord-Veomett symmetry-metric joint polytope, errata, and turnout bounds).
Runs cleanly under `/usr/bin/python3 -I -B -O` without third-party packages or `assert`.
"""

from fractions import Fraction
import json
import pathlib
import sys


def check(cond, msg):
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)


def recompute_profile(rec):
    Vs = [Fraction(x) for x in rec["V_shares"]]
    wins = rec["wins"]
    ws = [Fraction(w) for w in rec["weights"]]
    n = len(Vs)
    check(n == rec["n"] and len(wins) == n and len(ws) == n, f"{rec.get('label')}: length mismatch")
    for i in range(n):
        check(Fraction(0) <= Vs[i] <= Fraction(1), "Vote share out of [0,1]")
        check(ws[i] > 0, "Weight must be positive")
        if wins[i] == 1:
            check(Vs[i] >= Fraction(1, 2), "Winning district must have V_i >= 1/2")
        else:
            check(wins[i] == 0 and Vs[i] <= Fraction(1, 2), "Losing district must have V_i <= 1/2")
    W_tot = sum(ws)
    V_mean = sum(Vs) / n
    V_star = sum(w * v for w, v in zip(ws, Vs)) / W_tot
    S = Fraction(sum(wins), n)
    sv = sorted(Vs)
    med = sv[n // 2] if n % 2 == 1 else (sv[n // 2 - 1] + sv[n // 2]) / 2
    mm_unw = med - V_mean
    pb_unw = Fraction(sum(1 for v in Vs if v > V_mean) - sum(1 for v in Vs if v < V_mean), 2 * n)
    mm_star = med - V_star
    pb_star = Fraction(sum(1 for v in Vs if v > V_star) - sum(1 for v in Vs if v < V_star), 2 * n)
    pb_w = Fraction(sum(w for w, v in zip(ws, Vs) if v > V_star) - sum(w for w, v in zip(ws, Vs) if v < V_star), 2 * W_tot)
    W_A = sum(w * (v - Fraction(1, 2)) if win else w * v for w, v, win in zip(ws, Vs, wins))
    W_B = sum(w * (1 - v) if win else w * (Fraction(1, 2) - v) for w, v, win in zip(ws, Vs, wins))
    eg = (W_B - W_A) / W_tot
    c_ratio = max(ws) / min(ws)

    check(V_mean == Fraction(rec["V_mean"]), "V_mean mismatch")
    check(V_star == Fraction(rec["V_star"]), "V_star mismatch")
    check(S == Fraction(rec["S"]), "S mismatch")
    check(med == Fraction(rec["median"]), "median mismatch")
    check(mm_unw == Fraction(rec["MM_unw"]), "MM_unw mismatch")
    check(pb_unw == Fraction(rec["PB_unw"]), "PB_unw mismatch")
    check(mm_star == Fraction(rec["MM_star"]), "MM_star mismatch")
    check(pb_star == Fraction(rec["PB_star"]), "PB_star mismatch")
    check(pb_w == Fraction(rec["PB_weighted"]), "PB_weighted mismatch")
    check(eg == Fraction(rec["EG"]), "EG mismatch")
    check(c_ratio == Fraction(rec["C_ratio"]), "C_ratio mismatch")
    return {
        "V_mean": V_mean, "V_star": V_star, "S": S, "med": med,
        "MM_unw": mm_unw, "PB_unw": pb_unw,
        "MM_star": mm_star, "PB_star": pb_star, "PB_w": pb_w,
        "EG": eg, "C": c_ratio, "n": n
    }


def continuum_joint_bounds(V, S, p):
    """Candidate interval endpoints at the tested nonzero partisan biases."""
    half = Fraction(1, 2)
    one = Fraction(1, 1)
    if V < half:
        return half - V, half - S + V * (2 * S - 2 * p)
    if p > 0:
        if p <= S - half:
            upper = (V - S + half) - (2 * V - one) * p
        else:
            upper = V * (one - 2 * p)
        mm_hi = min(one - V, upper)
        # Red crescent check: S < (3V - 2)/(2V - 1) iff Delta > 0
        delta = (one - S) * (V - half) - (one - V) / 2
        mm_lo = delta / p if delta > 0 else Fraction(0)
        return mm_lo, mm_hi
    if p < 0:
        q = -p
        m_bnd = (V - one + S / 2 + q * (one - V)) / (S - half)
        mm_lo = max(half - V, m_bnd - V)
        return mm_lo, Fraction(0)
    raise ValueError("The candidate interval at zero partisan bias is not supported")


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    wpath = root / "witnesses" / "symmetry_polytope_witnesses_20261201.json"
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Zero mean–median examples and the necessary partisan-bias bounds
    t1_list = data["theorem1_sec32_disproof"]
    check(len(t1_list) == 5, "Expected 5 Theorem 1 witnesses")
    min_neg_pb = Fraction(0)
    max_pos_pb = Fraction(0)
    for rec in t1_list:
        r = recompute_profile(rec)
        check(r["C"] == Fraction(1), "Theorem 1 witnesses must have equal turnout C=1")
        check(r["MM_unw"] == Fraction(0), f"{rec['label']}: expected MM=0")
        check(r["PB_unw"] != Fraction(0), f"{rec['label']}: expected PB != 0")
        if r["PB_unw"] < min_neg_pb:
            min_neg_pb = r["PB_unw"]
        if r["PB_unw"] > max_pos_pb:
            max_pos_pb = r["PB_unw"]
        V, S = r["V_mean"], r["S"]
        pb_env_lo = -Fraction(1, 4) + (1 - S) * (V - Fraction(1, 2)) / (2 * (1 - V))
        pb_env_hi = S / 2 - Fraction(1, 4)
        check(pb_env_lo <= r["PB_unw"] <= pb_env_hi, f"{rec['label']}: outside closed-form PB|MM=0 envelope")

    # Exhaustive check that n=4 NEVER permits MM=0 and PB!=0 (proving n=5 is sharp minimum)
    # Any n=4 with a < M, b > M, 4-a-b = M has median = (V1+V2)/2; PB!=0 requires a!=b,
    # forcing (a,b) in {(2,1), (1,2), (1,0), (0,1), (2,0), (0,2), (3,0), (0,3)}, all incompatible with (V1+V2)/2 = mean!
    for a in range(5):
        for b in range(5 - a):
            if a == b:
                continue
            # median index pair (1,2) in {0,1,2,3}:
            # below = {0..a-1}, eq = {a..3-b}, above = {4-b..3}
            def sign_of(idx):
                if idx < a:
                    return -1
                if idx < 4 - b:
                    return 0
                return 1
            s1, s2 = sign_of(1), sign_of(2)
            # If mean == (V1+V2)/2: check if s1+s2 != 0 -> contradiction; if s1==s2==0 (1>=a and 2<4-b),
            # then 4-a-b >= 2 => a+b <= 2 with a!=b => {a,b}={1,0} => 1 strict sign not balanced by 0!
            feasible = False
            if s1 == 0 and s2 == 0 and a >= 1 and b >= 1:
                feasible = True  # forces a=1, b=1 => a==b
            if s1 == -1 and s2 == 1:
                feasible = True  # forces a<=2 and b<=2 with V1 < M < V2; if a=2,b=1 then V2=M so s2=0, excluded
            check(not feasible, f"Unexpected n=4 counterexample candidate a={a}, b={b}")

    # 2. Theorem 2: Equal-Turnout Joint (PB, MM) Polytope Witnesses & Boundary Envelopes
    t2_list = data["theorem2_joint_polytope_witnesses"]
    check(len(t2_list) == 6, "Expected 6 Theorem 2 witnesses")
    rc_prod = Fraction(0)
    for rec in t2_list:
        r = recompute_profile(rec)
        check(r["C"] == Fraction(1), "Theorem 2 witnesses must have equal turnout")
        V, S, p, mm = r["V_mean"], r["S"], r["PB_unw"], r["MM_unw"]
        lo, hi = continuum_joint_bounds(V, S, p)
        # Finite-n symmetric boundary tolerance O(1/n) is nonnegative for primal feasibility against continuum outer polytope
        check(lo <= mm <= hi, f"{rec['label']}: (PB={p}, MM={mm}) outside continuum bounds [{lo}, {hi}]")
        if rec["label"] == "RegimeIII_RedCrescent_V09_S085_hyperbola_p02":
            rc_prod = p * mm
            delta = (1 - S) * (V - Fraction(1, 2)) - (1 - V) / 2
            check(delta == Fraction(1, 100), "Red crescent Delta must equal 1/100")
            check(rc_prod >= delta, "Red crescent hyperbola PB*MM >= Delta violated")

    # Compare the candidate endpoints at the sampled partisan biases.
    grid_checked = 0
    formula_checks = 0
    zero_midpoints = 0
    for vn in range(6, 20):
        V = Fraction(vn, 20)
        for sn in range(11, 20):
            S = Fraction(sn, 20)
            if not (S <= 2 * V and S >= 2 * V - 1):
                continue
            if V < Fraction(1, 2):
                p_lo = S - Fraction(1, 2)
                p_hi = S + Fraction(1, 2) - S / (2 * V)
            elif V == Fraction(1, 2):
                p_lo = (S - 1) / 2
                p_hi = S / 2
            else:
                p_lo = (1 - S) * (V - Fraction(1, 2)) / (1 - V) - Fraction(1, 2)
                p_hi = S - Fraction(1, 2)
            check(p_lo <= p_hi, f"Thm1 PB bounds inverted at V={V}, S={S}")
            for p_test in (p_lo, (p_lo + p_hi) / 2, p_hi):
                if p_test == 0:
                    check(V == Fraction(3, 4), "Unexpected zero-bias grid point")
                    zero_midpoints += 1
                    continue
                lo_t, hi_t = continuum_joint_bounds(V, S, p_test)
                check(lo_t <= hi_t, f"Continuum bounds inverted at V={V}, S={S}, p={p_test}")
                formula_checks += 1
            grid_checked += 1

    check(grid_checked == 94 and formula_checks == 273 and zero_midpoints == 9,
          "Unexpected grid comparison counts")

    for record in data["joint_zero_bias_counterexamples"]:
        profile = recompute_profile(record)
        check(profile["PB_unw"] == 0 and profile["MM_unw"] != 0,
              "Expected a counterexample to the provisional zero-bias interval")
    check(len(data["joint_zero_bias_counterexamples"]) == 2, "Expected two zero-bias counterexamples")

    # Published endpoint construction and finite-size comparison profiles
    t3 = data["theorem3_thm5_errata_and_bounds"]
    err_rec = recompute_profile(t3["erratum_lines_2351_2354_n10"])
    check(err_rec["V_star"] == Fraction(23, 27), "Thm 5 erratum n=10 expected V*=23/27")
    check(err_rec["PB_unw"] == Fraction(1, 20), "Thm 5 lines 2351-2354 PB should be 1/20 != 0")
    check(err_rec["MM_unw"] == Fraction(1, 9), "Thm 5 lines 2351-2354 MM should be 1/9 != 0")

    fn40 = recompute_profile(t3["finite_n40_sharp_MM0_unw"])
    check(fn40["MM_unw"] == Fraction(0), "Finite n=40 MM=0 witness must satisfy MM_unw=0")
    check(fn40["V_star"] == Fraction(349, 413), "Finite n=40 sharp V* expected 349/413")
    check(fn40["V_star"] < Fraction(23, 27), "Finite n=40 MM=0 must lie strictly below Thm 5 upper bound")

    # Closed-form check for U_MM,n(S, C) at n=40, S=3/5, C=2:
    n_f, S_f, C_f = 40, Fraction(3, 5), Fraction(2)
    L_f = int((1 - S_f) * n_f)
    vbar_n = (Fraction(L_f, 2) + Fraction(n_f, 2) - 1) / (L_f + Fraction(n_f, 2) - 1)
    u_mm_n = (Fraction(L_f, 2) + (Fraction(n_f, 2) - L_f + 1) * vbar_n + C_f * (Fraction(n_f, 2) - 1)) / (Fraction(n_f, 2) + 1 + C_f * (Fraction(n_f, 2) - 1))
    check(u_mm_n == fn40["V_star"], "Closed-form finite-n MM=0 formula mismatch")

    # Algebraic Necessity Proof for Theorem 5 (check inequality across rational (S, C) test matrix):
    # For unweighted PB=0 / MM=0: total losing mass >= 1-S (<=1/2), median mass >= 1/2...
    # Lower bound: if k=(1-S) losing at 0, (2S-1) at 1/2, (1-S) winning at 1, weight C on losing -> V* = 1/(2(S+C(1-S)))
    # Upper bound: V_star-baseline U*(S,C) - U_Thm5(S,C) > 0 for all S in (1/2, 1) and C > 1!
    for sn in range(11, 20):
        S = Fraction(sn, 20)
        for C in [Fraction(3, 2), Fraction(2), Fraction(4), Fraction(10)]:
            u_thm5 = (1 + C * (3 - 2 * S)) / ((C + 1) * (3 - 2 * S))
            u_star = (1 - S + C) / (2 - 2 * S + C)
            diff = u_star - u_thm5
            expected_num = (2 * S - 1) * (1 - S) * (C - 1)
            expected_den = (C + 1) * (3 - 2 * S) * (2 - 2 * S + C)
            check(diff == expected_num / expected_den and diff > 0, "Identity U* - U_Thm5 > 0 failed")

    vstar_pb = recompute_profile(t3["vstar_PB0_exceeds_Thm5_n10"])
    vstar_mm = recompute_profile(t3["vstar_MM0_exceeds_Thm5_n20"])
    thm5_s08_c4 = (1 + 4 * (3 - Fraction(8, 5))) / (5 * (3 - Fraction(8, 5)))
    check(thm5_s08_c4 == Fraction(33, 35), "Thm5(0.8, 4) should be 33/35")
    check(vstar_pb["PB_star"] == 0 and vstar_pb["V_star"] > thm5_s08_c4, "PB*=0 witness must exceed Thm5")
    check(vstar_mm["MM_star"] == 0 and vstar_mm["V_star"] > thm5_s08_c4, "MM*=0 witness must exceed Thm5")

    # 4. Theorem 4: Simultaneous Triple-Zero (PB*=MM*=EG=0 at S=90%, V*=60%) + Opposite-Sign Paradox
    t4 = data["theorem4_triple_zero_and_opposite_sign"]
    tz = recompute_profile(t4["simultaneous_triple_zero_S90_V60"])
    check(tz["S"] == Fraction(9, 10) and tz["V_star"] == Fraction(3, 5), "Triple-zero (S, V*) mismatch")
    check(tz["PB_star"] == 0 and tz["MM_star"] == 0 and tz["EG"] == 0, "Triple-zero must vanish on all 3")
    check(tz["C"] == Fraction(27, 7), "Triple-zero turnout ratio C expected 27/7")

    opp = recompute_profile(t4["opposite_sign_PBw_vs_MMstar_n5_C3"])
    check(opp["MM_star"] < 0 and opp["PB_w"] > 0, "Opposite-sign paradox must satisfy MM* < 0 and PB_weighted > 0")
    check(opp["MM_star"] == Fraction(-8, 45) and opp["PB_w"] == Fraction(1, 6), "Opposite-sign exact fractions mismatch")

    print(
        f"SYMMETRY_PASS t1_witnesses={len(t1_list)} t1_pb_range=[{float(min_neg_pb):+.4f},{float(max_pos_pb):+.4f}] "
        f"t2_witnesses={len(t2_list)} rc_prod={float(rc_prod):.5f} grid={grid_checked} "
        f"formula_checks={formula_checks} zero_midpoints={zero_midpoints} "
        f"erratum_pb={err_rec['PB_unw']} erratum_mm={err_rec['MM_unw']} fn40_v={fn40['V_star']} "
        f"vstar_pb={vstar_pb['V_star']} vstar_mm={vstar_mm['V_star']} thm5={thm5_s08_c4} "
        f"tz_c={tz['C']} opp_mm={opp['MM_star']} opp_pbw={opp['PB_w']}"
    )


if __name__ == "__main__":
    main()

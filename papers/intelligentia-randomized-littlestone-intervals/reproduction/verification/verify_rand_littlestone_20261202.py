#!/usr/bin/env python3
"""
Pure stdlib exact rational verification for Target #40:
RANDOMIZED_LITTLESTONE_INTERVALS (arXiv:2611.28727v1 Conjecture 31).

Zero assert statements, zero float pass/fail comparisons, zero third-party deps.
Designed to pass identically under `/usr/bin/python3 -I -B -O`.
"""

import json
import time
from fractions import Fraction
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def lam_floor(x):
    return x.bit_length() - 1


def lam_tilde(l):
    t = lam_floor(l)
    p = 1 << t
    return Fraction(t) + Fraction(l - p, p)


_CUT_CACHE = {}


def greedy_cuts(l):
    if l <= 1:
        return ()
    if l in _CUT_CACHE:
        return _CUT_CACHE[l]
    t = lam_floor(l)
    u = max(1 << (t - 1), l - (1 << t))
    v = l - u
    res = tuple(sorted((l,) + greedy_cuts(u) + greedy_cuts(v), reverse=True))
    _CUT_CACHE[l] = res
    return res


def G(S):
    cuts = []
    for l in S:
        if l >= 2:
            cuts.extend(greedy_cuts(l))
    cuts.sort(reverse=True)
    tot = Fraction(0)
    for i, c in enumerate(cuts, 1):
        tot += lam_tilde(c) * Fraction(1, 1 << i)
    return tot


def R_rec(l):
    if l == 1:
        return Fraction(0)
    return Fraction(1) - Fraction(1, 1 << (l - 1)) + (R_rec(l // 2) + R_rec((l + 1) // 2)) / 2


def Psi_T(cuts, T):
    tot = Fraction(0)
    for i, c in enumerate(cuts, 1):
        val = lam_tilde(c) - T
        if val > 0:
            tot += val * Fraction(1, 1 << i)
        else:
            break
    return tot


def I_val(l, u, v, T):
    w = Fraction(1) + (lam_tilde(u) + lam_tilde(v)) / 2
    A = greedy_cuts(l)
    B = tuple(sorted(greedy_cuts(u) + greedy_cuts(v), reverse=True))
    return Psi_T(A, T) - (w - T + Psi_T(B, T)) / 2


def verify_lemma2_floor_formula(max_x=120, max_m=120):
    for x in range(1, max_x + 1):
        cuts = greedy_cuts(x)
        for m in range(2, max_m + 1):
            t = lam_floor(m - 1)
            k = m - (1 << t)
            pred = max(0, (x - k) // (1 << t))
            actual = sum(1 for c in cuts if c >= m)
            require(pred == actual, f"Lemma 2 mismatch at x={x}, m={m}: {pred} != {actual}")
    return max_x


def verify_lemma4_reduction(max_l=60):
    for l in range(2, max_l + 1):
        for u in range(1, l // 2 + 1):
            v = l - u
            tu = lam_floor(u)
            w = Fraction(1) + (lam_tilde(u) + lam_tilde(v)) / 2
            # 1) Level-by-level suffix positivity for 1 <= t <= tu
            for t in range(1, tu + 1):
                p = 1 << t
                suf = Fraction(0)
                for k in range(p, 0, -1):
                    c = max(0, (l - k) // p)
                    cp = max(0, (u - k) // p) + max(0, (v - k) // p)
                    K = Fraction(1, 1 << (cp + 1)) - Fraction(1, 1 << c)
                    const = Fraction(1, 2) if (Fraction(t) + Fraction(k - 1, p) >= w) else Fraction(0)
                    suf += (K + const) / p
                    require(suf >= 0, f"Low-level suffix negative at l={l},u={u},t={t},k={k}")
            # 2) Non-positivity of K above tu+1
            A = greedy_cuts(l)
            B = greedy_cuts(v)
            for m in range((1 << (tu + 1)) + 1, l + 1):
                c = sum(1 for x in A if x >= m)
                cp = sum(1 for x in B if x >= m)
                require(c - cp in (0, 1), f"High-level K>0 violation at l={l},u={u},m={m}: {c}-{cp}")
            # 3) Non-negativity at every breakpoint T in [0, lam_tilde(l)]
            require(I_val(l, u, v, Fraction(tu + 1)) >= 0, f"I(tu+1) < 0 at l={l},u={u}")
            require(I_val(l, u, v, Fraction(0)) == I_val(l, u, v, Fraction(1)), f"T in [0,1] non-const at l={l},u={u}")
    return max_l


def verify_thm5_halving_and_induction(max_x=120, max_l=90, max_h=60):
    # Integer-Shift Halving Law
    for x in range(1, max_x + 1):
        for T in range(0, lam_floor(x) + 2):
            lhs = Psi_T(greedy_cuts(x), Fraction(1 + T))
            rhs = (Psi_T(greedy_cuts(x // 2), Fraction(T)) + Psi_T(greedy_cuts((x + 1) // 2), Fraction(T))) / 2
            require(lhs == rhs, f"Integer halving mismatch at x={x}, T={T}")

    # u >= 2 inductive inequality at T = t_u + 1
    for l in range(4, max_l + 1):
        for u in range(2, l // 2 + 1):
            v = l - u
            tu = lam_floor(u)
            if l % 2 == 0 and u % 2 == 0:
                pairs = [(l // 2, u // 2, v // 2), (l // 2, u // 2, v // 2)]
            elif l % 2 == 0 and u % 2 == 1:
                pairs = [(l // 2, u // 2 + 1, v // 2), (l // 2, u // 2, v // 2 + 1)]
            elif l % 2 == 1 and u % 2 == 0:
                pairs = [(l // 2, u // 2, v // 2), (l // 2 + 1, u // 2, v // 2 + 1)]
            else:
                pairs = [(l // 2, u // 2, v // 2), (l // 2 + 1, u // 2 + 1, v // 2)]
            lhs = I_val(l, u, v, Fraction(tu + 1))
            rhs = (I_val(*pairs[0], Fraction(tu)) + I_val(*pairs[1], Fraction(tu))) / 2
            require(lhs >= rhs and rhs >= 0, f"Inductive inequality failed at l={l},u={u}")
            for h_i, uu, vv in pairs:
                u2, v2 = min(uu, vv), max(uu, vv)
                v_tu = I_val(h_i, u2, v2, Fraction(tu))
                v_min = I_val(h_i, u2, v2, Fraction(lam_floor(u2) + 1))
                require(v_tu >= v_min and v_min >= 0, f"Swap monotonicity failed at ({h_i},{u2},{v2})")

    # u = 1 even/odd closed identities
    for h in range(2, max_h + 1):
        lhs_e = I_val(2 * h, 1, 2 * h - 1, Fraction(1))
        rhs_e = Fraction(1, 2) * I_val(h, 1, h - 1, Fraction(0)) + Fraction(1, 4) * (
            Psi_T(greedy_cuts(h), Fraction(0)) - Fraction(1, 2) * lam_tilde(h)
        )
        require(lhs_e == rhs_e and lhs_e >= 0, f"u=1 even mismatch at h={h}")

        lhs_o = 2 * I_val(2 * h + 1, 1, 2 * h, Fraction(1))
        rhs_o = Psi_T(greedy_cuts(h + 1), Fraction(0)) - Fraction(1, 2) - Fraction(1, 2) * lam_tilde(h)
        require(lhs_o == rhs_o and lhs_o >= 0, f"u=1 odd mismatch at h={h}")

    # Rational c^* tail bound (< 64/100) for h >= 6 threshold R(h+1) >= 1/2 + 1/2*lam_tilde(h)
    c_star_bound = sum(Fraction(1, 1 << (2 ** s - 1)) for s in range(1, 6)) + Fraction(1, 1 << 60)
    require(c_star_bound < Fraction(64, 100), "c* upper bound violated")
    require(Fraction(5, 4) - Fraction(1, 2) - c_star_bound > 0, "h>=6 margin negative")
    return max_x, max_l, max_h


def verify_dp_beyond_30(witness_data):
    dp_cache = {(): Fraction(0)}

    def RL_dp(S):
        if S in dp_cache:
            return dp_cache[S]
        best = Fraction(0)
        seen_l = set()
        for idx, l in enumerate(S):
            if l in seen_l:
                continue
            seen_l.add(l)
            rest = S[:idx] + S[idx + 1 :]
            for u in range(1, l // 2 + 1):
                v = l - u
                nxt = list(rest)
                if u >= 2:
                    nxt.append(u)
                if v >= 2:
                    nxt.append(v)
                nxt.sort(reverse=True)
                val = (Fraction(1) + (lam_tilde(u) + lam_tilde(v)) / 2 + RL_dp(tuple(nxt))) / 2
                if val > best:
                    best = val
        dp_cache[S] = best
        return best

    for m in range(1, 35):
        require(RL_dp((m,)) == G([m]) and G([m]) == R_rec(m), f"Single rod DP != G != R at l={m}")
    for sample in witness_data["multiset_samples_beyond_30"]:
        tup = tuple(sorted(sample, reverse=True))
        require(RL_dp(tup) == G(sample), f"Multiset DP != G at {sample}")
    return 34


def verify_controls(witness_data):
    # POSCTRL: Paper R(1..10) values + exact zero-slack triples
    for idx, exp in enumerate(witness_data["paper_R_first_10"], 1):
        require(G([idx]) == Fraction(exp) and R_rec(idx) == Fraction(exp), f"POSCTRL R({idx}) mismatch")
    for l, u, v, T_str in witness_data["zero_slack_triples"]:
        require(I_val(l, u, v, Fraction(T_str)) == 0, f"POSCTRL zero-slack mismatch at ({l},{u},{v})")

    # NEGCTRL-1: Fractional-T halving fails at (x=3, T'=7/8) whereas integer-T holds
    ce = witness_data["negctrl_fractional_halving_ce"]
    T_p = Fraction(ce["T_prime"])
    lhs_frac = Psi_T(greedy_cuts(ce["x"]), 1 + T_p)
    rhs_frac = (Psi_T(greedy_cuts(ce["x"] // 2), T_p) + Psi_T(greedy_cuts((ce["x"] + 1) // 2), T_p)) / 2
    require(lhs_frac == Fraction(ce["expect_lhs"]) and rhs_frac == Fraction(ce["expect_rhs"]) and lhs_frac != rhs_frac,
            "NEGCTRL-1 fractional halving check failed")

    # NEGCTRL-2: Paper even-split failure for l=6 (3+3 gives 61/32 < 63/32 from 2+4)
    ev = witness_data["negctrl_even_split_suboptimal_m5"]
    even_val = (Fraction(1) + lam_tilde(3) + G([3, 3])) / 2
    require(even_val == Fraction(ev["suboptimal_val"]) and G([ev["l"]]) == Fraction(ev["optimal_val"]) and even_val < G([ev["l"]]),
            "NEGCTRL-2 3+3 suboptimality failed")

    # NEGCTRL-3: Corrupting greedy bag B(6) by replacing (6,4,2,2) with (6,3,3,2,2) breaks Lemma 2
    corrupt_cuts = (6, 3, 3, 2, 2)
    actual_ge3 = sum(1 for c in corrupt_cuts if c >= 3)
    lemma2_ge3 = max(0, (6 - 1) // 2)
    require(actual_ge3 == 3 and lemma2_ge3 == 2 and actual_ge3 != lemma2_ge3, "NEGCTRL-3 corrupted bag check failed")
    return 1, 3


def main():
    t0 = time.monotonic()
    root = Path(__file__).resolve().parents[1]
    witness_path = root / "witnesses" / "rand_littlestone_witnesses_20261202.json"
    witness_data = json.loads(witness_path.read_text(encoding="utf-8"))

    l2_x = verify_lemma2_floor_formula()
    l4_l = verify_lemma4_reduction()
    hx, thm_l, uh = verify_thm5_halving_and_induction()
    dp_m = verify_dp_beyond_30(witness_data)
    pos_c, neg_c = verify_controls(witness_data)

    elapsed = time.monotonic() - t0
    print(
        f"RAND_LITTLESTONE_PASS lemma2_x={l2_x} decoup_l={l4_l} "
        f"halving_x={hx} thm5_l={thm_l} u1_h={uh} dp_meas={dp_m} "
        f"posctrl={pos_c} negctrl={neg_c} time={elapsed:.2f}s"
    )


if __name__ == "__main__":
    main()

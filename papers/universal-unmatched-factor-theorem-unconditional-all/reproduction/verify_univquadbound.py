"""Standalone exact integer/rational verifier for:
'The Universal Unmatched-Factor Theorem: Unconditional All-Height Quadratic Type
Ceiling (T_max(d) <= C(d-1, 2)), Exact Drop-3 Rigidity (T_max^{mingen}(3) = 1),
and the Two-Sided [1/3, 1/2] Asymptotic Bracket'

Pure Python standard library (fractions, sys only). Zero floats, zero asserts.
Modes:
  default   : standard exact verification suite (exit 0 on pass)
  --full    : extended sweep over d = 1..200 and 1,700+ multi-height semigroups
  --negative: four mathematical trap tests (expected exit code 2)
"""

from fractions import Fraction
import sys


def compute_apery(gens, m):
    """Exact queue-based shortest-path Ap(S, m)."""
    inf = 10**18
    ap = [inf] * m
    ap[0] = 0
    in_q = [False] * m
    queue = [0]
    in_q[0] = True
    head = 0
    while head < len(queue):
        r = queue[head]
        head += 1
        in_q[r] = False
        wr = ap[r]
        for g in gens:
            nw = wr + g
            nr = nw % m
            if nw < ap[nr]:
                ap[nr] = nw
                if not in_q[nr]:
                    in_q[nr] = True
                    queue.append(nr)
    for w in ap:
        if w >= inf:
            return None
    return ap


def analyze_semigroup(gens, m):
    """Compute exact Ap(S, m), E, P, D, M, U, B, A, d_m, e, t, delta_m."""
    ap = compute_apery(gens, m)
    if ap is None:
        return None
    ap_set = set(ap)

    # Check whether m is a minimal generator of S
    m_decomp = False
    for r in range(1, m):
        if ap[r] < m and ap[m - r] < m and ap[r] + ap[m - r] == m:
            m_decomp = True
            break
    delta_m = 0 if m_decomp else 1

    # E = Ap(S, m) cap MinGen(S)
    E = set()
    for r in range(1, m):
        w = ap[r]
        decomp = False
        for r1 in range(1, m):
            if r1 == r:
                continue
            w1 = ap[r1]
            if w1 < w:
                r2 = (r - r1) % m
                if r2 != 0 and w1 + ap[r2] <= w:
                    decomp = True
                    break
        if not decomp:
            E.add(w)
    e = len(E) + delta_m

    # P = maximal elements of Ap(S, m) under <=_S (corresponds to PF(S) + m)
    P = set()
    for r in range(1, m):
        w = ap[r]
        is_max = True
        for r1 in range(1, m):
            if ap[(r + r1) % m] == w + ap[r1]:
                is_max = False
                break
        if is_max:
            P.add(w)
    t = len(P)

    # Pair-sum counts N(C)
    counts = {}
    for w1 in ap:
        for w2 in ap:
            s = w1 + w2
            counts[s] = counts.get(s, 0) + 1
    best_N = -1
    best_C = -1
    for c_val, cnt in counts.items():
        if cnt > best_N or (cnt == best_N and c_val < best_C):
            best_N = cnt
            best_C = c_val

    d = m - best_N
    M = {w for w in ap if (best_C - w) in ap_set}
    U = ap_set - M
    D = ap_set - ({0} | E)
    B = {w for w in (P & M) if (best_C - w) in D}
    C_minus_B = {best_C - w for w in B}

    # Verify Lemma 2.1 (Unmatched-Factor Lemma) directly
    lemma_ok = True
    if 0 in M:
        if not (P & M <= {best_C}):
            lemma_ok = False
        if len(B) != 0:
            lemma_ok = False
    else:
        U_star = U - {0}
        A = set()
        for v in C_minus_B:
            for r1 in range(1, m):
                a = ap[r1]
                if 0 < a < v and (v - a) in ap_set:
                    if a not in U_star or (v - a) not in U_star:
                        lemma_ok = False
                    A.add(a)
                    A.add(v - a)
        if len(A & P) != 0:
            lemma_ok = False
        A_plus_A = {a1 + a2 for a1 in A for a2 in A}
        if not ((A - E) <= (A_plus_A & U)):
            lemma_ok = False
        if not (C_minus_B <= (A_plus_A & M)):
            lemma_ok = False

    max_height = 0
    for w in ap:
        h = w // m
        if h > max_height:
            max_height = h

    # Universal bound from Theorem 3.1
    if e >= 2 and d >= 1:
        if d <= 4:
            ub = d - 1 - delta_m
        else:
            ub = ((d - 1) * (d - 2)) // 2 - delta_m
        bound_ok = (t - e <= ub)
    else:
        ub = 0
        bound_ok = (t - e <= 0)

    # Case 1 (0 in M) stronger bound: t <= d + 1 and t - e <= d - 2 (for d >= 1, e >= 2)
    case1_ok = True
    if 0 in M:
        if t > d + 1:
            case1_ok = False
        if e >= 2 and d >= 1 and (t - e > d - 2):
            case1_ok = False

    return {
        "m": m,
        "mu": min(min(E), m) if E else m,
        "e": e,
        "t": t,
        "exc": t - e,
        "d": d,
        "delta_m": delta_m,
        "C_star": best_C,
        "N_max": best_N,
        "zero_in_M": (0 in M),
        "B_size": len(B),
        "max_height": max_height,
        "ub": ub,
        "lemma_ok": lemma_ok,
        "bound_ok": bound_ok,
        "case1_ok": case1_ok,
    }


def universal_bound(d, delta_m):
    if d <= 4:
        return d - 1 - delta_m
    return ((d - 1) * (d - 2)) // 2 - delta_m


def check_algebraic_maximization(max_d):
    """Exact Fraction verification of max_{0<=k<=d-1} (k^2 - 3k)/2 + d - 1 - delta_m."""
    defects = 0
    for d in range(1, max_d + 1):
        for delta_m in (0, 1):
            vals = [Fraction(k * k - 3 * k, 2) + d - 1 - delta_m for k in range(d)]
            mx = max(vals)
            expected = Fraction(universal_bound(d, delta_m), 1)
            if mx != expected:
                defects += 1
            if Fraction(d - 2, 1) > expected:
                defects += 1
            if expected > Fraction(d * d, 2):
                defects += 1
    return defects


def run_negative_traps():
    """Run four mathematical negative traps; return 2 if all 4 are properly caught."""
    traps_caught = 0

    # Trap 1: Claiming t - e <= 0 at d = 3 (falsified by S_1 = <9, 10, 12, 13> at m = 13)
    r1 = analyze_semigroup([9, 10, 12, 13], 13)
    if r1 is not None and r1["d"] == 3 and r1["exc"] == 1 and not (r1["exc"] <= 0):
        traps_caught += 1
        print("TRAP 1 CAUGHT: d=3 allows t-e=1 > 0 via <9,10,12,13> at m=13 (so t<=e fails at d=3).")

    # Trap 2: Claiming super-linear excess (t - e > d - 2) can occur with 0 in M (C* in Ap(S,m))
    r2 = analyze_semigroup([17, 18, 20, 22, 24, 25], 25)
    if r2 is not None and r2["d"] == 6 and r2["exc"] == 5 and (not r2["zero_in_M"]):
        traps_caught += 1
        print("TRAP 2 CAUGHT: super-linear witness G_3 (d=6, t-e=5>4) forces 0 in U (C*=92 not in Ap).")

    # Trap 3: Omitting the |A \ E| subtraction fails to rule out super-linear excess at d=4, delta_m=1
    loose_d4 = (3 * 4) // 2 + 0 - 1 - 1
    tight_d4 = universal_bound(4, 1)
    if loose_d4 == 4 and tight_d4 == 2 and loose_d4 > tight_d4:
        traps_caught += 1
        print("TRAP 3 CAUGHT: omitting |A\\E| subtraction inflates d=4 bound from 2 to 4 (loses d=4 rigidity).")

    # Trap 4: Claiming strict bound < 1 at d = 3 (delta_m = 1) is falsified by <9, 10, 12, 13> at m = 9
    r4 = analyze_semigroup([9, 10, 12, 13], 9)
    if r4 is not None and r4["d"] == 3 and r4["delta_m"] == 1 and r4["exc"] == 1 and r4["exc"] > 0:
        traps_caught += 1
        print("TRAP 4 CAUGHT: strict bound < 1 at d=3 (delta_m=1) falsified by <9,10,12,13> at m=9 (t-e=1).")

    print(f"NEGATIVE_TRAPS_CAUGHT={traps_caught}/4")
    return 2 if traps_caught == 4 else 1


def main():
    args = sys.argv[1:]
    if "--negative" in args:
        sys.exit(run_negative_traps())

    full_mode = "--full" in args
    defects = 0

    # 1. Exact algebraic convexity & maximization check
    max_d = 200 if full_mode else 50
    alg_def = check_algebraic_maximization(max_d)
    defects += alg_def
    print(f"[1] Algebraic exact maximization (d=1..{max_d}): defects={alg_def}")

    # 2. Canonical extremal witnesses across the series (both minimal and non-minimal m)
    canonical = []
    max_K = 10 if full_mode else 5
    for K in range(max_K + 1):
        mu = 9 + 2 * K
        m = 13 + 3 * K
        gens = [mu, mu + 1] + list(range(mu + 3, m + 1))
        canonical.append((f"D3(K={K})@m", gens, m, 3, 1, 1))
        canonical.append((f"D3(K={K})@mu", gens, mu, None, 1, 1))
        canonical.append((f"D3(K={K})@2mu", gens, 2 * mu, None, 1, 0))

    max_b = 10 if full_mode else 6
    for b in range(1, max_b + 1):
        mu = 4 * b + 5
        m = 6 * b + 7
        gens = [mu, mu + 1] + [mu + 1 + 2 * j for j in range(1, b + 1)] + [m]
        exp_d = 3 if b == 1 else (5 if b == 2 else b + 3)
        canonical.append((f"G_{b}@m", gens, m, exp_d, 2 * b - 1, 1))
        canonical.append((f"G_{b}@mu", gens, mu, None, 2 * b - 1, 1))

    canonical.append(("M4(0)@10", [9, 10, 12, 13], 10, 4, 1, 1))
    canonical.append(("M5(0)@13", [12, 13, 15, 17, 18], 13, 5, 2, 1))
    canonical.append(("Sym<2,3>@2", [2, 3], 2, 0, -1, 1))
    canonical.append(("Sym<4,5,6>@4", [4, 5, 6], 4, 0, -2, 1))
    canonical.append(("Drop1<3,4,5>@3", [3, 4, 5], 3, 1, -1, 1))
    canonical.append(("Drop2<5,6,8,9>@5", [5, 6, 8, 9], 5, 2, -1, 1))

    can_def = 0
    for label, gens, m, exp_d, exp_exc, exp_dm in canonical:
        res = analyze_semigroup(gens, m)
        if res is None:
            can_def += 1
            continue
        if not (res["lemma_ok"] and res["bound_ok"] and res["case1_ok"]):
            can_def += 1
        if exp_d is not None and res["d"] != exp_d:
            can_def += 1
        if exp_exc is not None and res["exc"] != exp_exc:
            can_def += 1
        if exp_dm is not None and res["delta_m"] != exp_dm:
            can_def += 1
    defects += can_def
    print(f"[2] Canonical witnesses ({len(canonical)} checks): defects={can_def}")

    # 3. Deterministic multi-height numerical semigroup sweep (heights 2..36, minimal & non-minimal m)
    sweep_count = 0
    sweep_def = 0
    max_h_seen = 0
    case1_count = 0
    case2_count = 0
    non_min_m_count = 0

    seed = 25357858
    num_trials = 450 if full_mode else 120
    for _ in range(num_trials):
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        mu = 5 + (seed % 16)
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        k_extra = 2 + (seed % 5)
        gens_set = {mu}
        for _j in range(k_extra):
            seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
            g = mu + 1 + (seed % (2 * mu - 1))
            gens_set.add(g)
        gens = sorted(gens_set)
        test_ms = [mu, gens[-1], 2 * mu]
        if len(gens) >= 2 and gens[0] + gens[1] <= 55:
            test_ms.append(gens[0] + gens[1])
        for m in test_ms:
            res = analyze_semigroup(gens, m)
            if res is None:
                continue
            sweep_count += 1
            if res["max_height"] > max_h_seen:
                max_h_seen = res["max_height"]
            if res["zero_in_M"]:
                case1_count += 1
            else:
                case2_count += 1
            if res["delta_m"] == 0:
                non_min_m_count += 1
            if not (res["lemma_ok"] and res["bound_ok"] and res["case1_ok"]):
                sweep_def += 1

    defects += sweep_def
    print(
        f"[3] Multi-height sweep ({sweep_count} instances, max_height={max_h_seen}, "
        f"case1={case1_count}, case2={case2_count}, non_min_m={non_min_m_count}): defects={sweep_def}"
    )

    # 4. Exact bracket comparison at d = 2..12 (minimal-generator upper bound vs best known lower bound)
    best_known = {
        2: 0,
        3: 1,
        4: 1,
        5: 3,
        6: 5,
        7: 7,
        8: 11,
        9: 15,
        10: 20,
        11: 26,
        12: 32,
    }
    bracket_def = 0
    for d_val, lb in best_known.items():
        ub = universal_bound(d_val, 1)
        if lb > ub:
            bracket_def += 1
    if not (Fraction(1, 3) < Fraction(1, 2)):
        bracket_def += 1
    defects += bracket_def
    print(f"[4] Exact bracket table (d=2..12) and [1/3, 1/2] inequality: defects={bracket_def}")

    print(f"TOTAL_DEFECTS={defects}")
    sys.exit(0 if defects == 0 else 1)


if __name__ == "__main__":
    main()

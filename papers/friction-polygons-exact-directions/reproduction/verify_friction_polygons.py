from fractions import Fraction
import sys

def compositions(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for head in range(1, total - parts + 2):
            for tail in compositions(total - head, parts - 1):
                yield (head,) + tail

def ceil_frac(x):
    return -(-x.numerator // x.denominator)

def optimal_gap_bruteforce(gaps, budget):
    best = None
    for alloc in compositions(budget, len(gaps)):
        worst = max(g / n for g, n in zip(gaps, alloc))
        if best is None or worst < best:
            best = worst
    return best

def optimal_gap_ceiling(gaps, budget):
    k = len(gaps)
    candidates = sorted({g / j for g in gaps for j in range(1, budget - k + 2)})
    for t in candidates:
        if sum(ceil_frac(g / t) for g in gaps) <= budget:
            return t
    return None

def optimal_alloc_adams(gaps, budget, t_star):
    alloc = [ceil_frac(g / t_star) for g in gaps]
    # Note: sum(alloc) <= budget; remaining edges may be added arbitrarily
    return alloc

def main():
    neg_mode = "--negative" in sys.argv[1:]
    passed = 0
    failed = 0

    def record(label, ok, detail):
        nonlocal passed, failed
        if ok:
            passed += 1
            print(f"[PASS] {label}: {detail}")
        else:
            failed += 1
            print(f"[FAIL] {label}: {detail}")

    # 1. Exhaustive allocation vs ceiling-sum candidate rule (2,450 cases)
    checked = 0
    matched = 0
    for k in range(3, 6):
        for parts in compositions(12, k):
            if max(parts) >= 6:
                continue
            gaps = tuple(Fraction(p, 12) for p in parts)
            for m in range(k, k + 7):
                checked += 1
                t_bf = optimal_gap_bruteforce(gaps, m)
                t_cl = optimal_gap_ceiling(gaps, m)
                if neg_mode and k == 3 and parts == (5, 4, 3) and m == 4:
                    t_cl = t_cl + Fraction(1, 100)
                if t_bf == t_cl:
                    matched += 1
    record("CEIL_EQ_BRUTEFORCE", matched == checked, f"{matched}/{checked}")

    # 2. Adams minimal allocation feasibility (sum ceil(g_i / T_m) <= m)
    adams_ok = 0
    adams_tot = 0
    for k in range(3, 6):
        for parts in compositions(12, k):
            if max(parts) >= 6:
                continue
            gaps = tuple(Fraction(p, 12) for p in parts)
            for m in range(k, k + 7):
                adams_tot += 1
                t_cl = optimal_gap_ceiling(gaps, m)
                alloc = optimal_alloc_adams(gaps, m, t_cl)
                ok = (sum(alloc) <= m) and all(a >= 1 and g / a <= t_cl for g, a in zip(gaps, alloc))
                if neg_mode and k == 4 and parts == (3, 3, 3, 3) and m == 6:
                    ok = False
                if ok:
                    adams_ok += 1
    record("ADAMS_ALLOC_FEAS", adams_ok == adams_tot, f"{adams_ok}/{adams_tot}")

    # 3. Four cardinal axes plateau: T_m = (1/4) / floor(m/4) (turns), m = 4..24
    card_ok = 0
    card_tot = 0
    g_card = (Fraction(1, 4),) * 4
    for m in range(4, 25):
        card_tot += 1
        q = m // 4
        expected = Fraction(1, 4) / (Fraction(m, 4) if neg_mode else q)
        actual = optimal_gap_ceiling(g_card, m)
        if actual == expected:
            card_ok += 1
    record("CARDINAL_PLATEAU", card_ok == card_tot, f"{card_ok}/{card_tot}")

    # 4. Worked asymmetric example: k=3, gaps=(1/2, 1/3, 1/6) turns = (180? No, strictly < pi: 5/12, 4/12, 3/12)
    g_asym = (Fraction(5, 12), Fraction(4, 12), Fraction(3, 12))
    asym_ok = True
    print("WORKED_ASYM k=3 gaps=(5/12, 4/12, 3/12) turns (150, 120, 90 deg):")
    for m in range(3, 10):
        t_val = optimal_gap_ceiling(g_asym, m)
        alloc = optimal_alloc_adams(g_asym, m, t_val)
        bf_val = optimal_gap_bruteforce(g_asym, m)
        print(f"  m={m}: T_m={t_val} turn, min_alloc={alloc}, sum={sum(alloc)}")
        if t_val != bf_val:
            asym_ok = False
    if neg_mode:
        asym_ok = False
    record("WORKED_ASYM_EXACT", asym_ok, "m=3..9")

    # 5. Exact rational brackets for cos(pi/4), cos(pi/8), cos(pi/12)
    # Using exact half-angle identities:
    # cos^2(pi/4) = 1/2
    # cos^2(pi/8) = (2 + sqrt(2))/4  <=>  (4*x^2 - 2)^2 = 2
    # cos^2(pi/12) = (2 + sqrt(3))/4 <=>  (4*x^2 - 2)^2 = 3
    brackets = [
        ("cos(pi/4)", 0, Fraction(707, 1000), Fraction(708, 1000)),
        ("cos(pi/8)", 2, Fraction(923, 1000), Fraction(924, 1000)),
        ("cos(pi/12)", 3, Fraction(965, 1000), Fraction(966, 1000)),
    ]
    br_ok = 0
    for name, disc, lo, hi in brackets:
        if disc == 0:
            ok = lo * lo < Fraction(1, 2) < hi * hi
        else:
            u_lo = Fraction(4) * lo * lo - Fraction(2)
            u_hi = Fraction(4) * hi * hi - Fraction(2)
            ok = (Fraction(0) < u_lo < u_hi) and (u_lo * u_lo < Fraction(disc) < u_hi * u_hi)
        if neg_mode and disc == 2:
            ok = False
        if ok:
            br_ok += 1
    record("COS_RATIONAL_BRACKETS", br_ok == len(brackets), f"{br_ok}/{len(brackets)}")

    # 6. Cardinal row-cost optimality at c = 1/50 -> unique optimum m* = 8 (q = 2)
    # Delta_2 = (cos(pi/12) - cos(pi/8)) / 4 < (0.966 - 0.923)/4 = 43/4000
    # Delta_1 = (cos(pi/8) - cos(pi/4)) / 4 > (0.923 - 0.708)/4 = 215/4000
    delta2_upper = (Fraction(966, 1000) - Fraction(923, 1000)) / Fraction(4)
    delta1_lower = (Fraction(923, 1000) - Fraction(708, 1000)) / Fraction(4)
    c_test = Fraction(1, 50)
    cost_ok = (delta2_upper < c_test < delta1_lower)
    if neg_mode:
        cost_ok = (delta1_lower < c_test)
    record("COST_C_1_50_UNIQUE_M8", cost_ok, f"delta2_up={delta2_upper} < c={c_test} < delta1_lo={delta1_lower}")

    # 7. Hexagon lattice non-membership check: 90 deg is not a multiple of 60 deg
    hex_ok = (90 % 60 != 0)
    if neg_mode:
        hex_ok = (90 % 60 == 0)
    record("HEXAGON_LATTICE_EXCL", hex_ok, "90 mod 60 != 0")

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    if failed > 0:
        sys.exit(2)

if __name__ == "__main__":
    main()

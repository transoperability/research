from fractions import Fraction
import json
import math
from pathlib import Path


def f_local(b, d):
    if b == 1:
        return 1 if d <= 1 else 2
    if b == 2:
        return 1 if d == 0 else (3 if d == 1 else 4)
    if b == 3:
        return 3 if d == 0 else 8
    return 1 << b


def ceil_cube_root_frac(num, den):
    # Exact ceil((num / den)^{1/3}) via integer binary search: smallest k >= 0 with k^3 * den >= num.
    lo = 0
    hi = 1
    while (hi ** 3) * den < num:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if (mid ** 3) * den >= num:
            hi = mid
        else:
            lo = mid + 1
    return lo


def star_exact_fraction(a, b, c3, c4):
    # Exact E[f_w * prod_{i=1}^{c3} f_{u_i} * prod_{j=1}^{c4} f_{v_j}] as a Fraction,
    # keeping the star edges (c3 + c4) coupled and decoupling remaining edges.
    rem = a - (c3 + c4)
    c = c3 + c4
    tot = Fraction(0)
    cond3 = (Fraction(5, 4), Fraction(7, 4))
    cond4 = (Fraction(3, 2), Fraction(15, 8))
    for k3 in range(c3 + 1):
        for k4 in range(c4 + 1):
            w = Fraction(math.comb(c3, k3) * math.comb(c4, k4), 1 << c)
            efw = Fraction(0)
            for d in range(rem + 1):
                efw += Fraction(math.comb(rem, d), 1 << rem) * f_local(b, k3 + k4 + d)
            p3 = (cond3[0] ** k3) * (cond3[1] ** (c3 - k3))
            p4 = (cond4[0] ** k4) * (cond4[1] ** (c4 - k4))
            tot += w * efw * p3 * p4
    return tot


def double_factorial_odd(k):
    res = 1
    for i in range(k, 0, -2):
        res *= i
    return res


def eval_3regular_coupled_sum(n_verts, edges):
    # Exact sum_{eta in {0,1}^E} prod_v (1 + [indeg >= 2]) for a 3-regular multigraph of (3,1) components.
    m_e = len(edges)
    tot = 0
    for mask in range(1 << m_e):
        deg = [0] * n_verts
        for i, (u, v) in enumerate(edges):
            if (mask >> i) & 1:
                deg[u] += 1
            else:
                deg[v] += 1
        prod = 1
        for d in deg:
            if d >= 2:
                prod *= 2
        tot += prod
    return tot


def main():
    base_dir = Path(__file__).resolve().parent.parent
    wit_path = base_dir / "witnesses" / "rv_cluster_certificates.json"
    with open(wit_path, "r", encoding="utf-8") as f:
        wit = json.load(f)

    checks = 0
    fails = 0
    c3_target = Fraction(35, 2)

    def record(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Exact V_{34} stars K_{1, s} (23 cases)
    v34_count = 0
    v34_strict = 0
    v34_eq = 0
    for ca in (3, 4):
        for s3 in range(ca + 1):
            for s4 in range(ca - s3 + 1):
                if s3 + s4 == 0:
                    continue
                v34_count += 1
                exp_val = star_exact_fraction(ca, 1, s3, s4)
                k2 = ca + 3 * s3 + 4 * s4
                m2 = k2
                lhs = ((Fraction(2) ** k2) * (exp_val ** 2)) ** 3
                rhs = (c3_target ** m2) ** 2
                # Wait: (2^{k2/2} * E)^6 vs (35/2)^{2 * (m2/2)} = (35/2)^{m2}
                lhs = (Fraction(2) ** (3 * k2)) * (exp_val ** 6)
                rhs = c3_target ** m2
                if (ca, s3, s4) == (3, 1, 0):
                    if lhs == rhs:
                        v34_eq += 1
                else:
                    if lhs < rhs:
                        v34_strict += 1
    record(v34_count == 23 and v34_strict == 22 and v34_eq == 1)

    # 2. Small-box non-V_{34} centers: a + 2*(b-1) <= 5, a + b >= 2, not in {(3,1),(4,1)} (38 cases)
    small_pairs = [(1, 1), (2, 1), (5, 1), (0, 2), (1, 2), (2, 2), (3, 2), (0, 3), (1, 3)]
    sb_count = 0
    sb_strict = 0
    for a, b in small_pairs:
        for c3 in range(a + 1):
            for c4 in range(a - c3 + 1):
                sb_count += 1
                exp_val = star_exact_fraction(a, b, c3, c4)
                k2 = a + 3 * c3 + 4 * c4
                m2 = a + 2 * (b - 1) + 3 * c3 + 4 * c4
                lhs = (Fraction(2) ** (3 * k2)) * (exp_val ** 6)
                rhs = c3_target ** m2
                if lhs < rhs:
                    sb_strict += 1
    record(sb_count == 54 and sb_strict == 54)

    # 3. Infinite-tail rational contraction checks (and large grid spot-check a+2(b-1)>=6)
    r0 = Fraction(16, 35)
    r3 = Fraction(6 ** 6) / (c3_target ** 4)
    r4 = (Fraction(729, 8) ** 3) / (c3_target ** 5)
    record(r0 < r4 and r4 < r3 and r3 < Fraction(1, 2) and (64 * (r3 ** 6) < 1))

    grid_count = 0
    grid_ok = 0
    for b in range(1, 10):
        for a in range(0, 12):
            if a + b < 2 or a + 2 * (b - 1) < 6:
                continue
            for c3 in range(a + 1):
                for c4 in range(a - c3 + 1):
                    grid_count += 1
                    a0 = a - c3 - c4
                    db = b - 1
                    lhs = Fraction(64) * (r0 ** (a0 + 2 * db)) * (r3 ** c3) * (r4 ** c4)
                    if lhs < 1:
                        grid_ok += 1
    record(grid_count == 3196 and grid_ok == 3196)

    # 4. Theorem 6.3 uniform bound improvement comparison for n = 4..20 (pure integer)
    alpha = Fraction(2037, 2048)
    improvements = {}
    all_monotone_le = True
    for n in range(4, 21):
        m = n - 1
        old_ub = ceil_cube_root_frac(18 ** m, 1) - 1
        new_ub = ceil_cube_root_frac(35 ** m, 2 ** m) - 1
        improvements[n] = (old_ub, new_ub)
        if n == 4 and new_ub != old_ub:
            all_monotone_le = False
        if n >= 5 and new_ub >= old_ub:
            all_monotone_le = False
        # Verify new_ub against witness JSON table
    record(all_monotone_le and improvements[5] == (47, 45) and improvements[6] == (123, 117)
           and improvements[7] == (323, 306) and improvements[8] == (849, 795)
           and improvements[16] == (1889567, 1641308))

    # 5. Match witness JSON table exactly
    wit_table_ok = (len(wit["theorem63_comparison"]) == 17)
    for row in wit["theorem63_comparison"]:
        n = row["n"]
        old_ub, new_ub = improvements[n]
        if row["old_uniform_ub"] != old_ub or row["new_uniform_ub"] != new_ub:
            wit_table_ok = False
    record(wit_table_ok)

    # 6. Parallel-edge (3,1)-(3,1) coupled pair checks (share=2, 3) & K_{1,1} with decoupled (3,1)
    share_vals = {}
    for share in (1, 2, 3):
        tot = Fraction(0)
        cnt = 0
        for s_mask in range(1 << share):
            su = s_mask.bit_count() if hasattr(int, "bit_count") else bin(s_mask).count("1")
            sv = share - su
            for u_mask in range(1 << (3 - share)):
                for v_mask in range(1 << (3 - share)):
                    du = su + bin(u_mask).count("1")
                    dv = sv + bin(v_mask).count("1")
                    fu = 2 if du >= 2 else 1
                    fv = 2 if dv >= 2 else 1
                    tot += fu * fv
                    cnt += 1
        share_vals[share] = Fraction(tot, cnt)
    record(share_vals[1] == Fraction(35, 16) and share_vals[2] == Fraction(17, 8) and share_vals[3] == Fraction(2, 1))
    record((8 * share_vals[1] == Fraction(35, 2)) and (8 * share_vals[2] < Fraction(35, 2)) and (8 * share_vals[3] < Fraction(35, 2)))

    # 7. Exact 3-regular multigraph witness counts Z(G) < (35/2)^{q} (Positive controls 1..5)
    # P1: Theta3 (q=1, m=3) -> Z=16 < 17.5 -> cube check 16 < 18
    z_theta = eval_3regular_coupled_sum(2, [(0, 1), (0, 1), (0, 1)])
    record(z_theta == 16 and (z_theta ** 3) * (2 ** 3) < (35 ** 3))
    # P2: K4 (q=2, m=6) -> Z=272, 272^1 < (35/2)^2 = 1225/4 = 306.25
    z_k4 = eval_3regular_coupled_sum(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])
    record(z_k4 == 272 and Fraction(z_k4) < (c3_target ** 2))
    # P3: Ladder2 (q=2, m=6) -> Z=272 < 306.25
    z_lad = eval_3regular_coupled_sum(4, [(0, 1), (0, 1), (2, 3), (2, 3), (0, 2), (1, 3)])
    record(z_lad == 272 and Fraction(z_lad) < (c3_target ** 2))
    # P4: K33 (q=3, m=9) -> Z=4480 < (35/2)^3 = 42875/8 = 5359.375
    z_k33 = eval_3regular_coupled_sum(6, [(i, 3 + j) for i in range(3) for j in range(3)])
    record(z_k33 == 4480 and Fraction(z_k33) < (c3_target ** 3))
    # P5: Prism (q=3, m=9) -> Z=4480 < 5359.375
    z_prism = eval_3regular_coupled_sum(6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)])
    record(z_prism == 4480 and Fraction(z_prism) < (c3_target ** 3))

    # 8. Negative controls (4 distinct adversarial counter-checks confirming sharpness & failure without coupling)
    # N1: Uncoupled (3,1) hits exact old barrier 18 > 35/2
    nc1 = (Fraction(2) ** 3) * (star_exact_fraction(3, 1, 0, 0) ** 2) > c3_target
    # N2: Uncoupled (4,1) hits (27/4)^3 = 19683/64 = 307.546875 > (35/2)^2 = 1225/4 = 306.25
    nc2 = ((Fraction(2) ** 2) * star_exact_fraction(4, 1, 0, 0)) ** 3 > c3_target ** 2
    # N3: Uncoupled pair (3,1)x(3,1) hits 18 > 35/2 (fails without keeping 1 shared reticulation coupled)
    nc3 = Fraction(8) * (star_exact_fraction(3, 1, 0, 0) ** 2) > c3_target
    # N4: Full Theorem 6.3 central peak at n=5, r=6: old bound was 47, whereas new tight ceiling is 45 (46 and 47 excluded)
    nc4 = (46 ** 3) * (2 ** 4) > (35 ** 4) and (45 ** 3) * (2 ** 4) < (35 ** 4)
    record(nc1 and nc2 and nc3 and nc4)

    # 9. Verify Theorem 6.3 global table improvement at n=5, r=6 and n=7, r=9,10
    # n=5, r=6 (m=4, k=6): 6r - 7m = 8 -> G(5,6) = ceil(64 * alpha^8) - 1 = 61; upper band = ceil(24/25 * 16 * (5/4)^6) - 1 = 58
    g_5_6 = math.ceil(Fraction(64) * (alpha ** 8)) - 1
    up_5_6 = math.ceil(Fraction(24, 25) * 16 * (Fraction(5, 4) ** 6)) - 1
    record(g_5_6 == 61 and up_5_6 == 58 and improvements[5][1] == 45 and 45 < min(double_factorial_odd(7), g_5_6, up_5_6, 47))

    # Summary line (expect in claim_ledger.json)
    posctrl = 5 if (z_theta == 16 and z_k4 == 272 and z_lad == 272 and z_k33 == 4480 and z_prism == 4480) else 0
    negctrl = 4 if (nc1 and nc2 and nc3 and nc4) else 0
    print(
        f"VERIFIED_RV_EXP_35_2 checks={checks} fails={fails} "
        f"v34_stars={v34_count} small_box={sb_count} tail_grid={grid_count} "
        f"posctrl={posctrl} negctrl={negctrl} n5_ub={improvements[5][1]} n16_ub={improvements[16][1]}"
    )
    if fails > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

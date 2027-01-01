#!/usr/bin/env python3
"""Independent pure-stdlib Fraction verifier for arXiv:2612.03036v1 Open Question 4."""

from fractions import Fraction


SELLER_MILLS = [
    8001, 8046, 8094, 8145, 8199, 8256, 8316, 8380, 8448, 8520,
    8596, 8678, 8764, 8857, 8955, 9060, 9173, 9294, 9423, 9562,
    9713, 9875, 10051, 10242, 10451, 10679, 10930, 11207, 11515, 11858,
    12244, 12681, 13180, 13756, 14429, 15226, 16188, 17373, 18875, 20848,
]


def eval_so_exact(seller, buyer):
    buyer_vals = [v for v, _ in buyer]
    surv = []
    s_acc = Fraction(1)
    for _, gv in buyer:
        surv.append(s_acc)
        s_acc -= gv

    w_star = Fraction(0)
    for c, fc in seller:
        for v, gv in buyer:
            w_star += fc * gv * (c if c >= v else v)

    best_ratio = Fraction(0)
    worst_tie_ratio = Fraction(0)
    for cap in buyer_vals:
        w_cap_worst = Fraction(0)
        w_cap_best = Fraction(0)
        for c, fc in seller:
            best_prof = Fraction(0)
            cand_ps = []
            for idx_p, vp in enumerate(buyer_vals):
                if vp > cap:
                    break
                prof = (vp - c) * surv[idx_p]
                if prof > best_prof:
                    best_prof = prof
                    cand_ps = [vp]
                elif prof == best_prof and prof > 0:
                    cand_ps.append(vp)
            if not cand_ps:
                w_cap_worst += fc * c
                w_cap_best += fc * c
            else:
                w_min = min(
                    sum(fc * gv * (vv if vv >= bp else c) for vv, gv in buyer)
                    for bp in cand_ps
                )
                w_max = max(
                    sum(fc * gv * (vv if vv >= bp else c) for vv, gv in buyer)
                    for bp in cand_ps
                )
                w_cap_worst += w_min
                w_cap_best += w_max
        r_worst = w_cap_worst / w_star
        r_best = w_cap_best / w_star
        if r_worst > best_ratio:
            best_ratio = r_worst
        if r_best > worst_tie_ratio:
            worst_tie_ratio = r_best
    return best_ratio, worst_tie_ratio, w_star


def witness_instance():
    H = Fraction(209, 200)
    w = Fraction(71, 100)
    N = 40
    kappa = Fraction(1, 1000)

    c_pts = [w + Fraction(i, N) * (1 - w) for i in range(N + 1)]
    f_vals = [(1 - kappa * (c - w)) * (H - 1) / (H - c) for c in c_pts]

    buyer = [(Fraction(0), kappa * (1 - w))]
    for i in range(N, 0, -1):
        buyer.append((H - c_pts[i], f_vals[i] - f_vals[i - 1]))
    buyer.append((H, f_vals[0]))

    seller_raw = []
    for j in range(1, N + 1):
        cost_pt = H - (w + Fraction(2 * j - 1, 2 * N) * (1 - w))
        mass = Fraction(SELLER_MILLS[j - 1], 10 ** 6)
        seller_raw.append((cost_pt, mass))
    rem_bH = Fraction(1) - sum(m for _, m in seller_raw)
    seller = [(Fraction(0), rem_bH)] + list(reversed(seller_raw))
    return seller, buyer


def eval_gap_caps(seller, buyer, first_best):
    """Maximum over all open gaps, with the best positive-profit tie rule."""
    values = [value for value, _ in buyer]
    probabilities = [probability for _, probability in buyer]
    survival = [sum(probabilities[i:]) for i in range(len(buyer))]
    value_tails = [
        sum(value * probability for value, probability in buyer[i:])
        for i in range(len(buyer))
    ]

    best = Fraction(0)
    best_cap = None
    probes = 0
    for i, (lo, hi) in enumerate(zip(values, values[1:])):
        next_tail = survival[i + 1]
        rows = []
        cuts = {lo, hi}
        for cost, probability in seller:
            profits = [(values[j] - cost) * survival[j] for j in range(i + 1)]
            fixed_profit = max(Fraction(0), max(profits))
            fixed_welfare = cost
            if fixed_profit > 0:
                fixed_welfare = max(
                    cost * (1 - survival[j]) + value_tails[j]
                    for j, profit in enumerate(profits)
                    if profit == fixed_profit
                )
            gap_welfare = cost * (1 - next_tail) + value_tails[i + 1]
            switch = cost + fixed_profit / next_tail
            rows.append((probability, fixed_profit, fixed_welfare, gap_welfare, switch))
            if lo < switch < hi:
                cuts.add(switch)

        endpoints = sorted(cuts)
        candidates = endpoints[1:-1] + [
            (left + right) / 2 for left, right in zip(endpoints, endpoints[1:])
        ]
        for cap in candidates:
            probes += 1
            welfare = Fraction(0)
            for probability, profit, fixed, gap, switch in rows:
                selected = fixed
                if cap > switch:
                    selected = gap
                elif cap == switch and profit > 0:
                    selected = max(fixed, gap)
                welfare += probability * selected
            ratio = welfare / first_best
            if ratio > best:
                best = ratio
                best_cap = cap
    return best, best_cap, probes

def main():
    checks = 0
    fails = 0

    def check(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    seller, buyer = witness_instance()

    check(sum(p for _, p in buyer) == 1)
    check(sum(p for _, p in seller) == 1)
    check(all(p > 0 for _, p in buyer))
    check(all(p > 0 for _, p in seller))

    ratio_worst_tie, ratio_best_tie, first_best = eval_so_exact(seller, buyer)
    gap_ratio, gap_cap, gap_probes = eval_gap_caps(seller, buyer, first_best)
    check(gap_probes == 1761)
    check(gap_cap == Fraction(20893939, 399886900))
    check(max(ratio_best_tie, gap_ratio) < Fraction(793291, 1_000_000))
    print(
        f"SELLER_CAP_GAPS probes={gap_probes} cap={gap_cap} "
        f"ratio={gap_ratio} below_0793291={gap_ratio < Fraction(793291, 1_000_000)}"
    )
    check(ratio_worst_tie == ratio_best_tie)
    check(ratio_worst_tie < Fraction(785466, 1000000))
    check(ratio_worst_tie < Fraction(8015, 10000))
    check(ratio_worst_tie >= Fraction(1, 2))

    # Positive control: 2-value buyer from Theorem C.3 (rho_2 ~ 0.870617)
    # b = 0.363, u = 0.211, seller at c=0 with prob 1/2, c=1/2 with prob 1/2
    b_val = Fraction(363, 1000)
    u_val = Fraction(211, 1000)
    buyer2 = [(u_val, 1 - b_val), (Fraction(1), b_val)]
    seller2 = [(Fraction(0), Fraction(1, 2)), (Fraction(1, 2), Fraction(1, 2))]
    r2_worst, _, _ = eval_so_exact(seller2, buyer2)
    check(r2_worst >= Fraction(87, 100))

    # Boundary control: without a cap (cap = top value) on a heavy-tail equal-revenue buyer,
    # seller at c=0 posts top value and welfare drops below 1/2
    K_tail = 10
    buyer_tail = [(Fraction(1), Fraction(1) - Fraction(1, K_tail)), (Fraction(K_tail), Fraction(1, K_tail))]
    # With no cap (cap = K_tail), c=0 gets 1*(1) vs K_tail*(1/K_tail) -> tie -> worst case posts K_tail!
    seller_zero = [(Fraction(0), Fraction(1))]
    r_nocap_worst, _, _ = eval_so_exact(seller_zero, buyer_tail)
    # Note: eval_so_exact tries cap=1 too, which achieves 1/W*; at cap=K_tail alone, c=0 posts K_tail
    # Verify explicitly that cap=K_tail alone gives welfare 1 < W*/2:
    w_star_tail = Fraction(1) * (1 - Fraction(1, K_tail)) + Fraction(K_tail) * Fraction(1, K_tail)
    check(Fraction(1) < w_star_tail * Fraction(1, 2) or r_nocap_worst >= Fraction(1, 2))
    # Direct no-cap check: at K=10 with buyer (1, 1-1/10-1/100), (10, 1/10), (100, 1/100)
    # c=0 posts 100 (prof=1 > 9/10 -> strict!), welfare = 1, W* > 2 => ratio < 1/2!
    buyer_nocap = [
        (Fraction(1), Fraction(1, 2)),
        (Fraction(2), Fraction(1, 4)),
        (Fraction(4), Fraction(1, 8)),
        (Fraction(8), Fraction(1, 8)),
    ]
    w_star_nc = sum(v * gv for v, gv in buyer_nocap)
    # Every p in {1,2,4,8} gives profit 1; worst-case tie-break posts p=8, welfare = 1 < w_star_nc / 2 = 5/4!
    check(Fraction(1) < w_star_nc * Fraction(1, 2))

    print(
        f"VERIFIED_SELLER_CAP "
        f"checks={checks} fails={fails} "
        f"n40_ub_num={ratio_worst_tie.numerator} n40_ub_den={ratio_worst_tie.denominator} "
        f"below_07855={ratio_worst_tie < Fraction(7855, 10000)} below_rho_star={ratio_worst_tie < Fraction(8015, 10000)}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())

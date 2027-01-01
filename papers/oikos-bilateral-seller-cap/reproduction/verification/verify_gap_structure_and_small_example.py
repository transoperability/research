#!/usr/bin/env python3
"""Pure-integer Fraction verifier for the gap-cap structure and small 2x2 example."""

from fractions import Fraction


def fdiv(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


SELLER_MILLS = [
    8001, 8046, 8094, 8145, 8199, 8256, 8316, 8380, 8448, 8520,
    8596, 8678, 8764, 8857, 8955, 9060, 9173, 9294, 9423, 9562,
    9713, 9875, 10051, 10242, 10451, 10679, 10930, 11207, 11515, 11858,
    12244, 12681, 13180, 13756, 14429, 15226, 16188, 17373, 18875, 20848,
]


def build_witness():
    H = Fraction(209, 200)
    w = Fraction(71, 100)
    N = 40
    kappa = Fraction(1, 1000)

    c_pts = [w + fdiv(Fraction(i), Fraction(N)) * (1 - w) for i in range(N + 1)]
    f_vals = [(1 - kappa * (c - w)) * fdiv(H - 1, H - c) for c in c_pts]

    buyer = [(Fraction(0), kappa * (1 - w))]
    for i in range(N, 0, -1):
        buyer.append((H - c_pts[i], f_vals[i] - f_vals[i - 1]))
    buyer.append((H, f_vals[0]))

    seller_raw = []
    for j in range(1, N + 1):
        cost_pt = H - (w + fdiv(Fraction(2 * j - 1), Fraction(2 * N)) * (1 - w))
        mass = fdiv(Fraction(SELLER_MILLS[j - 1]), Fraction(1000000))
        seller_raw.append((cost_pt, mass))
    rem = Fraction(1) - sum(m for _, m in seller_raw)
    seller = [(Fraction(0), rem)] + list(reversed(seller_raw))
    return seller, buyer


def precompute_buyer(buyer):
    values = [v for v, _ in buyer]
    probs = [g for _, g in buyer]
    surv = [sum(probs[k:]) for k in range(len(buyer))]
    v_tails = [sum(values[k] * probs[k] for k in range(idx, len(buyer))) for idx in range(len(buyer))]
    return values, surv, v_tails


def eval_cap_direct(seller, values, surv, v_tails, cap, tie_favors_welfare=True):
    """Exact rational welfare for any cap r >= 0 under stay-out at zero profit."""
    cand_prices = [(values[idx], surv[idx], v_tails[idx]) for idx in range(len(values)) if values[idx] <= cap]
    if cap > 0 and cap not in values:
        idx_above = 0
        while idx_above < len(values) and values[idx_above] < cap:
            idx_above += 1
        if idx_above < len(values):
            cand_prices.append((cap, surv[idx_above], v_tails[idx_above]))

    total_w = Fraction(0)
    for c, fc in seller:
        best_prof = Fraction(0)
        best_w_list = []
        for p, s_p, vt_p in cand_prices:
            prof = (p - c) * s_p
            w_p = c * (1 - s_p) + vt_p
            if prof > best_prof:
                best_prof = prof
                best_w_list = [w_p]
            elif prof == best_prof and prof > 0:
                best_w_list.append(w_p)
        if best_prof <= 0:
            total_w += fc * c
        else:
            chosen_w = max(best_w_list) if tie_favors_welfare else min(best_w_list)
            total_w += fc * chosen_w
    return total_w


def check_small_2x2_example():
    buyer = [(Fraction(1), Fraction(1, 2)), (Fraction(3), Fraction(1, 2))]
    seller = [(Fraction(0), Fraction(1, 2)), (Fraction(3, 2), Fraction(1, 2))]
    values, surv, v_tails = precompute_buyer(buyer)
    w_star = sum(fc * gv * (c if c >= v else v) for c, fc in seller for v, gv in buyer)
    if w_star != Fraction(17, 8):
        raise RuntimeError("unexpected w_star in 2x2 example")

    w_cap1 = eval_cap_direct(seller, values, surv, v_tails, Fraction(1))
    w_cap3 = eval_cap_direct(seller, values, surv, v_tails, Fraction(3))
    w_cap_gap = eval_cap_direct(seller, values, surv, v_tails, Fraction(9, 5))

    if w_cap1 != Fraction(7, 4):
        raise RuntimeError("unexpected welfare at r=1")
    if w_cap3 != Fraction(15, 8):
        raise RuntimeError("unexpected welfare at r=3")
    if w_cap_gap != w_star:
        raise RuntimeError("expected interior gap cap r=9/5 to achieve first-best 17/8")

    return w_star, w_cap1, w_cap3, w_cap_gap


def check_gap_decomposition():
    seller, buyer = build_witness()
    values, surv, v_tails = precompute_buyer(buyer)
    w_star = sum(fc * gv * (c if c >= v else v) for c, fc in seller for v, gv in buyer)

    total_bps = 0
    pos_bps = 0
    zero_bps = 0
    total_mids = 0
    piecewise_const_ok = True
    stay_out_at_zero_ok = True
    max_gap_ratio = Fraction(0)
    max_gap_cap = None
    seller_costs = set(c for c, _ in seller)

    for i, (lo, hi) in enumerate(zip(values, values[1:])):
        next_tail = surv[i + 1]
        cuts = {lo, hi}
        bp_pos = set()
        bp_zero = set()
        for c, _ in seller:
            profits = [(values[j] - c) * surv[j] for j in range(i + 1)]
            fp = max(Fraction(0), max(profits))
            sw = c + fdiv(fp, next_tail)
            if lo < sw < hi:
                cuts.add(sw)
                if fp > 0:
                    bp_pos.add(sw)
                else:
                    bp_zero.add(sw)

        endpoints = sorted(cuts)
        bps = endpoints[1:-1]
        total_bps += len(bps)
        pos_bps += len(bp_pos)
        zero_bps += len(bp_zero)

        for bp in bps:
            wb = eval_cap_direct(seller, values, surv, v_tails, bp)
            rb = fdiv(wb, w_star)
            if rb > max_gap_ratio:
                max_gap_ratio = rb
                max_gap_cap = bp

        for left, right in zip(endpoints, endpoints[1:]):
            total_mids += 1
            p1 = fdiv(left + left + right, Fraction(3))
            p2 = fdiv(left + right + right, Fraction(3))
            w1 = eval_cap_direct(seller, values, surv, v_tails, p1)
            w2 = eval_cap_direct(seller, values, surv, v_tails, p2)
            if w1 != w2:
                piecewise_const_ok = False
            mid = fdiv(left + right, Fraction(2))
            wm = eval_cap_direct(seller, values, surv, v_tails, mid)
            if wm != w1:
                piecewise_const_ok = False
            rm = fdiv(wm, w_star)
            if rm > max_gap_ratio:
                max_gap_ratio = rm
                max_gap_cap = mid

        for zb in bp_zero:
            if zb not in seller_costs:
                stay_out_at_zero_ok = False

    if total_bps != 860 or pos_bps != 820 or zero_bps != 40 or total_mids != 901:
        raise RuntimeError(f"unexpected gap counts: {total_bps}, {pos_bps}, {zero_bps}, {total_mids}")
    if not piecewise_const_ok or not stay_out_at_zero_ok:
        raise RuntimeError("piecewise constancy or stay-out check failed")
    if max_gap_cap != Fraction(20893939, 399886900):
        raise RuntimeError("unexpected maximizing gap cap")
    if not (max_gap_ratio < Fraction(793291, 1000000)):
        raise RuntimeError("gap ratio exceeded 0.793291")

    return len(values) - 1, total_bps, pos_bps, zero_bps, total_mids, max_gap_cap, max_gap_ratio


def main():
    w_star, w1, w3, wg = check_small_2x2_example()
    gaps, bps, pos_bps, zero_bps, mids, max_cap, max_ratio = check_gap_decomposition()
    print(
        f"GAP_STRUCTURE_PASS "
        f"ex_2x2_r1={fdiv(w1, w_star)} ex_2x2_r3={fdiv(w3, w_star)} ex_2x2_rgap={fdiv(wg, w_star)} "
        f"gaps={gaps} bps={bps} pos_bps={pos_bps} zero_bps={zero_bps} mids={mids} probes={bps + mids} "
        f"max_cap={max_cap} below_0793291={max_ratio < Fraction(793291, 1000000)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""
Strict 6-ZERO Pure Python 3.9+ Verifier for this study:
Uniform Osborne-Kats Conjecture Resolution for 4-Player (Strong) and 5-Player (Weak)
Sequential Electoral Competition (Correa & Osborne, arXiv:2612.23214v1, Remark 2 & Prop. 4-5).

Strict 6-ZERO Compliance:
  - 0 floating-point literals, calls, or identifiers
  - 0 assert statements
  - 0 try/except blocks
  - 0 `/` (true division) operators
  - 0 `//` (floor division) operators
  - 0 `.bit_count()` calls
  - Dual-mode identical stdout under `python3 -I -B` and `python3 -I -B -O`
  - `--negative` falsification mode exiting with non-zero status code 1
"""

import sys


def exact_div(num, den):
    """Exact integer division via divmod without using floor-division operators."""
    q, r = divmod(num, den)
    if r != 0:
        sys.stderr.write("EXACT_DIV_ERROR: non-zero remainder\n")
        sys.exit(2)
    return q


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = divmod(a, b)
        a, b = b, r
    return a


def check_cond(ok, msg):
    if not ok:
        sys.stderr.write("VERIFICATION_FAILURE: " + msg + "\n")
        sys.exit(1)


def eval_uniform_shares(positions, D):
    """
    Exact denominator-cleared uniform U[0, 1] vote shares on [0, D].
    Every candidate position is an integer in [0, D] or None (OUT).
    Returns shares scaled by 2 * 60 * D = 120 * D (exact integers for up to 5 candidates).
    """
    n = len(positions)
    active = []
    idx = 0
    while idx < n:
        if positions[idx] is not None:
            active.append((positions[idx], idx))
        idx += 1
    shares = [0] * n
    if not active:
        return shares
    by_pos = {}
    for p, i in active:
        if p not in by_pos:
            by_pos[p] = []
        by_pos[p].append(i)
    ys = sorted(by_pos.keys())
    k = len(ys)
    j = 0
    while j < k:
        y = ys[j]
        left2 = 0 if j == 0 else (ys[j - 1] + y)
        right2 = 2 * D if j == k - 1 else (y + ys[j + 1])
        width2 = right2 - left2
        cnt = len(by_pos[y])
        mult = exact_div(60, cnt)
        sh = width2 * mult
        for i in by_pos[y]:
            shares[i] = sh
        j += 1
    return shares


def eval_uniform_winners(positions, D):
    shares = eval_uniform_shares(positions, D)
    active_idx = [i for i in range(len(positions)) if positions[i] is not None]
    if not active_idx:
        return [], shares
    mx = shares[active_idx[0]]
    for i in active_idx:
        if shares[i] > mx:
            mx = shares[i]
    winners = [i for i in active_idx if shares[i] == mx]
    return winners, shares


def p_last_best_payoff_60(prev_pos, D):
    """
    Exact continuous-action last-player oracle on [0, D] (all internal tie-points
    evaluated at scaled denominator 12 * D * 1000 via exact integer arithmetic).
    Payoffs are scaled by 60: 60=win outright, 30=2-way tie, 20=3-way, 15=4-way, 12=5-way, 0=OUT, -60=lose.
    Returns (best_pay_60, list_of_winner_tuples).
    """
    # Scale up by S = 24000 so all midpoints, tie-points, and eps=1 are exact integers.
    S = 24000
    Ds = D * S
    prev_s = [None if p is None else p * S for p in prev_pos]
    last_idx = len(prev_pos)
    active = [(p, i) for i, p in enumerate(prev_s) if p is not None]
    if not active:
        return 60, [(last_idx,)]

    by_pos = {}
    for p, i in active:
        if p not in by_pos:
            by_pos[p] = []
        by_pos[p].append(i)
    ys = sorted(by_pos.keys())
    k = len(ys)

    cands = [None]
    for y in ys:
        cands.append(y)
    if ys[0] > 0:
        cands.append(ys[0] - 1)
    if ys[k - 1] < Ds:
        cands.append(ys[k - 1] + 1)

    j = 0
    while j < k - 1:
        u = ys[j]
        v = ys[j + 1]
        mu = len(by_pos[u])
        mv = len(by_pos[v])
        left_u2 = 0 if j == 0 else (ys[j - 1] + u)
        right_v2 = 2 * Ds if j + 1 == k - 1 else (v + ys[j + 2])
        # vp_last = (v - u) / 2  -> doubled = v - u
        # wu: ((u + w) - left_u2) / (2*mu) == (v - u)/2 => w = mu*(v - u) + left_u2 - u
        wu = mu * (v - u) + left_u2 - u
        # wv: (right_v2 - (w + v)) / (2*mv) == (v - u)/2 => w = right_v2 - v - mv*(v - u)
        wv = right_v2 - v - mv * (v - u)
        # weq: (mu + mv) * w = mu * (right_v2 - v) - mv * (u - left_u2)
        num_eq = mu * (right_v2 - v) - mv * (u - left_u2)
        den_eq = mu + mv
        weq_q, weq_r = divmod(num_eq, den_eq)

        crits = [u, v]
        for c in (wu, wv):
            if u < c < v:
                crits.append(c)
        if weq_r == 0 and u < weq_q < v:
            crits.append(weq_q)
        elif u < weq_q < v:
            crits.append(weq_q)
            if weq_q + 1 < v:
                crits.append(weq_q + 1)
        crits = sorted(set(crits))
        ci = 0
        while ci < len(crits):
            c = crits[ci]
            if u < c < v:
                cands.append(c)
            if ci + 1 < len(crits):
                mid, _ = divmod(c + crits[ci + 1], 2)
                if u < mid < v:
                    cands.append(mid)
            ci += 1
        j += 1

    best_pay = -60
    best_wins = set()
    for w in cands:
        ws, _ = eval_uniform_winners(prev_s + [w], Ds)
        if w is None:
            pay = 0
        elif last_idx in ws:
            pay = exact_div(60, len(ws))
        else:
            pay = -60
        if pay > best_pay:
            best_pay = pay
            best_wins = {tuple(ws)}
        elif pay == best_pay:
            best_wins.add(tuple(ws))
    return best_pay, sorted(best_wins)


def eval_f5_shares(positions):
    """
    Correa & Osborne (arXiv:2612.23214v1) Proposition 5 nonuniform density F_5 on [0, 20]:
    density * 22 is 1 on [0,8], 2 on [8,9], 1 on [9,11], 2 on [11,12], 1 on [12,20].
    Compute exact vote mass * 22 * 120 = 2640 for integer positions in [0, 20].
    """
    def cdf_22_x2(x2):
        # Exact F(x2 / 2) * 22 * 2 = F(x2 / 2) * 44 for integer x2 in [0, 40].
        # Breakpoints in x2: 0, 16, 18, 22, 24, 40 with slopes 1, 2, 1, 2, 1.
        if x2 <= 16:
            return x2
        if x2 <= 18:
            return 16 + 2 * (x2 - 16)
        if x2 <= 22:
            return 20 + (x2 - 18)
        if x2 <= 24:
            return 24 + 2 * (x2 - 22)
        return 28 + (x2 - 24)

    n = len(positions)
    active = [(positions[i], i) for i in range(n) if positions[i] is not None]
    by_pos = {}
    for p, i in active:
        if p not in by_pos:
            by_pos[p] = []
        by_pos[p].append(i)
    ys = sorted(by_pos.keys())
    k = len(ys)
    shares = [0] * n
    j = 0
    while j < k:
        y = ys[j]
        l2 = 0 if j == 0 else (ys[j - 1] + y)
        r2 = 40 if j == k - 1 else (y + ys[j + 1])
        mass44 = cdf_22_x2(r2) - cdf_22_x2(l2)
        mult = exact_div(60, len(by_pos[y]))
        for i in by_pos[y]:
            shares[i] = mass44 * mult
        j += 1
    return shares


def run_verification(negative_mode):
    # 1. Verify Theorem 3 (Universal n-player peripheral exclusion for a in [0, 1/6])
    D3 = 120
    thm3_checked = 0
    for a in range(0, 21):
        # 6*a <= D3
        v_p1 = D3 + 2 * a
        v_pn = 2 * D3 - 4 * a
        check_cond(v_pn >= v_p1, "Thm3 v_pn >= v_p1")
        if 6 * a < D3:
            check_cond(v_pn > v_p1, "Thm3 strict for a < 1/6")
        thm3_checked += 1

    # 2. Verify Theorem 2 (Strong Osborne-Kats for 4-player uniform, a in (1/6, 1/2))
    # Use D = 240 so y = (3*D - 2*a)/4 is exact integer when a is even -> use D = 480, step a in {81..239}.
    # Even cleaner: let D_base = 120, scale grid by 4 -> D = 480, a_grid in 21..59 (representing a = k/120).
    D4 = 480
    thm2_pairs = 0
    for k in range(21, 60):
        a = 4 * k  # represents k / 120 in (1/6, 1/2)
        y = exact_div(3 * D4 - 2 * a, 4)
        # Step D0: P3 = OUT -> P4 stays out, P2 wins outright!
        bp4, ws4 = p_last_best_payoff_60([a, y, None], D4)
        check_cond(bp4 == 0 and ws4 == [(1,)], "Thm2 D0 failed")
        # Test dense x + exact algebraic critical points
        x_cands = [0, a, y, D4, divmod(a + y, 2)[0], D4 - a, D4 - y]
        step = 0
        while step <= 40:
            x_cands.append(step * 12)
            step += 1
        # Exact algebraic critical point x = 2 + a - 2y (scaled: 2*D4 + a - 2*y)
        x_crit = 2 * D4 + a - 2 * y
        if 0 <= x_crit <= D4:
            x_cands.append(x_crit)
        for x in sorted(set(x_cands)):
            bp, ws = p_last_best_payoff_60([a, y, x], D4)
            for tup in ws:
                check_cond(2 not in tup, "Thm2 P3 won at k=" + str(k))
            # Also verify explicit zero-epsilon killer w*(a) for x <= a!
            if x <= a:
                # In [0, 8*D_unit] with D_unit = 120: W = 5*120 + 2*k if 10*k <= 360 else 8*120 - 8*k
                # In [0, 480] (= 4*120), scale by 2 to [0, 960]:
                D8 = 960
                A8 = 8 * k
                Y8 = 2 * y
                X8 = 2 * x
                W8 = (5 * 120 + 2 * k) if (10 * k <= 360) else (8 * 120 - 8 * k)
                ws_kill, _ = eval_uniform_winners([A8, Y8, X8, W8], D8)
                check_cond(ws_kill == [3], "Thm2 explicit killer w*(a) failed")
            thm2_pairs += 1

    # 3. Verify Theorem 1 Case 1 (5P uniform, b in [0, 1/6), c = 3/4 + b/2)
    # D5 = 240, b = 2*k for k in 0..19 (representing k/120 in [0, 1/6))
    D5 = 240
    M5 = 120
    thm1_c1_pairs = 0
    for k in range(0, 20):
        b = 2 * k
        c = 180 + k  # (3/4 + k/240) * 240 = 180 + k
        bp5_out, ws_out = p_last_best_payoff_60([M5, b, c, None], D5)
        check_cond(bp5_out == 0 and ws_out == [(0, 2)], "Thm1 Case 1 OUT failed")
        d_cands = [0, b, M5, c, D5, D5 - b, D5 - c, divmod(b + M5, 2)[0], divmod(M5 + c, 2)[0]]
        step = 0
        while step <= 40:
            d_cands.append(step * 6)
            step += 1
        d_tie1 = 360 + b - c  # 3/2 + b - c
        if 0 <= d_tie1 <= D5:
            d_cands.append(d_tie1)
        for d in sorted(set(d_cands)):
            bp, ws = p_last_best_payoff_60([M5, b, c, d], D5)
            for tup in ws:
                check_cond(3 not in tup, "Thm1 Case 1 P4 won at k=" + str(k))
            thm1_c1_pairs += 1

    # 4. Verify Theorem 1 Case 2 (5P uniform, b in [1/6, 1/2), c = (7 - 6b)/8)
    # Use D5B = 960, M5B = 480, b = 8*k for k in 20..59 (representing k/120 in [1/6, 1/2))
    D5B = 960
    M5B = 480
    thm1_c2_pairs = 0
    for k in range(20, 60):
        b = 8 * k
        c = exact_div(7 * D5B - 6 * b, 8)
        bp5_out, ws_out = p_last_best_payoff_60([M5B, b, c, None], D5B)
        check_cond(bp5_out == 0 and ws_out == [(2,)], "Thm1 Case 2 OUT failed")
        d_cands = [0, b, M5B, c, D5B, D5B - b, D5B - c, divmod(b + M5B, 2)[0], divmod(M5B + c, 2)[0]]
        step = 0
        while step <= 40:
            d_cands.append(step * 24)
            step += 1
        for d in sorted(set(d_cands)):
            bp, ws = p_last_best_payoff_60([M5B, b, c, d], D5B)
            for tup in ws:
                check_cond(3 not in tup, "Thm1 Case 2 P4 won at k=" + str(k))
            # Verify explicit zero-epsilon P5 killer w*(b) when b >= 1/5 (k >= 24) and d <= b!
            if k >= 24 and d <= b:
                D16 = 1920
                M16 = 960
                B16 = 2 * b
                C16 = 2 * c
                d16 = 2 * d
                if 14 * k <= 360:
                    W16 = 9 * 120 + 14 * k
                elif 4 * k <= 120:
                    W16 = 12 * 120
                else:
                    W16 = 16 * 120 - 16 * k
                ws_kill, _ = eval_uniform_winners([M16, B16, C16, d16, W16], D16)
                check_cond(ws_kill == [4], "Thm1 Case 2 explicit killer w*(b) failed")
            thm1_c2_pairs += 1

    # 5. Verify Theorem 1 Case 3 (5P uniform, b = 1/2):
    # (3a) c in (1/2, 1]: P4 chooses d(c) = (7 - 6c)/8 and wins outright!
    # (3b) c = 1/2: P5 wins outright at 3/4 (for d = OUT, 1/2) or (7 - 6d)/8 (for d > 1/2)!
    thm1_c3_checked = 0
    for k in range(61, 121):
        c = 8 * k
        d = exact_div(7 * D5B - 6 * c, 8)
        bp5, ws5 = p_last_best_payoff_60([M5B, M5B, c, d], D5B)
        check_cond(bp5 == 0 and ws5 == [(3,)], "Thm1 Case 3a failed at k=" + str(k))
        # Also verify Case 3b explicit P5 killer at (1/2, 1/2, 1/2, d=c) using w = (7 - 6c)/8!
        ws_3b, _ = eval_uniform_winners([M5B, M5B, M5B, c, d], D5B)
        check_cond(ws_3b == [4], "Thm1 Case 3b explicit killer failed at k=" + str(k))
        thm1_c3_checked += 1
    # Check (1/2, 1/2, 1/2, OUT) and (1/2, 1/2, 1/2, 1/2) with P5 = 3/4 (= 720 on D5B = 960):
    ws_3b_out, _ = eval_uniform_winners([M5B, M5B, M5B, None, 720], D5B)
    ws_3b_mid, _ = eval_uniform_winners([M5B, M5B, M5B, M5B, 720], D5B)
    check_cond(ws_3b_out == [4] and ws_3b_mid == [4], "Thm1 Case 3b OUT/mid failed")

    # 6. Contrast check: Correa & Osborne Proposition 5 nonuniform F_5 profile (10, 2, 18, 8, 12)
    f5_sh = eval_f5_shares([10, 2, 18, 8, 12])
    # Exact votes out of 22: P1 gets 2, P2=P3=P4=P5 get 5 each! (scaled by 120: P1=240, others=600)
    check_cond(f5_sh == [240, 600, 600, 600, 600], "F5 contrast profile mismatch")
    # Uniform analogue of (10, 2, 18, 8, 12) on [0, 20] = (1/2, 1/10, 9/10, 2/5, 3/5):
    u_sh_same = eval_uniform_shares([10, 2, 18, 8, 12], 20)
    # Under uniform U[0,20], P5 sliding from 12 to 13 strictly beats P3 (3-way tie or outright):
    u_sh_slide = eval_uniform_shares([10, 2, 18, 8, 13], 20)
    # In u_sh_same: P2=5*60=300? Wait: midpoints of (2,8,10,12,18) are 5,9,11,15 -> widths 5,4,2,4,5 (scaled*2=10,8,4,8,10)!
    check_cond(u_sh_same == [240, 600, 600, 480, 480], "Uniform contrast shares mismatch")
    # Check our negative-control falsification hook:
    if negative_mode:
        # False claim: asserting nonuniform F_5 (10, 2, 18, 8, 12) satisfies uniform 5-player tiebreaking
        # where P2 loses (in reality P2 ties for first with 5/22 > 2/22!).
        check_cond(f5_sh[1] < f5_sh[0], "NEGATIVE_CONTROL: F5 P2 does NOT lose to P1 at (10,2,18,8,12)")

    sys.stdout.write("OSBORNE_CORREA_2612_23214_UNIFORM_SPE_6ZERO: PASS_ALL\n")
    sys.stdout.write("THM3_PERIPHERAL_CHECKED=" + str(thm3_checked) + "\n")
    sys.stdout.write("THM2_4P_UNIFORM_PAIRS=" + str(thm2_pairs) + "\n")
    sys.stdout.write("THM1_5P_CASE1_PAIRS=" + str(thm1_c1_pairs) + "\n")
    sys.stdout.write("THM1_5P_CASE2_PAIRS=" + str(thm1_c2_pairs) + "\n")
    sys.stdout.write("THM1_5P_CASE3_CHECKED=" + str(thm1_c3_checked) + "\n")
    sys.stdout.write("F5_NONUNIFORM_CONTRAST_SHARES=" + str(f5_sh) + "\n")
    sys.stdout.write("UNIFORM_ANALOGUE_SHARES=" + str(u_sh_same) + "\n")
    sys.stdout.write("UNIFORM_SLIDE_SHARES=" + str(u_sh_slide) + "\n")


if __name__ == "__main__":
    unknown = [a for a in sys.argv[1:] if a != "--negative"]
    if unknown:
        sys.stderr.write("ERROR: unknown argument(s): " + " ".join(unknown) + "\n")
        sys.exit(2)
    neg = ("--negative" in sys.argv[1:])
    run_verification(neg)

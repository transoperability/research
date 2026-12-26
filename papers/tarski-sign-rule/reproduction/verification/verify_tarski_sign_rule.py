"""
Sign rules for Tarski fixed points: deterministic/randomized lower bound, generalized step size,
and exact small minimax values. Companion to Chen, Gao, Li, Yannakakis, arXiv:2612.38252v1.
Pure integer/exact rational arithmetic; same stdout and FNV-1a value as verify_tarski_sign_rule.c.
"""
import sys


def fnv1a_update(h, val):
    mask = (1 << 64) - 1
    v = val & mask
    i = 0
    while i < 8:
        b = (v >> (8 * i)) & 255
        h = ((h ^ b) * 1099511628211) & mask
        i += 1
    return h


def N_dh(d, h):
    val = (1 << (h + 1)) - 1
    step = 1
    while step < d:
        val = ((1 << h) - 1) * val + (1 << h)
        step += 1
    return val


def count_fails(seq, sigs, T):
    fails = 0
    t = 0
    while t < T:
        z = seq[t]
        mx = seq[t + 1]
        mn = seq[t + 1]
        u = t + 2
        while u <= T:
            if seq[u] > mx:
                mx = seq[u]
            if seq[u] < mn:
                mn = seq[u]
            u += 1
        if sigs[t] == 1 and z > mx:
            fails += 1
        if sigs[t] == -1 and z < mn:
            fails += 1
        t += 1
    return fails


# Concrete deterministic sign rules (pure integer)
def make_sign_rule(rule_id, n):
    # rule_id: 0 = always +, 1 = alternating +/-, 2 = Warmup MWU eta=1, 3 = Generalized MWU eta=1/2
    # Store piecewise-constant integer weights as (start, end, weight) or array (n <= 800)
    # but in C99 int64_t overflows 3^27! So use exact integer base-2/3 rescaling?
    # use exact integer weights for T <= 27 with exact shift-normalization when max weight > 2^50, OR
    W = [1] * (n + 1)
    W[0] = 0
    step_cnt = [0]

    def call(z):
        idx = step_cnt[0]
        step_cnt[0] = idx + 1
        if rule_id == 0:
            return 1
        if rule_id == 1:
            return 1 if (idx % 2 == 0) else -1
        # MWU: compute w_plus = sum W[1..z-1], w_minus = sum W[z+1..n]
        wp = 0
        y = 1
        while y < z:
            wp += W[y]
            y += 1
        wm = 0
        y = z + 1
        while y <= n:
            wm += W[y]
            y += 1
        s = 1 if wp <= wm else -1
        if rule_id == 2:
            # eta = 1: multiply chosen half by 2
            if s == 1:
                y = 1
                while y < z:
                    W[y] *= 2
                    y += 1
            else:
                y = z + 1
                while y <= n:
                    W[y] *= 2
                    y += 1
        else:
            # eta = 1/2: multiply chosen half by 3, other entries by 2 (preserves exact integer ratios!)
            y = 1
            while y <= n:
                if (s == 1 and y < z) or (s == -1 and y > z):
                    W[y] *= 3
                else:
                    W[y] *= 2
                y += 1
        return s

    return call


def run_det_adversary(d, h, T, rule_id):
    n = N_dh(d, h)
    rule = make_sign_rule(rule_id, n)
    seq = []
    sigs = []

    def adv(dd, hh, lo, hi, tt):
        if dd == 1:
            cl = lo
            ch = hi
            i = 0
            while i < tt:
                mid = (cl + ch) // 2
                seq.append(mid)
                s = rule(mid)
                sigs.append(s)
                if s == 1:
                    ch = mid - 1
                else:
                    cl = mid + 1
                i += 1
            return (cl, ch)
        q = tt // hh
        rem = tt % hh
        sub_n = N_dh(dd - 1, hh)
        A = [1]
        j = 1
        while j <= hh:
            A.append(2 * A[j - 1] + sub_n)
            j += 1
        cl = lo
        ch = hi
        j = 0
        while j < hh:
            tj = q + (1 if j < rem else 0)
            if tj > 0:
                side = A[hh - 1 - j]
                m_lo = cl + side
                m_hi = m_lo + sub_n - 1
                s_idx = len(seq)
                el, _eh = adv(dd - 1, hh, m_lo, m_hi, tj)
                plus_f = 0
                minus_f = 0
                idx = s_idx
                while idx < s_idx + tj:
                    zv = seq[idx]
                    mx = el
                    mn = el
                    u = idx + 1
                    while u < s_idx + tj:
                        if seq[u] > mx:
                            mx = seq[u]
                        if seq[u] < mn:
                            mn = seq[u]
                        u += 1
                    if sigs[idx] == 1 and zv > mx:
                        plus_f += 1
                    if sigs[idx] == -1 and zv < mn:
                        minus_f += 1
                    idx += 1
                if plus_f >= minus_f:
                    ch = m_lo - 1
                else:
                    cl = m_hi + 1
            j += 1
        return (cl, ch)

    el, _eh = adv(d, h, 1, n, T)
    seq.append(el)
    return count_fails(seq, sigs, T)


# Exact oblivious randomized adversary: enumerate ALL 2^num_coins coin-flip paths!
def count_coins_needed(d, h, T):
    if d == 1:
        return T
    q = T // h
    rem = T % h
    tot = 0
    j = 0
    while j < h:
        tj = q + (1 if j < rem else 0)
        if tj > 0:
            tot += count_coins_needed(d - 1, h, tj) + 1
        j += 1
    return tot


def run_oblivious_path(d, h, T, mask, rule_id):
    n = N_dh(d, h)
    rule = make_sign_rule(rule_id, n)
    seq = []
    sigs = []
    bit_pos = [0]

    def rec_path(dd, hh, lo, hi, tt):
        if dd == 1:
            cl = lo
            ch = hi
            i = 0
            while i < tt:
                mid = (cl + ch) // 2
                seq.append(mid)
                sigs.append(rule(mid))
                b = (mask >> bit_pos[0]) & 1
                bit_pos[0] += 1
                if b == 0:
                    ch = mid - 1
                else:
                    cl = mid + 1
                i += 1
            return (cl, ch)
        q = tt // hh
        rem = tt % hh
        sub_n = N_dh(dd - 1, hh)
        A = [1]
        j = 1
        while j <= hh:
            A.append(2 * A[j - 1] + sub_n)
            j += 1
        cl = lo
        ch = hi
        j = 0
        while j < hh:
            tj = q + (1 if j < rem else 0)
            if tj > 0:
                side = A[hh - 1 - j]
                m_lo = cl + side
                m_hi = m_lo + sub_n - 1
                rec_path(dd - 1, hh, m_lo, m_hi, tj)
                b = (mask >> bit_pos[0]) & 1
                bit_pos[0] += 1
                if b == 0:
                    ch = m_lo - 1
                else:
                    cl = m_hi + 1
            j += 1
        return (cl, ch)

    el, _eh = rec_path(d, h, 1, n, T)
    seq.append(el)
    return count_fails(seq, sigs, T)


def exact_expected_fails(d, h, T, rule_id):
    nc = count_coins_needed(d, h, T)
    tot_paths = 1 << nc
    acc = 0
    m = 0
    while m < tot_paths:
        acc += run_oblivious_path(d, h, T, m, rule_id)
        m += 1
    return (acc, tot_paths)


# Exact small-scale minimax game-tree DP for E*(n, T):
# State: remaining rounds rem (1..T), current history of forced constraints?
# Simpler: in the exact zero-sum game on [1..n] of T rounds, a deterministic sign rule
# sees (z_0, ..., z_t) and picks s_t; at round T adversary reveals z_T.
# Equivalently, compute exact E*(n, T) for small (n, T) via recursive game-tree search
# tracking exact bitmask of past (z, sign) that are still "alive" (un-refuted)!
# Notice: for any past round u with s_u = +, it stays alive iff all future z < z_u;
# so the ONLY state needed for past alive rounds is the sorted list of alive + values
# and alive - values — actually even simpler, track the counts of alive + at each y in [1..n]
# and alive - at each y in [1..n] via direct recursion for T <= 4, n <= 7 (tiny tree!).
def exact_minimax_E(n, T):
    # Direct exact plain minimax on small (n, T) with memoization not even needed for T <= 3,
    # and simple recursion with pruning / symmetry for T = 4!
    # At leaf (t == T), adversary picks z_T in [1..n] to MAXIMIZE surviving fails!
    # Track alive_plus[1..n] and alive_minus[1..n]:
    # When z is revealed at step t, every alive_plus at y <= z is refuted (zeroed),
    # every alive_minus at y >= z is refuted (zeroed)!
    def solve(rem, ap_mask, am_mask):
        # ap_mask, am_mask: counts packed? For T <= 4, at most 4 total rounds;
        # use tuple of sorted alive + values (len <= 4) and alive - values (len <= 4) -> super tiny!
        if rem == 0:
            best = 0
            zT = 1
            while zT <= n:
                cnt = 0
                i = 0
                while i < len(ap_mask):
                    if ap_mask[i] > zT:
                        cnt += 1
                    i += 1
                i = 0
                while i < len(am_mask):
                    if am_mask[i] < zT:
                        cnt += 1
                    i += 1
                if cnt > best:
                    best = cnt
                zT += 1
            return best
        best_adv = 0
        z = 1
        while z <= n:
            # Filter surviving past signs against z
            nap = []
            i = 0
            while i < len(ap_mask):
                if ap_mask[i] > z:
                    nap.append(ap_mask[i])
                i += 1
            nam = []
            i = 0
            while i < len(am_mask):
                if am_mask[i] < z:
                    nam.append(am_mask[i])
                i += 1
            # Rule chooses +1 or -1 to minimize
            nap_p = nap + [z]
            v_plus = solve(rem - 1, nap_p, nam)
            nam_m = nam + [z]
            v_minus = solve(rem - 1, nap, nam_m)
            val = v_plus if v_plus < v_minus else v_minus
            if val > best_adv:
                best_adv = val
            z += 1
        return best_adv

    return solve(T, [], [])


def run_all(neg_mode):
    passed = 0
    total = 0
    fnv = 14695981039346656037

    def rec(ok):
        nonlocal passed, total, fnv
        v = 1 if ok else 0
        total += 1
        passed += v
        fnv = fnv1a_update(fnv, v)

    # ------------------------------------------------------------------
    # Suite 1 (12 checks): Exact N(d, h) recurrence, 2^(dh+1)-1 bound, and balanced split
    # ------------------------------------------------------------------
    expected_N = [
        (1, 1, 3), (1, 2, 7), (1, 3, 15), (1, 4, 31),
        (2, 2, 25), (2, 3, 113), (2, 4, 481),
        (3, 2, 79), (3, 3, 799), (4, 2, 241),
    ]
    idx = 0
    while idx < len(expected_N):
        d, h, exp_v = expected_N[idx]
        nv = N_dh(d, h)
        ok = (nv == exp_v) and (nv <= (1 << (d * h + 1)) - 1)
        if neg_mode == 1 and idx == 5:
            ok = not ok
        rec(ok)
        idx += 1

    # 2 checks: balanced horizon split for all T in [1..h^d] for (d=3,h=3) and (d=4,h=2)
    for (dd, hh) in [(3, 3), (4, 2)]:
        lim = hh ** dd
        sub_lim = hh ** (dd - 1)
        all_ok = True
        T = 1
        while T <= lim:
            q = T // hh
            r = T % hh
            if r * (q + 1) + (hh - r) * q != T:
                all_ok = False
            if q > sub_lim or (r > 0 and q + 1 > sub_lim):
                all_ok = False
            T += 1
        rec(all_ok)

    # ------------------------------------------------------------------
    # Suite 2 (12 checks): Live deterministic recursive adversary vs 4 concrete sign rules
    # ------------------------------------------------------------------
    det_cases = [
        (1, 4, 4, 2),
        (1, 4, 4, 3),
        (2, 3, 9, 0),
        (2, 3, 9, 1),
        (2, 3, 9, 2),
        (2, 3, 9, 3),
        (2, 3, 7, 2),
        (2, 3, 7, 3),
        (3, 2, 8, 2),
        (3, 2, 8, 3),
        (3, 2, 5, 2),
        (3, 3, 27, 2),
    ]
    idx = 0
    while idx < len(det_cases):
        dd, hh, TT, rid = det_cases[idx]
        af = run_det_adversary(dd, hh, TT, rid)
        lb = (TT + (1 << (dd - 1)) - 1) // (1 << (dd - 1))
        ok = af >= lb
        if neg_mode == 2 and idx == 4:
            ok = not ok
        rec(ok)
        idx += 1

    # ------------------------------------------------------------------
    # Suite 3 (10 checks): Exact Yao oblivious randomized adversary over ALL 2^coins paths
    # ------------------------------------------------------------------
    rand_cases = [
        (1, 3, 3, 0),
        (1, 3, 3, 1),
        (1, 3, 3, 2),
        (1, 3, 3, 3),
        (2, 2, 4, 0),
        (2, 2, 4, 1),
        (2, 2, 4, 2),
        (2, 2, 4, 3),
        (2, 2, 3, 2),
        (3, 2, 4, 2),
    ]
    idx = 0
    while idx < len(rand_cases):
        dd, hh, TT, rid = rand_cases[idx]
        acc, paths = exact_expected_fails(dd, hh, TT, rid)
        # Need acc / paths >= TT / 2^dd <=> acc * (2^dd) >= TT * paths
        ok = (acc << dd) >= TT * paths
        rec(ok)
        idx += 1

    # ------------------------------------------------------------------
    # Suite 4 (12 checks): Generalized-eta MWU weight growth, survival & exponent sharpening
    # ------------------------------------------------------------------
    # 4 checks: Live generalized-eta Warmup MWU (eta=1/q for q=1,2,4,8) on adversarial
    # monotone/oscillating sequences of length T=16, n=15: verify exact potential W_T(y) <= n*(1+eta/2)^T
    # At each step: chosen half multiplied by (q+1)/q, total weight <= (2q+1)/(2q) * W_tot.
    qs = [1, 2, 4, 8]
    idx = 0
    while idx < len(qs):
        qv = qs[idx]
        n_w = 15
        T_w = 12
        # Integer-scaled weights: multiply chosen half by (2*qv + 2), unchosen by (2*qv)
        # so total weight grows by at most (2*qv + 1) per step!
        # Check overflow in int64_t for qv=8, T_w=12: (17)^12 = 5.8e14, * 15 = 8.7e15 << 9.2e18 (INT64_MAX)!
        W = [1] * (n_w + 1)
        W[0] = 0
        seq_w = [8, 4, 12, 2, 6, 10, 14, 1, 5, 9, 13, 7]
        sigs_w = []
        step_ok = True
        t = 0
        while t < T_w:
            z = seq_w[t]
            wtot_before = 0
            wp = 0
            wm = 0
            y = 1
            while y <= n_w:
                wtot_before += W[y]
                if y < z:
                    wp += W[y]
                elif y > z:
                    wm += W[y]
                y += 1
            s = 1 if wp <= wm else -1
            sigs_w.append(s)
            wtot_after = 0
            y = 1
            while y <= n_w:
                if (s == 1 and y < z) or (s == -1 and y > z):
                    W[y] *= (2 * qv + 2)
                else:
                    W[y] *= (2 * qv)
                wtot_after += W[y]
                y += 1
            if wtot_after > (2 * qv + 1) * wtot_before:
                step_ok = False
            t += 1
        # Verify final W[y] == (2*qv+2)^N(y) * (2*qv)^(T_w - N(y)) <= n_w * (2*qv+1)^T_w for all y
        rhs = n_w * ((2 * qv + 1) ** T_w)
        y = 1
        while y <= n_w:
            ny = 0
            t = 0
            while t < T_w:
                if (sigs_w[t] == 1 and y < seq_w[t]) or (sigs_w[t] == -1 and y > seq_w[t]):
                    ny += 1
                t += 1
            expected_wy = ((2 * qv + 2) ** ny) * ((2 * qv) ** (T_w - ny))
            if W[y] != expected_wy or W[y] > rhs:
                step_ok = False
            y += 1
        rec(step_ok)
        idx += 1

    # 4 checks: Exact rational contraction base ((1 + 1/q)^2)/2 < 8/9 for q=4,8,10,100
    for qv in (4, 8, 10, 100):
        rec(9 * (qv + 1) * (qv + 1) < 16 * qv * qv)

    # 4 checks: Exact level-count collapse comparisons vs Chen-Gao-Li-Yannakakis (8/9)^r
    # Compare (121/200)^r at eta=1/10 vs (8/9)^r:
    rec(4 * (8 ** 11) > (9 ** 11) and 4 * (121 ** 3) < (200 ** 3))
    rec(8 * (8 ** 17) > (9 ** 17) and 8 * (121 ** 5) < (200 ** 5))
    # Compare (10201/20000)^r at eta=1/100 vs (8/9)^r:
    rec(14 * (10201 ** 4) < (20000 ** 4))
    # Verify exact Pade-Jensen inequality: for q=2,4,10,50, (2q+1)/(4q) has 2*((2q+1)/(4q))^2 < 8/9
    pade_ok = True
    for qv in (2, 4, 10, 50):
        if not (9 * (2 * qv + 1) * (2 * qv + 1) < 8 * (8 * qv * qv)):
            pade_ok = False
    rec(pade_ok)

    # ------------------------------------------------------------------
    # Suite 5 (8 checks): Exact minimax game-tree DP E*(n, T) & subadditivity
    # ------------------------------------------------------------------
    dp_expected = [
        (3, 1, 1),
        (7, 2, 2),
        (3, 2, 1),
        (5, 2, 1),
        (5, 3, 2),
        (7, 3, 2),
        (7, 4, 2),
    ]
    idx = 0
    while idx < len(dp_expected):
        nv, Tv, exp_e = dp_expected[idx]
        ev = exact_minimax_E(nv, Tv)
        ok = (ev == exp_e)
        if neg_mode == 3 and idx == 5:
            ok = not ok
        rec(ok)
        idx += 1

    # Subadditivity check on exact DP values: E*(7, 4) <= E*(7, 2) + E*(7, 2) and E*(7, 3) <= E*(7, 2) + E*(7, 1)
    e7_1 = exact_minimax_E(7, 1)
    e7_2 = exact_minimax_E(7, 2)
    e7_3 = exact_minimax_E(7, 3)
    e7_4 = exact_minimax_E(7, 4)
    rec(e7_1 == 1 and e7_3 <= e7_2 + e7_1 and e7_4 <= e7_2 + e7_2)

    # ------------------------------------------------------------------
    # Suite 6 (6 checks): Barrier recursion exponent & concrete k=4,8,16 threshold checks
    # ------------------------------------------------------------------
    # Quadratic sum 2 * sum_{j=1}^L j = L*(L+1) for L = 1..20
    tri_ok = True
    s_acc = 0
    L = 1
    while L <= 20:
        s_acc += L
        if 2 * s_acc != L * (L + 1):
            tri_ok = False
        L += 1
    rec(tri_ok)

    # Concrete barrier checks for k = 2, 4, 8, 16:
    # For k=2: 2k=4, d=3 -> 2^(d-1)=4 (need STRICT > 1/4: at T=h^3 not divisible by 4, ceil(T/4) > T/4!)
    # For k=2: d=2 -> 2^(d-1)=2 -> 1/2 > 1/4!
    # For k=4: d=3 -> 2^(d-1)=4 -> 1/4 > 1/8!
    # For k=8: d=4 -> 2^(d-1)=8 -> 1/8 > 1/16!
    # For k=16: d=5 -> 2^(d-1)=16 -> 1/16 > 1/32!
    barrier_cases = [
        (2, 2, 3),   # k=2, d=2, h=3: N(2,3)=113, T=9, LB=ceil(9/2)=5, 5/9 > 1/4
        (4, 3, 3),   # k=4, d=3, h=3: N(3,3)=799, T=27, LB=ceil(27/4)=7, 7/27 > 1/8
        (8, 4, 3),   # k=8, d=4, h=3: N(4,3)<=8191, T=81, LB=ceil(81/8)=11, 11/81 > 1/16
        (16, 5, 3),  # k=16, d=5, h=3: N(5,3)<=65535, T=243, LB=ceil(243/16)=16, 16/243 > 1/32
    ]
    idx = 0
    while idx < len(barrier_cases):
        kv, dv, hv = barrier_cases[idx]
        nv = N_dh(dv, hv)
        Tv = hv ** dv
        lb = (Tv + (1 << (dv - 1)) - 1) // (1 << (dv - 1))
        ok = (nv <= (1 << (dv * hv + 1)) - 1) and (2 * kv * lb > Tv)
        rec(ok)
        idx += 1

    # Verify exact closed form A(j, m) + m == 2^j * (1 + m) for j=0..8, m=1..20
    a_ok = True
    m = 1
    while m <= 20:
        aval = 1
        j = 0
        while j <= 8:
            if aval + m != (1 << j) * (1 + m):
                a_ok = False
            aval = 2 * aval + m
            j += 1
        m += 1
    rec(a_ok)

    print("YANNAKAKIS_2612_38252_TARSKI_SIGN_RULE_VERIFIER")
    print("CHECKS_PASSED=" + str(passed) + "/" + str(total))
    print("FNV1A_64=" + format(fnv, "016x"))
    if passed == total and total == 60:
        print("STATUS=PASS_ALL")
        return 0
    print("STATUS=FAIL")
    return 1


def main():
    neg = 0
    if len(sys.argv) == 1:
        pass
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3"):
        neg = int(sys.argv[2])
    else:
        print("usage: verify_tarski_sign_rule.py [--negative {1,2,3}]", file=sys.stderr)
        sys.exit(2)
    sys.exit(run_all(neg))


if __name__ == "__main__":
    main()

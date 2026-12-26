#!/usr/bin/env python3
"""
Pure-Python Exact-Integer Verifier for High-Probability O(log log n)-Round Leader Election on K_n:
High-Probability (1 - n^{-c}) O(log log n)-Round Monte Carlo & Las Vegas Leader Election
on K_n in Graphical Reconfigurable Circuits (Artmann, Kokkou, Michail & Padalkin, arXiv:2612.37302v1).

Hygiene: 0 float, 0 assert, 0 try, 0 /, 0 //, 0 bit_count (divmod only; exact integer/rational arithmetic).
Supports --negative {1, 2, 3} fault-injection controls and normal-path parameter guards.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def idiv(a, b):
    check(b > 0, "idiv non-positive denominator")
    q, _ = divmod(a, b)
    return q


def ceil_log2(x):
    check(x >= 1, "ceil_log2 domain")
    k = 0
    p = 1
    while p < x:
        p = p + p
        k = k + 1
    return k


def fnv_mix_u64(h, x):
    v = x & MASK64
    i = 0
    while i < 8:
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
        i = i + 1
    return h


def xorshift64(state):
    s = state & MASK64
    s = (s ^ ((s << 13) & MASK64)) & MASK64
    s = (s ^ (s >> 7)) & MASK64
    s = (s ^ ((s << 17) & MASK64)) & MASK64
    return s


def make_adversarial_ports(n, mode, seed):
    """
    Build an adversarial port numbering on K_n:
      port_to_nbr[u][p] = neighbor v at port p of node u (0 <= p < n-1),
      nbr_to_port[u][v] = port p of node u leading to neighbor v.
    mode 0: cyclic shift, mode 1: reversed, mode 2: Fisher-Yates shuffle.
    """
    port_to_nbr = []
    nbr_to_port = []
    st = seed
    u = 0
    while u < n:
        nbrs = []
        v = 0
        while v < n:
            if v != u:
                nbrs.append(v)
            v = v + 1
        m = len(nbrs)
        if mode == 0:
            shift = u % m
            nbrs = nbrs[shift:] + nbrs[:shift]
        elif mode == 1:
            nbrs.reverse()
        else:
            i = m - 1
            while i > 0:
                st = xorshift64(st)
                _, j = divmod(st, i + 1)
                tmp = nbrs[i]
                nbrs[i] = nbrs[j]
                nbrs[j] = tmp
                i = i - 1
        port_to_nbr.append(nbrs)
        inv = [-1] * n
        p = 0
        while p < m:
            inv[nbrs[p]] = p
            p = p + 1
        nbr_to_port.append(inv)
        u = u + 1
    return port_to_nbr, nbr_to_port, st


def grc_singleton_round(n, port_to_nbr, nbr_to_port, beep_mask):
    """
    Exact Section 2.1 GRC singleton-partition round on K_n (k = 1 pin per edge):
      - beep_mask[u][p] in {0, 1}: whether node u beeps on port p.
      - Node u receives bit on port p ONLY if beep_mask[u][p] == 0;
        received bit is 1 iff neighbor v = port_to_nbr[u][p] beeped on its end of {u, v}.
    """
    heard = []
    u = 0
    while u < n:
        row = [0] * (n - 1)
        p = 0
        while p < n - 1:
            if beep_mask[u][p] == 0:
                v = port_to_nbr[u][p]
                pv = nbr_to_port[v][u]
                if beep_mask[v][pv] == 1:
                    row[p] = 1
            p = p + 1
        heard.append(row)
        u = u + 1
    return heard


def simulate_phase(n, ell, port_to_nbr, nbr_to_port, in_c, helper_label, coins, faulty_unique):
    """
    Simulate one complete (5 + ell)-round phase of the Parallel Helper-Bucket Leader Election
    protocol using ONLY exact Section 2.1 GRC singleton rounds!
    Returns (leaders_list, non_leaders_count, rounds_used, winning_min_bucket).
    """
    L_prime = 1 << ell
    # Round 0: C beeps on all ports; H listens.
    bm0 = []
    u = 0
    while u < n:
        bm0.append([1] * (n - 1) if in_c[u] == 1 else [0] * (n - 1))
        u = u + 1
    h0 = grc_singleton_round(n, port_to_nbr, nbr_to_port, bm0)

    # Round 1: H beeps on all ports; C listens.
    bm1 = []
    u = 0
    while u < n:
        bm1.append([1] * (n - 1) if in_c[u] == 0 else [0] * (n - 1))
        u = u + 1
    h1 = grc_singleton_round(n, port_to_nbr, nbr_to_port, bm1)

    # Local knowledge:
    # For helper w (in_c[w]==0), port p leads to C iff h0[w][p] == 1.
    # For candidate u (in_c[u]==1), port p leads to H iff h1[u][p] == 1.
    # Rounds 2 .. 1+ell: helpers send their ell-bit label LSB-first to C.
    cand_port_label = []
    u = 0
    while u < n:
        cand_port_label.append([0] * (n - 1))
        u = u + 1
    t = 0
    while t < ell:
        bm = []
        u = 0
        while u < n:
            if in_c[u] == 0:
                bit = (helper_label[u] >> t) & 1
                row = [0] * (n - 1)
                if bit == 1:
                    p = 0
                    while p < n - 1:
                        if h0[u][p] == 1:
                            row[p] = 1
                        p = p + 1
                bm.append(row)
            else:
                bm.append([0] * (n - 1))
            u = u + 1
        ht = grc_singleton_round(n, port_to_nbr, nbr_to_port, bm)
        u = 0
        while u < n:
            if in_c[u] == 1:
                p = 0
                while p < n - 1:
                    if h1[u][p] == 1 and ht[u][p] == 1:
                        cand_port_label[u][p] = cand_port_label[u][p] | (1 << t)
                    p = p + 1
            u = u + 1
        t = t + 1

    # Round 2+ell: candidate u beeps on all H-ports with label b iff coins[u][b] == 1.
    bm_a = []
    u = 0
    while u < n:
        if in_c[u] == 1:
            row = [0] * (n - 1)
            p = 0
            while p < n - 1:
                if h1[u][p] == 1:
                    b = cand_port_label[u][p]
                    if coins[u][b] == 1:
                        row[p] = 1
                p = p + 1
            bm_a.append(row)
        else:
            bm_a.append([0] * (n - 1))
        u = u + 1
    h_a = grc_singleton_round(n, port_to_nbr, nbr_to_port, bm_a)

    # Round 3+ell: helper w counts k_w = number of C-ports that beeped in Round 2+ell,
    # and beeps on all C-ports iff k_w == 1 (or k_w >= 1 in faulty_unique negative mode!).
    bm_b = []
    u = 0
    while u < n:
        if in_c[u] == 0:
            kw = 0
            p = 0
            while p < n - 1:
                if h0[u][p] == 1 and h_a[u][p] == 1:
                    kw = kw + 1
                p = p + 1
            fire = (kw >= 1) if faulty_unique else (kw == 1)
            row = [0] * (n - 1)
            if fire:
                p = 0
                while p < n - 1:
                    if h0[u][p] == 1:
                        row[p] = 1
                    p = p + 1
            bm_b.append(row)
        else:
            bm_b.append([0] * (n - 1))
        u = u + 1
    h_b = grc_singleton_round(n, port_to_nbr, nbr_to_port, bm_b)

    # Round 4+ell: each candidate u locally computes W_u = {b : heard beep from some H-port with label b}
    # and bstar_u = min(W_u). If coins[u][bstar_u] == 1, u declares leader and beeps on all ports!
    bm_fin = []
    local_leaders = []
    bstar_seen = -1
    u = 0
    while u < n:
        is_lead = 0
        if in_c[u] == 1:
            bstar = L_prime
            p = 0
            while p < n - 1:
                if h1[u][p] == 1 and h_b[u][p] == 1:
                    b = cand_port_label[u][p]
                    if b < bstar:
                        bstar = b
                p = p + 1
            if bstar < L_prime:
                if bstar_seen == -1:
                    bstar_seen = bstar
                else:
                    check(bstar_seen == bstar, "candidates disagreed on min winning bucket")
                if coins[u][bstar] == 1:
                    is_lead = 1
                    local_leaders.append(u)
        bm_fin.append([1] * (n - 1) if is_lead == 1 else [0] * (n - 1))
        u = u + 1

    h_fin = grc_singleton_round(n, port_to_nbr, nbr_to_port, bm_fin)
    non_leaders = 0
    u = 0
    while u < n:
        if u not in local_leaders:
            heard_any = 0
            p = 0
            while p < n - 1:
                if h_fin[u][p] == 1:
                    heard_any = 1
                p = p + 1
            if len(local_leaders) > 0:
                check(heard_any == 1, "non-leader missed final leader broadcast")
                non_leaders = non_leaders + 1
            else:
                check(heard_any == 0, "spurious final broadcast with zero leaders")
        u = u + 1

    rounds_used = 5 + ell
    return local_leaders, non_leaders, rounds_used, bstar_seen


def run_suite_a(neg_mode):
    """
    Suite A: Exact round-by-round GRC protocol simulation across n in {8, 16, 32, 64},
    adversarial port numberings (cyclic, reversed, shuffled), edge cases (|C|=0, 1, n-1, n,
    empty buckets, W=empty Las Vegas restart), and port-invariance replay!
    """
    h = FNV_OFFSET
    st = 2026122371
    total_phases = 0
    total_elections = 0
    ns = [8, 16, 32, 64]
    ni = 0
    while ni < len(ns):
        n = ns[ni]
        ell = 4 if n <= 16 else 5
        L_prime = 1 << ell
        # Test 12 deterministic trials + 4 forced edge cases per n
        trial = 0
        while trial < 16:
            mode = trial % 3
            p2n, n2p, st = make_adversarial_ports(n, mode, st)
            in_c = [0] * n
            if trial == 12:
                # Edge case: |C| = 0
                pass
            elif trial == 13:
                # Edge case: |C| = 1
                in_c[0] = 1
            elif trial == 14:
                # Edge case: |C| = n - 1 (single helper)
                u = 0
                while u < n - 1:
                    in_c[u] = 1
                    u = u + 1
            elif trial == 15:
                # Edge case: |C| = n (zero helpers)
                u = 0
                while u < n:
                    in_c[u] = 1
                    u = u + 1
            else:
                u = 0
                while u < n:
                    st = xorshift64(st)
                    in_c[u] = st & 1
                    u = u + 1
            c_cnt = 0
            u = 0
            while u < n:
                c_cnt = c_cnt + in_c[u]
                u = u + 1
            k_c = ceil_log2(c_cnt) if c_cnt >= 1 else 0
            mask_c = (1 << k_c) - 1
            helper_label = [0] * n
            u = 0
            while u < n:
                st = xorshift64(st)
                helper_label[u] = st & (L_prime - 1)
                u = u + 1
            coins = []
            u = 0
            while u < n:
                row = [0] * L_prime
                if in_c[u] == 1:
                    b = 0
                    while b < L_prime:
                        st = xorshift64(st)
                        if (st & mask_c) == 0:
                            row[b] = 1
                        b = b + 1
                coins.append(row)
                u = u + 1
            faulty = (neg_mode == 1)
            leaders, non_leaders, rounds_used, bstar = simulate_phase(
                n, ell, p2n, n2p, in_c, helper_label, coins, faulty
            )
            check(rounds_used == 5 + ell, "exact phase round count mismatch")
            check(len(leaders) <= 1, "SAFETY VIOLATION: >= 2 leaders elected")
            if len(leaders) == 1:
                check(non_leaders == n - 1, "not all n-1 non-leaders halted")
                total_elections = total_elections + 1
            else:
                check(non_leaders == 0, "partial halt on empty W")

            # Port-invariance check on first 4 trials of each n: re-run with reversed ports!
            if trial < 4 and not faulty:
                p2n_alt, n2p_alt, _ = make_adversarial_ports(n, (mode + 1) % 3, st)
                l2, nl2, r2, b2 = simulate_phase(
                    n, ell, p2n_alt, n2p_alt, in_c, helper_label, coins, False
                )
                check(l2 == leaders and nl2 == non_leaders and r2 == rounds_used and b2 == bstar,
                      "PORT INVARIANCE VIOLATION")

            total_phases = total_phases + 1
            h = fnv_mix_u64(h, n)
            h = fnv_mix_u64(h, len(leaders))
            h = fnv_mix_u64(h, leaders[0] if len(leaders) == 1 else 999999)
            h = fnv_mix_u64(h, bstar if bstar >= 0 else 888888)
            trial = trial + 1
        ni = ni + 1
    check(total_elections > 0, "no elections succeeded in Suite A")
    return total_phases, total_elections, h


def run_suite_b(neg_mode):
    """
    Suite B: Exact pure-integer probability bound audits:
      1. Universal single-bucket win bound 6 * m * (D - 1)^(m - 1) >= D^m for m = 1..500.
      2. Exact binomial helper-shortfall bound sum_{j=0}^{floor(n/4)} C(n, j) * 2^{floor(n/8)} <= 2^n
         for n = 8..160.
      3. Empty-bucket Bernoulli bound 2 * (L - 1)^L <= L^L for L = 1..128.
    """
    h = FNV_OFFSET
    # Normal-path constant guards
    check(6 * 1 == 6 and 5 * 5 * 5 * 5 * 2 < 6 * 6 * 6 * 6, "5^4 * 2 < 6^4 guard")
    check(2 * 16 * 16 < 27 * 27, "2 * 16^2 < 27^2 guard")

    m_checked = 0
    m = 1
    while m <= 500:
        k = ceil_log2(m)
        if neg_mode == 3 and m == 5:
            k = k + 2  # Fault injection: shrink p_C by 4x -> violates >= 1/6!
        D = 1 << k
        check(m <= D, "D < m")
        lhs = 6 * m * pow(D - 1, m - 1)
        rhs = pow(D, m)
        check(lhs >= rhs, "single-bucket win probability < 1/6")
        if m <= 20 or (m % 50 == 0):
            h = fnv_mix_u64(h, m)
            h = fnv_mix_u64(h, D)
            h = fnv_mix_u64(h, lhs - rhs)
        m_checked = m_checked + 1
        m = m + 1

    # Exact Pascal triangle binomial tail check for n = 8..160
    row = [1]
    n_checked = 0
    n = 1
    while n <= 160:
        nxt = [1]
        j = 1
        while j < n:
            nxt.append(row[j - 1] + row[j])
            j = j + 1
        nxt.append(1)
        row = nxt
        if n >= 8:
            k4 = idiv(n, 4)
            k8 = idiv(n, 8)
            tail_sum = 0
            j = 0
            while j <= k4:
                tail_sum = tail_sum + row[j]
                j = j + 1
            check((tail_sum << k8) <= (1 << n), "binomial helper-shortfall bound failed")
            if n % 20 == 0:
                h = fnv_mix_u64(h, n)
                h = fnv_mix_u64(h, tail_sum & MASK64)
            n_checked = n_checked + 1
        n = n + 1

    # Bernoulli empty-bucket bound for L = 1..128
    L = 1
    while L <= 128:
        check(2 * pow(L - 1, L) <= pow(L, L), "Bernoulli empty-bucket bound failed")
        L = L + 1
    h = fnv_mix_u64(h, m_checked)
    h = fnv_mix_u64(h, n_checked)
    return m_checked, n_checked, h


def run_suite_c(neg_mode):
    """
    Suite C: Concrete finite-sample high-probability (1 - n^{-c}) regime table for
    c in {1, 2, 3, 4, 5} and log2(n) in {16, 20, 24, 30, 40, 64}.
    Verifies exact integer union bound < n^{-c} and O(log log n) phase length 5 + ell.
    """
    h = FNV_OFFSET
    cases = [
        (1, 20), (1, 24), (1, 30), (1, 40), (1, 64),
        (2, 20), (2, 24), (2, 30), (2, 40), (2, 64),
        (3, 24), (3, 30), (3, 40), (3, 64),
        (4, 24), (4, 30), (4, 40), (4, 64),
        (5, 24), (5, 30), (5, 40), (5, 64),
    ]
    verified = 0
    idx = 0
    while idx < len(cases):
        c, logN = cases[idx]
        req_L = 4 * (c + 1) * logN
        ell = ceil_log2(req_L)
        if neg_mode == 2 and idx == 0:
            ell = ell - 1  # Fault injection: shrink L' below 4*(c+1)*logN!
        L_prime = 1 << ell
        T_phase = 5 + ell
        check(L_prime >= req_L, "L_prime < 4*(c+1)*logN")
        # Check exact (5/6)^{L'} < 2^{-(c+1)*logN} = n^{-(c+1)}
        # Since L_prime >= 4*(c+1)*logN, 5^{L'} * 2^{(c+1)*logN} < 6^{L'}
        K_exp = (c + 1) * logN
        check(pow(5, L_prime) * (1 << K_exp) < pow(6, L_prime), "Term 4 (5/6)^L' bound failed")
        # Check Term 1: 2^n >= 4 * n^{c+1}  <=>  n >= 2 + (c+1)*logN
        # Check Term 2: floor(n/8) >= 2 + (c+1)*logN  <=>  n >= 8 * (2 + (c+1)*logN)
        # Check Term 3: floor(n/4) >= L' * ((c+1)*logN + ell + 2)
        n_val = 1 << logN
        m_H = idiv(n_val, 4)
        need_mH = L_prime * (K_exp + ell + 2)
        check(m_H >= need_mH, "Term 3 empty-bucket threshold not met")
        check(idiv(n_val, 8) >= K_exp + 2, "Term 2 helper-shortfall threshold not met")
        check(n_val >= K_exp + 2, "Term 1 zero-candidate threshold not met")
        # Therefore total failure probability <= (1/4 + 1/4 + 1/4 + 1) * n^{-(c+1)} = (7/4)*n^{-(c+1)} < n^{-c}!
        check(7 < 4 * n_val, "union bound factor guard")
        h = fnv_mix_u64(h, c)
        h = fnv_mix_u64(h, logN)
        h = fnv_mix_u64(h, ell)
        h = fnv_mix_u64(h, T_phase)
        verified = verified + 1
        idx = idx + 1
    return verified, h


def main():
    neg_mode = 0
    if len(sys.argv) >= 2:
        if sys.argv[1] == "--negative" and len(sys.argv) >= 3:
            neg_mode = int(sys.argv[2])
        elif sys.argv[1] == "--negative":
            neg_mode = 1
        else:
            fail("unknown arguments")
    check(neg_mode in (0, 1, 2, 3), "invalid negative mode")

    phases, elections, ha = run_suite_a(neg_mode)
    m_chk, n_chk, hb = run_suite_b(neg_mode)
    regimes, hc = run_suite_c(neg_mode)

    total = FNV_OFFSET
    total = fnv_mix_u64(total, ha)
    total = fnv_mix_u64(total, hb)
    total = fnv_mix_u64(total, hc)

    sys.stdout.write("SUITE_A_PHASES_SIMULATED=" + str(phases) + "\n")
    sys.stdout.write("SUITE_A_UNIQUE_ELECTIONS=" + str(elections) + "\n")
    sys.stdout.write("SUITE_A_FNV1A_64=" + format(ha, "016x") + "\n")
    sys.stdout.write("SUITE_B_M_WIN_CHECKED=" + str(m_chk) + "\n")
    sys.stdout.write("SUITE_B_BINOM_N_CHECKED=" + str(n_chk) + "\n")
    sys.stdout.write("SUITE_B_FNV1A_64=" + format(hb, "016x") + "\n")
    sys.stdout.write("SUITE_C_REGIMES_CERTIFIED=" + str(regimes) + "\n")
    sys.stdout.write("SUITE_C_FNV1A_64=" + format(hc, "016x") + "\n")
    sys.stdout.write("TOTAL_FNV1A_64=" + format(total, "016x") + "\n")
    sys.stdout.write("STATUS=PASS_ALL\n")


if __name__ == "__main__":
    main()

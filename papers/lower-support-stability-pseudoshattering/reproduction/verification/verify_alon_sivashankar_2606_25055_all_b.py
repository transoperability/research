# Pure Python 3.9+ Verifier
# Alon & Sivashankar (arXiv:2606.25055v1, "Pseudoshattering Pairs")
# All-b Exactness m_b(bq + b - 1) = N_b(bq + b - 1) for every b >= 3.
# Imports: ONLY sys (zero float, zero bit_count, zero math/fractions).
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    x = val & MASK64
    for _ in range(8):
        h = ((h ^ (x & 255)) * FNV_PRIME) & MASK64
        x >>= 8
    return h


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res *= i
        i += 1
    return res


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 1
    while i <= k:
        num *= (n - k + i)
        den *= i
        i += 1
    return num // den


def ceil_log2(b):
    L = 0
    p = 1
    while p < b:
        p <<= 1
        L += 1
    return L


def blocks_from_order_and_i(order, b, q, idx):
    k = b * q + b - 1
    blocks = []
    pos = (idx + 1) % k
    blk = 0
    d = 0
    while d < q:
        blk |= (1 << order[(pos + d) % k])
        d += 1
    blocks.append(blk)
    pos = (pos + q) % k
    m = 0
    while m < b - 1:
        blk = 0
        d = 0
        while d < q + 1:
            blk |= (1 << order[(pos + d) % k])
            d += 1
        blocks.append(blk)
        pos = (pos + q + 1) % k
        m += 1
    return blocks


def is_cyclic_and_stats(P, Q, b):
    edges = 0
    adj = [[] for _ in range(2 * b)]
    i = 0
    while i < b:
        j = 0
        while j < b:
            if (P[i] & Q[j]) != 0:
                adj[i].append(b + j)
                adj[b + j].append(i)
                edges += 1
            j += 1
        i += 1
    seen = [0] * (2 * b)
    comps = 0
    v = 0
    while v < 2 * b:
        if seen[v] == 0:
            comps += 1
            stack = [v]
            seen[v] = 1
            while len(stack) > 0:
                u = stack.pop()
                for w in adj[u]:
                    if seen[w] == 0:
                        seen[w] = 1
                        stack.append(w)
        v += 1
    return (edges > 2 * b - comps), edges, comps


def same_partition(P, Q):
    for x in P:
        found = 0
        for y in Q:
            if x == y:
                found = 1
                break
        if found == 0:
            return 0
    return 1


def count_valid_packings(b, q, forb):
    k = b * q + b - 1
    F_mask = 0
    f0 = k
    for e in forb:
        pe = (b * e) % k
        F_mask |= (1 << pe)
        if pe < f0:
            f0 = pe
    count = [0]

    def bt(pos, step, rem_q, cur_mask):
        if step == b - 1:
            if (cur_mask & F_mask) == F_mask:
                count[0] += 1
            return
        m = 0
        while m <= rem_q:
            nxt = (pos + 1 + b * m) % k
            bt(nxt, step + 1, rem_q - m, cur_mask | (1 << nxt))
            m += 1

    bt(f0, 1, q, 1 << f0)
    return count[0]


def check1_psi_and_rigidity(neg_mode):
    h = FNV_OFFSET
    total_arcs = 0
    total_comp = 0
    b = 3
    while b <= 6:
        q = 1
        while q <= 4:
            k = b * q + b - 1
            # Verify psi inverse and contiguous b-arcs for all i in 0..k-1
            i = 0
            while i < k:
                e_inv = ((q + 1) * ((b * i) % k)) % k
                if e_inv != i:
                    raise RuntimeError("psi inverse failed")
                s = (b * ((i + q) % k)) % k
                m = 0
                while m < b:
                    e = (i + q + m * (q + 1)) % k
                    pe = (b * e) % k
                    if pe != (s + m) % k:
                        raise RuntimeError("psi(T_i) not contiguous b-arc")
                    m += 1
                total_arcs += 1
                i += 1
            q += 1
        b += 1

    # Verify Sub-Block Rigidity Theorem on all ordered partitions of k into t parts (2 <= t <= b-1)
    # for b = 3..5, q = 2..3
    b = 3
    while b <= 5:
        q = 2
        while q <= 3:
            k = b * q + b - 1
            t = 2
            while t <= b - 1:
                # Generate all compositions a_0 + ... + a_{t-1} = k with a_r >= 1 (sorted non-decreasing)
                stack = [(k, t, 1, [])]
                while len(stack) > 0:
                    rem, parts, mn, cur = stack.pop()
                    if parts == 1:
                        if rem >= mn:
                            tup = cur + [rem]
                            forb = []
                            s = 0
                            for ai in tup:
                                s += ai
                                forb.append((s - 1) % k)
                            got = count_valid_packings(b, q, forb)
                            sum_d = 0
                            min_d = 999
                            expected = 1
                            for ai in tup:
                                dr = ai // (q + 1)
                                cr = ai % (q + 1)
                                sum_d += dr
                                if dr < min_d:
                                    min_d = dr
                                expected *= binom(cr + dr - 1, dr - 1)
                            if min_d == 0 or sum_d < b - 1:
                                expected = 0
                            if neg_mode == 1 and b == 5 and q == 3 and t == 3 and tup == [6, 6, 7]:
                                expected = 1
                            if got != expected:
                                raise RuntimeError("subblock rigidity mismatch")
                            total_comp += 1
                            h = fnv_mix(h, b * 10000 + q * 1000 + t * 100 + got)
                    else:
                        x = rem // parts
                        while x >= mn:
                            stack.append((rem - x, parts - 1, x, cur + [x]))
                            x -= 1
                t += 1
            q += 1
        b += 1

    h = fnv_mix(h, total_arcs)
    h = fnv_mix(h, total_comp)
    print("CHECK 1 PASS: psi_arcs=" + str(total_arcs) + " rigidity_compositions=" + str(total_comp) + " hash=" + format(h, "016x"))
    return h


def check2_caseA_universal_forest(neg_mode):
    h = FNV_OFFSET
    tot = 0
    b = 3
    while b <= 8:
        q = 1
        while q <= 4:
            k = b * q + b - 1
            O1 = list(range(k))
            a0 = q + 2
            while a0 <= k - (q + 2):
                if (a0 % (q + 1)) != 0:
                    d0 = a0 // (q + 1)
                    a1 = q + 2
                    while a1 <= k - a0:
                        if (a1 % (q + 1)) != 0:
                            d1 = a1 // (q + 1)
                            O2 = [O1[a0 - 1]] + O1[:a0 - 1] + [O1[a0 + a1 - 1]] + O1[a0:a0 + a1 - 1] + O1[a0 + a1:]
                            u = 0
                            while u < d0:
                                i_P = a0 - 1 - (u + 1) * (q + 1)
                                P = blocks_from_order_and_i(O1, b, q, i_P)
                                v = 0
                                while v < d1:
                                    i_Q = a0 + v * (q + 1)
                                    if neg_mode == 2 and b == 4 and q == 2 and a0 == 4 and a1 == 4 and u == 0 and v == 0:
                                        i_Q = (i_Q + 1) % k
                                    Q = blocks_from_order_and_i(O2, b, q, i_Q)
                                    cyc, ed, cp = is_cyclic_and_stats(P, Q, b)
                                    if cyc or same_partition(P, Q) == 1:
                                        raise RuntimeError("Case A forest violated")
                                    tot += 1
                                    h = fnv_mix(h, b * 10000 + ed * 100 + cp)
                                    v += 1
                                u += 1
                        a1 += 1
                a0 += 1
            q += 1
        b += 1
    h = fnv_mix(h, tot)
    print("CHECK 2 PASS: caseA_forests=" + str(tot) + "/" + str(tot) + " hash=" + format(h, "016x"))
    return h


def check3_caseB_H1_H2_forests(neg_mode):
    h = FNV_OFFSET
    tot1 = 0
    tot2 = 0
    b = 4
    while b <= 9:
        q = 1
        while q <= 5:
            k = b * q + b - 1
            d = 1
            while d <= b - 2:
                m = b - 1 - d
                base = m * (q + 1)
                O0 = list(range(k))
                last = O0[base:]
                O1 = O0[:base] + last[1:] + [last[0]]
                tail_rev = []
                r = m - 1
                while r >= 0:
                    ch = O0[r * (q + 1):(r + 1) * (q + 1)]
                    p = len(ch) - 1
                    while p >= 0:
                        tail_rev.append(ch[p])
                        p -= 1
                    r -= 1
                R1 = last[1:] + [last[0]] + tail_rev
                # H1: 0 <= u <= w <= d - 1
                u = 0
                while u < d:
                    P = blocks_from_order_and_i(O0, b, q, base + u * (q + 1))
                    w = u
                    while w < d:
                        idx_Q = w * (q + 1) + q - 1
                        if neg_mode == 3 and b == 5 and q == 2 and d == 2 and u == 0 and w == 0:
                            idx_Q = 0
                        Q = blocks_from_order_and_i(R1, b, q, idx_Q)
                        cyc, ed, cp = is_cyclic_and_stats(P, Q, b)
                        if cyc or same_partition(P, Q) == 1:
                            raise RuntimeError("Case B H1 forest violated")
                        tot1 += 1
                        h = fnv_mix(h, b * 10000 + ed * 100 + cp)
                        w += 1
                    u += 1
                # H2: 0 <= w < u <= d - 1
                u = 1
                while u < d:
                    P = blocks_from_order_and_i(O0, b, q, base + u * (q + 1))
                    w = 0
                    while w < u:
                        Q = blocks_from_order_and_i(O1, b, q, base + w * (q + 1))
                        cyc, ed, cp = is_cyclic_and_stats(P, Q, b)
                        if cyc or same_partition(P, Q) == 1:
                            raise RuntimeError("Case B H2 forest violated")
                        tot2 += 1
                        h = fnv_mix(h, b * 10000 + ed * 100 + cp + 50)
                        w += 1
                    u += 1
                d += 1
            q += 1
        b += 1
    h = fnv_mix(h, tot1)
    h = fnv_mix(h, tot2)
    print("CHECK 3 PASS: caseB_H1=" + str(tot1) + "/" + str(tot1) + " caseB_H2=" + str(tot2) + "/" + str(tot2) + " hash=" + format(h, "016x"))
    return h


def exact_S_lt_one(b, q):
    k = b * q + b - 1
    w_b = fact(b - 1) * fact(q) * (fact(q + 1) ** (b - 1))
    # Compute sum_{t=2}^{b-1} num_t / den_t < 1 in exact integer arithmetic!
    tot_num = 0
    tot_den = 1
    t = 2
    while t <= b - 1:
        Q_t = k // t
        rho_t = k % t
        mu_t = fact(t - 1) * (fact(Q_t) ** (t - rho_t)) * (fact(Q_t + 1) ** rho_t)
        L = 2 if b == 3 else (4 if t - 1 < 4 else t - 1)
        nt = L * Q_t * (q + 2) * w_b
        dt = mu_t
        tot_num = tot_num * dt + nt * tot_den
        tot_den = tot_den * dt
        t += 1
    return (1 if tot_num < tot_den else 0)


def check4_thresholds_and_identities():
    h = FNV_OFFSET
    expected_q0 = {
        3: 5, 4: 7, 5: 7, 6: 8, 7: 8,
        8: 9, 9: 9, 10: 10, 11: 10, 12: 10
    }
    verified_pairs = 0
    b = 3
    while b <= 12:
        q0 = expected_q0[b]
        L_log = ceil_log2(b)
        q_univ = 5 * L_log + 5
        # Verify q0 - 1 has S_b >= 1
        if exact_S_lt_one(b, q0 - 1) != 0:
            raise RuntimeError("q0 not minimal")
        # Verify EVERY q in [q0, q_univ] has S_b(q) < 1!
        q = q0
        while q <= q_univ:
            if exact_S_lt_one(b, q) != 1:
                raise RuntimeError("S_b(q) >= 1 above threshold")
            verified_pairs += 1
            h = fnv_mix(h, b * 1000 + q)
            q += 1
        # Verify exact mu_{b-1} / w_b = (q+2)^q / ((b-1)*q!) for all 1 <= q <= b - 1
        q = 1
        while q <= b - 1:
            k = b * q + b - 1
            w_b = fact(b - 1) * fact(q) * (fact(q + 1) ** (b - 1))
            Q = k // (b - 1)
            r = k % (b - 1)
            mu = fact(b - 2) * (fact(Q) ** (b - 1 - r)) * (fact(Q + 1) ** r)
            if mu * (b - 1) * fact(q) != w_b * ((q + 2) ** q):
                raise RuntimeError("exact mu_{b-1}/w_b identity failed")
            q += 1
        b += 1

    # Verify closed-form universal bound 2^(q+2) > 2^(4L) * (q+2)^2 for L=2..30
    L = 2
    while L <= 30:
        q = 5 * L + 5
        if not ((1 << (q + 2)) > (1 << (4 * L)) * (q + 2) * (q + 2)):
            raise RuntimeError("universal closed-form bound failed")
        h = fnv_mix(h, L * 1000 + q)
        L += 1

    h = fnv_mix(h, verified_pairs)
    print("CHECK 4 PASS: exact_threshold_grid=" + str(verified_pairs) + " b=3..12_q0_certified hash=" + format(h, "016x"))
    return h


def check5_canonical_match():
    h = FNV_OFFSET
    matched = 0
    b = 3
    while b <= 10:
        q = 1
        while q <= 6:
            k = b * q + b - 1
            # Canonical construction N_b(k) = prod_{i=1}^{b-1} binom(R_i - 1, s_i - 1)
            # s_1 = q, s_2 = ... = s_b = q + 1
            R = k
            N_b = 1
            i = 1
            while i <= b - 1:
                si = q if i == 1 else (q + 1)
                N_b *= binom(R - 1, si - 1)
                R -= si
                i += 1
            # Circular full-support bound U_{b, b-1}(q) = q * (k - 1)! / ((b-1)! * q! * (q+1)!^{b-1})
            w_b = fact(b - 1) * fact(q) * (fact(q + 1) ** (b - 1))
            num = q * fact(k - 1)
            if num != N_b * w_b:
                raise RuntimeError("U_{b,b-1}(q) != N_b(k)")
            matched += 1
            h = fnv_mix(h, (N_b & MASK64))
            q += 1
        b += 1
    h = fnv_mix(h, matched)
    print("CHECK 5 PASS: canonical_U_equals_N=" + str(matched) + "/" + str(matched) + " hash=" + format(h, "016x"))
    return h


def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    h1 = check1_psi_and_rigidity(neg_mode)
    h2 = check2_caseA_universal_forest(neg_mode)
    h3 = check3_caseB_H1_H2_forests(neg_mode)
    h4 = check4_thresholds_and_identities()
    h5 = check5_canonical_match()
    tot = FNV_OFFSET
    tot = fnv_mix(tot, h1)
    tot = fnv_mix(tot, h2)
    tot = fnv_mix(tot, h3)
    tot = fnv_mix(tot, h4)
    tot = fnv_mix(tot, h5)
    print("TOTAL_FNV1A_64=" + format(tot, "016x"))
    print("ALL_5_CHECKS_PASS")


if __name__ == "__main__":
    main()

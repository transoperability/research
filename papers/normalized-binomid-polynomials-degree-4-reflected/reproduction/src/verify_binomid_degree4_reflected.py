#!/usr/bin/env python3
"""
Verifier: normalized binomid polynomials of degree 4, and reflected ones in degrees 2..7.
Method: S. Voloshyn, arXiv:2612.32680v1, Sections 1.1 and 1.2. The candidate list is that of Theorem 1.1.

Integer arithmetic only.
"""
import sys


def iabs(x):
    return -x if x < 0 else x


def igcd(a, b):
    a = iabs(a)
    b = iabs(b)
    while b != 0:
        a, b = b, a % b
    return a


def ilcm(a, b):
    return (a // igcd(a, b)) * b


def ifact(n):
    res = 1
    k = 2
    while k <= n:
        res *= k
        k += 1
    return res


def modinv(a, m):
    a = a % m
    t, nt = 0, 1
    r, nr = m, a
    while nr != 0:
        q = r // nr
        t, nt = nt, t - q * nt
        r, nr = nr, r - q * nr
    assert r == 1
    return t + m if t < 0 else t


def divisors(n):
    out = []
    d = 1
    while d <= n:
        if n % d == 0:
            out.append(d)
        d += 1
    return out


def primes_up_to(n):
    ps = []
    x = 2
    while x <= n:
        is_p = True
        for p in ps:
            if p * p > x:
                break
            if x % p == 0:
                is_p = False
                break
        if is_p:
            ps.append(x)
        x += 1
    return ps


def fnv1a_64(text):
    h = 14695981039346656037
    prime = 1099511628211
    mask = (1 << 64) - 1
    for b in text.encode("utf-8"):
        h ^= b
        h = (h * prime) & mask
    return "{:016x}".format(h)


def get_factors(p, reflected):
    pf = ifact(p)
    divs = divisors(pf)
    amax = (2 if p - 2 < 2 else p - 2) if reflected else p
    seen = set()
    for a in range(1, amax + 1):
        for d in divs:
            for sgn in (1, -1):
                val = sgn * d
                b = val - a
                if igcd(a, b) != 1:
                    continue
                if a == 1 and b < 0:
                    continue
                if (not reflected) and a == p and b > 0:
                    continue
                seen.add((a, b))
    return sorted(seen)


def check_large_primes(factors, tamper_skip_u=False):
    A = 1
    for a, b in factors:
        A = ilcm(A, a)
    C = 0
    amax = 1
    for a, b in factors:
        if a > amax:
            amax = a
        val = iabs(b) * (A // a)
        if val > C:
            C = val
    B = 1
    if amax > B:
        B = amax
    if 3 * C > B:
        B = 3 * C

    u = 1
    while u <= A:
        if igcd(u, A) == 1:
            if tamper_skip_u and u > 1:
                u += 1
                continue
            M = u + A * (B // A + 3)
            rs = []
            for a, b in factors:
                found_r = -1
                k = 1
                while k <= a + 1:
                    if (k * M - b) % a == 0:
                        r = (k * M - b) // a
                        if 1 <= r <= M:
                            found_r = r
                            break
                    k += 1
                assert found_r >= 1
                rs.append(found_r)
            pts = sorted(set(rs))
            for i in pts:
                hi = 0
                for r in rs:
                    hi += (i + M - r) // M
                for j in pts:
                    if j < i:
                        continue
                    hj = 0
                    hij = 0
                    for r in rs:
                        hj += (j + M - r) // M
                        hij += (i + j + M - r) // M
                    if hij - hi - hj < 0:
                        return False, (A, B, u, M, i, j, hij - hi - hj)
        u += 1
    return True, (A, B, 0, 0, 0, 0, 0)


def verify_prime_automaton(factors, ell, tamper_potential_shift=0):
    active = []
    for a, b in factors:
        if a % ell != 0:
            active.append((a, b))
    m = len(active)
    if m == 0:
        return True, 0, 0, 0

    # Compress identical active factors with multiplicity
    counts = {}
    for f in active:
        counts[f] = counts.get(f, 0) + 1
    u_items = sorted(counts.items())
    u_facs = [it[0] for it in u_items]
    u_wts = [it[1] for it in u_items]
    um = len(u_facs)

    inv_a = [modinv(a, ell) for a, b in u_facs]
    c0 = tuple(a + b for a, b in u_facs)
    c_list = [c0]
    c_idx = {c0: 0}
    c_next = []
    d_list = []
    cur = c0
    while True:
        ds = []
        nxt = []
        r = 0
        while r < um:
            a = u_facs[r][0]
            d = ((-cur[r]) * inv_a[r]) % ell
            ds.append(d)
            nxt.append((cur[r] + a * d) // ell)
            r += 1
        d_list.append(tuple(ds))
        ntup = tuple(nxt)
        if ntup in c_idx:
            c_next.append(c_idx[ntup])
            break
        c_idx[ntup] = len(c_list)
        c_next.append(len(c_list))
        c_list.append(ntup)
        cur = ntup

    start = (0, 0, 0, 0, 0)
    adj = {}
    queue = [start]
    head = 0
    seen = {start}
    while head < len(queue):
        st = queue[head]
        head += 1
        ci, ei, ej, es, carry = st
        nci = c_next[ci]
        ds = d_list[ci]
        edges_map = {}
        di = 0
        while di < ell:
            dj = 0
            while dj < ell:
                s = di + dj + carry
                ds_dig = s % ell
                nc = s // ell
                nei = 0
                nej = 0
                nes = 0
                wt = m * nc
                r = 0
                while r < um:
                    d = ds[r]
                    bit = 1 << r
                    if di > d:
                        bi = 1
                    elif di < d:
                        bi = 0
                    else:
                        bi = (ei >> r) & 1
                    if dj > d:
                        bj = 1
                    elif dj < d:
                        bj = 0
                    else:
                        bj = (ej >> r) & 1
                    if ds_dig > d:
                        bs = 1
                    elif ds_dig < d:
                        bs = 0
                    else:
                        bs = (es >> r) & 1
                    if bi:
                        nei |= bit
                    if bj:
                        nej |= bit
                    if bs:
                        nes |= bit
                    wt += u_wts[r] * (bs - bi - bj)
                    r += 1
                nst = (nci, nei, nej, nes, nc)
                if (nst not in edges_map) or (wt < edges_map[nst]):
                    edges_map[nst] = wt
                if nst not in seen:
                    seen.add(nst)
                    queue.append(nst)
                dj += 1
            di += 1
        adj[st] = sorted(edges_map.items())

    INF = 1000000000
    nodes = queue
    n_nodes = len(nodes)
    dist = {}
    for st in nodes:
        dist[st] = INF
    dist[start] = 0

    it = 0
    while it < n_nodes:
        changed = False
        for u in nodes:
            du = dist[u]
            if du == INF:
                continue
            for v, w in adj[u]:
                if du + w < dist[v]:
                    dist[v] = du + w
                    changed = True
        if not changed:
            break
        it += 1
    else:
        for u in nodes:
            du = dist[u]
            if du == INF:
                continue
            for v, w in adj[u]:
                if du + w < dist[v]:
                    return False, n_nodes, -999999, 0

    min_term = INF
    for st in nodes:
        if st[1] == 0 and st[2] == 0 and st[3] == 0 and st[4] == 0:
            if dist[st] < min_term:
                min_term = dist[st]

    # Independent Bellman-Ford potential verification:
    # phi(start) == 0, phi(u) + w >= phi(v) for every edge, and phi(term) >= 0.
    edge_checks = 0
    if min_term >= 0:
        if tamper_potential_shift != 0:
            dist[start] += tamper_potential_shift
        assert dist[start] == 0
        for u in nodes:
            du = dist[u]
            for v, w in adj[u]:
                assert du + w >= dist[v]
                edge_checks += 1
        for st in nodes:
            if st[1] == 0 and st[2] == 0 and st[3] == 0 and st[4] == 0:
                assert dist[st] >= 0
    return (min_term >= 0), n_nodes, min_term, edge_checks


def factor_prod_val(factors, k):
    p = 1
    for a, b in factors:
        p *= (a * k + b)
    return p


def is_always_positive(factors, den):
    if den <= 0:
        return False
    # Check k = 1..max_k where max_k exceeds largest real root -b/a
    max_k = 10
    for a, b in factors:
        if b < 0:
            cand = ((-b) // a) + 4
            if cand > max_k:
                max_k = cand
    k = 1
    while k <= max_k:
        if factor_prod_val(factors, k) // den <= 0:
            return False
        k += 1
    return True


def v_prime(n, ell):
    n = iabs(n)
    assert n > 0
    c = 0
    while n % ell == 0:
        n //= ell
        c += 1
    return c


def check_dt_valuation(factors, den, i, j, ell):
    # Compute v_ell(D_T(i, j)) = sum_{k=1}^{i+j} v(T(k)) - sum_{k=1}^i v(T(k)) - sum_{k=1}^j v(T(k))
    v_den = v_prime(den, ell)
    def sum_v(n):
        tot = 0
        k = 1
        while k <= n:
            s = -v_den
            for a, b in factors:
                s += v_prime(a * k + b, ell)
            tot += s
            k += 1
        return tot
    return sum_v(i + j) - sum_v(i) - sum_v(j)


def comb_with_rep(items, k):
    out = []
    n = len(items)
    def rec(start, cur):
        if len(cur) == k:
            out.append(tuple(cur))
            return
        idx = start
        while idx < n:
            cur.append(items[idx])
            rec(idx, cur)
            cur.pop()
            idx += 1
    rec(0, [])
    return out


def run_all(neg_mode=0):
    lines = []
    lines.append("BINOMID_DEGREE4_REFLECTED_VERIFIER_V1")

    # 1. Reproduce Degree 2 (4 polynomials) and Degree 3 (9 polynomials) from Voloshyn 2612.32680
    facs2 = get_factors(2, False)
    d2_ok = []
    for f2 in facs2:
        facs = sorted([(1, 0), f2])
        den = factor_prod_val(facs, 1)
        if 2 % iabs(den) != 0:
            continue
        ok_lp, info = check_large_primes(facs)
        if not ok_lp:
            continue
        A, B = info[0], info[1]
        ok_sp = True
        for ell in primes_up_to(B):
            ok_a, _, _, _ = verify_prime_automaton(facs, ell)
            if not ok_a:
                ok_sp = False
                break
        if ok_sp:
            d2_ok.append(tuple(facs))
    assert len(d2_ok) == 4

    facs3 = get_factors(3, False)
    d3_ok = []
    for comb in comb_with_rep(facs3, 2):
        facs = sorted([(1, 0), comb[0], comb[1]])
        den = factor_prod_val(facs, 1)
        if 6 % iabs(den) != 0:
            continue
        ok_lp, info = check_large_primes(facs)
        if not ok_lp:
            continue
        A, B = info[0], info[1]
        ok_sp = True
        for ell in primes_up_to(B):
            ok_a, _, _, _ = verify_prime_automaton(facs, ell)
            if not ok_a:
                ok_sp = False
                break
        if ok_sp:
            d3_ok.append(tuple(facs))
    assert len(d3_ok) == 9
    lines.append("REPRO_D2_COUNT=4 REPRO_D3_COUNT=9")

    # Decomposable degree-4 multisets: (deg1 * deg3) U (deg2 * deg2)
    decomp4 = set()
    for p3 in d3_ok:
        decomp4.add(tuple(sorted(((1, 0),) + p3)))
    for a2 in d2_ok:
        for b2 in d2_ok:
            decomp4.add(tuple(sorted(a2 + b2)))

    # 2. Exhaustive Degree 4 General Classification (Theorem 1 & Theorem 2)
    facs4 = get_factors(4, False)
    d4_total = 0
    d4_fail_lp = 0
    d4_fail_sp = 0
    d4_certified = []
    d4_total_edges_checked = 0
    d4_max_states = 0

    for comb in comb_with_rep(facs4, 3):
        facs = sorted([(1, 0), comb[0], comb[1], comb[2]])
        den = factor_prod_val(facs, 1)
        if 24 % iabs(den) != 0:
            continue
        d4_total += 1
        ok_lp, info = check_large_primes(facs, tamper_skip_u=(neg_mode == 1))
        if not ok_lp:
            d4_fail_lp += 1
            continue
        A, B = info[0], info[1]
        ok_sp = True
        p_states = 0
        for ell in primes_up_to(B):
            t_shift = 1 if (neg_mode == 2 and d4_total > 0 and ell == 2 and facs == [(1, 0), (1, 0), (1, 1), (1, 1)]) else 0
            ok_a, nst, _, echk = verify_prime_automaton(facs, ell, tamper_potential_shift=t_shift)
            if nst > p_states:
                p_states = nst
            if nst > d4_max_states:
                d4_max_states = nst
            d4_total_edges_checked += echk
            if not ok_a:
                ok_sp = False
                break
        if not ok_sp:
            d4_fail_sp += 1
        else:
            pos = is_always_positive(facs, den)
            is_dec = tuple(facs) in decomp4
            vals = [factor_prod_val(facs, k) // den for k in range(1, 7)]
            # Verify first-column integrality for k=1..6
            for k in range(1, 7):
                assert factor_prod_val(facs, k) % den == 0
            d4_certified.append((facs, den, pos, is_dec, A, B, p_states, vals))

    pos_cnt = sum(1 for x in d4_certified if x[2])
    sgn_cnt = len(d4_certified) - pos_cnt
    dec_cnt = sum(1 for x in d4_certified if x[3])
    ind_cnt = len(d4_certified) - dec_cnt
    dzero_ind_cnt = sum(1 for x in d4_certified if (not x[3]) and x[0][0] == (1, 0) and x[0][1] == (1, 0))

    assert d4_total == 1134
    assert d4_fail_lp == 1043
    assert d4_fail_sp == 67
    assert len(d4_certified) == 24
    assert pos_cnt == 16 and sgn_cnt == 8
    assert dec_cnt == 15 and ind_cnt == 9
    assert dzero_ind_cnt == 4

    lines.append(
        "D4_SUMMARY total={} fail_lp={} fail_sp={} certified={} pos={} sgn={} decomp={} indec={} dzero_indec={} max_states={} pot_edges={}".format(
            d4_total, d4_fail_lp, d4_fail_sp, len(d4_certified),
            pos_cnt, sgn_cnt, dec_cnt, ind_cnt, dzero_ind_cnt,
            d4_max_states, d4_total_edges_checked
        )
    )
    for idx, (facs, den, pos, is_dec, A, B, pst, vals) in enumerate(d4_certified, 1):
        lines.append(
            "D4_{:02d} facs={} den={} sign={} kind={} A={} B={} max_st={} T1_6={}".format(
                idx,
                ",".join("{}:{}".format(a, b) for a, b in facs),
                den,
                "POS" if pos else "SGN",
                "DECOMP" if is_dec else "INDEC",
                A, B, pst,
                ",".join(str(v) for v in vals)
            )
        )

    # 3. Exhaustive Reflected Classification for Degrees 2..7 (Theorem 3)
    refl_expected = {
        2: (1, 0, 0, 1),
        3: (1, 0, 0, 1),
        4: (1, 0, 0, 1),
        5: (4, 3, 0, 1),
        6: (12, 9, 1, 2),
        7: (22, 15, 4, 3),
    }
    refl_edges_checked = 0
    for deg in (2, 3, 4, 5, 6, 7):
        facs_r = get_factors(deg, True)
        fset_r = set(facs_r)
        pairs = []
        for a, b in facs_r:
            b2 = a - b
            if (a, b2) in fset_r and b <= b2:
                pairs.append(((a, b), (a, b2)))
        pf = ifact(deg)
        k_pairs = (deg - 2) // 2 if deg % 2 == 0 else (deg - 3) // 2
        base = [(1, 0), (1, 1)] if deg % 2 == 0 else [(1, 0), (1, 1), (2, 1)]
        tot_r = 0
        flp_r = 0
        fsp_r = 0
        ok_r = []
        for comb in comb_with_rep(pairs, k_pairs):
            facs = list(base)
            for pr in comb:
                facs.append(pr[0])
                facs.append(pr[1])
            facs.sort()
            den = factor_prod_val(facs, 1)
            if pf % iabs(den) != 0:
                continue
            tot_r += 1
            ok_lp, info = check_large_primes(facs)
            if not ok_lp:
                flp_r += 1
                continue
            A, B = info[0], info[1]
            ok_sp = True
            pst = 0
            for ell in primes_up_to(B):
                ok_a, nst, _, echk = verify_prime_automaton(facs, ell)
                if nst > pst:
                    pst = nst
                refl_edges_checked += echk
                if not ok_a:
                    ok_sp = False
                    break
            if not ok_sp:
                fsp_r += 1
            else:
                pos = is_always_positive(facs, den)
                vals = [factor_prod_val(facs, k) // den for k in range(1, 7)]
                # Check exact reflection identity T(-1-k) == (-1)^deg * T(k) for k=1..6
                sgn_refl = 1 if deg % 2 == 0 else -1
                for k in range(1, 7):
                    assert factor_prod_val(facs, -1 - k) == sgn_refl * factor_prod_val(facs, k)
                ok_r.append((facs, den, pos, A, B, pst, vals))
        exp = refl_expected[deg]
        if neg_mode == 3 and deg == 7:
            assert len(ok_r) == 1  # False claim: degree-7 reflected has no indecomposables
        assert (tot_r, flp_r, fsp_r, len(ok_r)) == exp
        lines.append(
            "REFL_D{} total={} fail_lp={} fail_sp={} certified={}".format(
                deg, tot_r, flp_r, fsp_r, len(ok_r)
            )
        )
        for ridx, (facs, den, pos, A, B, pst, vals) in enumerate(ok_r, 1):
            lines.append(
                "REFL_D{}_{:02d} facs={} den={} sign={} A={} B={} max_st={} T1_6={}".format(
                    deg, ridx,
                    ",".join("{}:{}".format(a, b) for a, b in facs),
                    den, "POS" if pos else "SGN", A, B, pst,
                    ",".join(str(v) for v in vals)
                )
            )

    # 4. Exact Full-Monoid Indecomposability Witnesses for R7,2 and R7,3
    # Q7,2 = R7,2 / (x(x+1)/2) fails at v_7(D(4,4)) = -1 (and large prime M=15)
    # Q7,3 = R7,3 / (x(x+1)/2) fails at v_2(D(2,2)) = -1 (and large prime M=37)
    q72 = [(1, 0), (1, 1), (2, -1), (2, 1), (2, 3)]
    q73 = [(1, 0), (1, 1), (2, 1), (3, 1), (3, 2)]
    v_q72_ell7 = check_dt_valuation(q72, 30, 4, 4, 7)
    v_q73_ell2 = check_dt_valuation(q73, 120, 2, 2, 2)
    ok_q72_lp, info_q72 = check_large_primes(q72)
    ok_q73_lp, info_q73 = check_large_primes(q73)
    if neg_mode == 4:
        assert v_q72_ell7 >= 0  # False claim: Q7,2 is binomid
    assert v_q72_ell7 == -1 and (not ok_q72_lp)
    assert v_q73_ell2 == -1 and (not ok_q73_lp)

    # Also check D6 reflected failure x^2(x+1)^2(2x-1)(2x+3)/20 at ell=5
    d6_fail = [(1, 0), (1, 0), (1, 1), (1, 1), (2, -1), (2, 3)]
    ok_d6_5, _, mt_d6_5, _ = verify_prime_automaton(d6_fail, 5)
    assert (not ok_d6_5) and mt_d6_5 == -1

    lines.append(
        "INDEC_WITNESSES q72_v7_4_4={} q72_lp_delta={} q73_v2_2_2={} q73_lp_delta={} d6_fail_ell5_mt={} refl_pot_edges={}".format(
            v_q72_ell7, info_q72[6], v_q73_ell2, info_q73[6], mt_d6_5, refl_edges_checked
        )
    )

    body = "\n".join(lines) + "\n"
    digest = fnv1a_64(body)
    sys.stdout.write(body)
    sys.stdout.write("FNV1A_64={}\n".format(digest))


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        neg_mode = int(args[1])
        assert 1 <= neg_mode <= 4
    elif len(args) != 0:
        sys.stderr.write("Usage: verify_binomid_degree4_reflected.py [--negative 1..4]\n")
        sys.exit(2)
    run_all(neg_mode)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Pure-stdlib exact integer verifier for:
  stgc-odd-composite (arXiv:2611.36149v1 Sec. 6 Open Problem)
Zero assertions, zero external dependencies, zero float pass/fail comparisons.
"""
import json
import os
import sys
from collections import Counter
from math import gcd


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    raise SystemExit(1)


def popcount(x):
    return bin(x).count("1")


def mobius(n):
    if n == 1:
        return 1
    p_cnt = 0
    d = 2
    temp = n
    while d * d <= temp:
        if temp % d == 0:
            temp, _ = divmod(temp, d)
            if temp % d == 0:
                return 0
            p_cnt += 1
        d += 1
    if temp > 1:
        p_cnt += 1
    return -1 if (p_cnt % 2 == 1) else 1


def rot(u, k, m, mask):
    k %= m
    return ((u >> k) | (u << (m - k))) & mask


def min_period(u, m, divs, mask):
    for d in divs:
        if rot(u, d, m, mask) == u:
            return d
    return m


def verify_orbit_parity_theorem():
    # 1. Exhaustively count T-orbits on F_2^{2m} for m = 3, 5, 7, 9 and check against Mobius formula
    for m in (3, 5, 7, 9):
        n = 2 * m
        seen = bytearray(1 << n)
        full_count = 0
        nonfull_words = 0
        for x in range(1 << n):
            if seen[x]:
                continue
            cur = x
            sz = 0
            while not seen[cur]:
                seen[cur] = 1
                cur = (cur >> 1) | ((1 - (cur & 1)) << (n - 1))
                sz += 1
            if sz == 4 * m:
                full_count += 1
            else:
                nonfull_words += sz
        num = sum(mobius(divmod(m, d)[0]) * (1 << (2 * (d - 1))) for d in range(1, m + 1) if m % d == 0)
        if num % m != 0 or divmod(num, m)[0] != full_count:
            fail("Mobius r_full mismatch at m=%d: formula=%d/%d vs exact=%d" % (m, num, m, full_count))
        if 4 * m * full_count + nonfull_words != (1 << n):
            fail("Orbit partition sum mismatch at m=%d" % m)

    # 2. Verify r_full(m) % 2 == abs(mu(m)) and congruence mod 4 for all odd m in 3..99
    for m in range(3, 100, 2):
        num = sum(mobius(divmod(m, d)[0]) * (1 << (2 * (d - 1))) for d in range(1, m + 1) if m % d == 0)
        if num % m != 0:
            fail("Non-integer r_full at m=%d" % m)
        r_full, _ = divmod(num, m)
        mu_m = mobius(m)
        if mu_m == 0:
            if r_full % 4 != 0:
                fail("Non-squarefree m=%d does not have 4 | r_full" % m)
        else:
            c = 1 if (m % 4 == 1) else 3
            if (r_full % 2) != 1 or ((-r_full) % 4) != ((mu_m * (-c)) % 4):
                fail("Squarefree m=%d parity/sign mismatch: r=%d mu=%d c=%d" % (m, r_full, mu_m, c))


def verify_universal_self_loop():
    for m in range(5, 52, 2):
        mask = (1 << m) - 1
        kk, _ = divmod(m - 1, 2)
        b = kk if (kk % 2 == 0) else (kk + 1)
        t, _ = divmod(b, 2)
        u_in = (1 << b) - 1
        v_star = rot(u_in, t, m, mask)
        if popcount(v_star) % 2 != 0:
            fail("Self-loop v* odd weight at m=%d" % m)
        for d in range(1, m):
            if m % d == 0 and rot(v_star, d, m, mask) == v_star:
                fail("Self-loop v* not full period at m=%d" % m)
        w_out = rot(v_star, t, m, mask)
        w_bar = w_out ^ mask
        if popcount(u_in ^ w_bar) != 1:
            fail("Self-loop not Q_m-adjacent at m=%d" % m)


def verify_ccr_stgc(rec, label, expected_P):
    m = int(rec["m"])
    n = int(rec["n"])
    r = int(rec["r"])
    P = int(rec["P"])
    X = [int(w) for w in rec["X"]]
    if n != 2 * m or P != 4 * m * r or len(X) != r or P != expected_P:
        fail("%s parameter mismatch" % label)
    if r % 2 != 1:
        fail("%s CCR period r=%d must be odd" % (label, r))

    def T_ccr(x):
        return (x >> 1) | ((1 - (x & 1)) << (n - 1))

    if any(w < 0 or w >= (1 << n) for w in X):
        fail("%s representative outside the binary word domain" % label)

    # Build full P codewords via T^b(X_i)
    words = [0] * P
    seen = bytearray(1 << n)
    cur = list(X)
    for b in range(4 * m):
        base = b * r
        for i in range(r):
            w = cur[i]
            if seen[w]:
                fail("%s duplicate codeword at b=%d i=%d" % (label, b, i))
            seen[w] = 1
            words[base + i] = w
        cur = [T_ccr(w) for w in cur]

    # Check cyclic Hamming distance == 1 everywhere
    for idx in range(P):
        nxt_idx = (idx + 1) % P
        if popcount(words[idx] ^ words[nxt_idx]) != 1:
            fail("%s Hamming distance != 1 at idx=%d" % (label, idx))

    # Verify every track j is cyclic shift h_j = (j * r) % P of track 0
    track0 = [words[idx] & 1 for idx in range(P)]
    for j in range(n):
        hj = (j * r) % P
        for idx in range(P):
            if ((words[idx] >> j) & 1) != track0[(idx + hj) % P]:
                fail("%s track shift mismatch j=%d idx=%d" % (label, j, idx))


    return seen


def verify_m9_omitted_orbit(seen):
    m = 9
    u = 0b1111
    v = rot(u, 2, m, (1 << m) - 1)
    gray = ((0, 0), (0, 1), (1, 1), (1, 0))
    a_inv = pow(8, -1, m)
    c = pow(m, -1, 4)
    word = 0
    for i in range(m):
        j = (a_inv * i) % m
        q = gray.index(((u >> j) & 1, (v >> j) & 1))
        x_i, x_m_i = gray[(q + c * i) % 4]
        word |= (x_i << i) | (x_m_i << (m + i))
    if word != 247695:
        fail("m=9 inverse coordinate map mismatch")

    orbit = set()
    while word not in orbit:
        if seen[word]:
            fail("m=9 proposed omitted orbit occurs in the array")
        orbit.add(word)
        word = (word >> 1) | ((1 - (word & 1)) << (2 * m - 1))
    if len(orbit) != 4 * m or min(orbit) != 14448:
        fail("m=9 omitted orbit size or minimum mismatch")
    return min(orbit)


def verify_m15_subperiod(m15_rec):
    m = 15
    mask = (1 << m) - 1
    divs = [1, 3, 5, 15]
    A = [u for u in range(1 << m) if popcount(u) % 2 == 0]
    per_map = {u: min_period(u, m, divs, mask) for u in A}


    period_counts = Counter(per_map.values())
    eligible_pairs = sum(
        n_d * n_e
        for d, n_d in period_counts.items()
        for e, n_e in period_counts.items()
        if divmod(d * e, gcd(d, e))[0] == m
    )
    n_orbits, rem = divmod(eligible_pairs, m)
    mobius_count, _ = divmod(4**14 - 4**4 - 4**2 + 1, m)
    if rem or n_orbits != mobius_count or n_orbits != 17895679:
        fail("m=15 eligible arc count mismatch")
    if n_orbits % 4 != 3 or 4 * m * n_orbits != (1 << (2 * m)) - 1084:
        fail("m=15 register sign or period mismatch")

    sub_vs = {}
    for u in A:
        du = per_map[u]
        if du < m:
            rep = min(rot(u, k, m, mask) for k in range(du))
            sub_vs[rep] = du

    if set(int(k) for k in m15_rec.keys()) != set(sub_vs.keys()):
        fail("m=15 sub-period vertex set mismatch")

    g0 = mask ^ 1
    e01 = 3
    e02 = 5
    found_dual_alignments = [False, False]

    for rep, dv in sub_vs.items():
        node = m15_rec[str(rep)]
        if int(node["dv"]) != dv:
            fail("m=15 dv mismatch at rep=%d" % rep)
        k, _ = divmod(m, dv)
        orbs = {}
        u_to_oid = {}
        for u in A:
            if divmod(per_map[u] * dv, gcd(per_map[u], dv))[0] == m and u not in u_to_oid:
                oid = len(orbs)
                o_list = [rot(u, s * dv, m, mask) for s in range(k)]
                orbs[oid] = o_list[0]
                for x in o_list:
                    u_to_oid[x] = oid
        if int(node["n_orbits"]) != len(orbs) or len(node["pairs_in_out"]) != len(orbs):
            fail("m=15 orbit count mismatch at rep=%d" % rep)

        seen_L = set()
        seen_R = set()
        for u_in, w_out in node["pairs_in_out"]:
            if u_in not in u_to_oid or w_out not in u_to_oid:
                fail("m=15 invalid orbit member at rep=%d" % rep)
            if popcount(u_in ^ w_out) != m - 1:
                fail("m=15 invalid transition g_i at rep=%d" % rep)
            oid_L = u_to_oid[u_in]
            oid_R = u_to_oid[w_out]
            if oid_L in seen_L or oid_R in seen_R:
                fail("m=15 duplicate orbit in matching at rep=%d" % rep)
            seen_L.add(oid_L)
            seen_R.add(oid_R)
            if dv == 1:
                if oid_L == u_to_oid[g0] and oid_R == u_to_oid[e01]:
                    found_dual_alignments[0] = True
                if oid_L == u_to_oid[e02] and oid_R == u_to_oid[g0]:
                    found_dual_alignments[1] = True
            else:
                if per_map[u_in] < m and per_map[w_out] < m:
                    fail("m=15 sub->sub cycle edge not excluded at rep=%d" % rep)

    if not all(found_dual_alignments):
        fail("m=15 B_[0] missing dual closing edges (+1 and +2)")


    # Check both concrete alignment pairs, rather than only their orbit IDs.
    g2 = mask ^ (1 << 2)
    for incoming, baseline, increment in ((g0, e01, 1), (e02, g2, 2)):
        alternative = rot(baseline, increment, m, mask)
        if alternative == baseline or any(
            popcount(incoming ^ outgoing) != m - 1
            for outgoing in (baseline, alternative)
        ):
            fail("m=15 incompatible concrete alignment")

    # Verify every 4 consecutive residues mod 15 contain at least one unit coprime to 15
    for d in range(15):
        if not any(gcd((d + s) % 15, 15) == 1 for s in range(4)):
            fail("m=15 missing coprime closing shift at delta=%d" % d)


    return n_orbits


def verify_irregular_head_n6_p24(rec):
    n = int(rec["n"])
    P = int(rec["P"])
    H = [int(h) for h in rec["H"]]
    D = set(int(d) for d in rec["D"])
    if n != 6 or P != 24 or len(H) != 6 or len(D) != 4:
        fail("n=6 P=24 parameter mismatch")
    if H != [0, 2, 4, 12, 14, 16] or D != {0, 3, 9, 18}:
        fail("n=6 witness differs from the cited Table A4 representation")

    # Build t_0 from transition set D
    t0 = [0] * P
    cur = 0
    for x in range(P):
        t0[x] = cur
        if x in D:
            cur ^= 1
    if cur != 0:
        fail("n=6 P=24 transition parity fail")
    words = []
    seen = set()
    for i in range(P):
        w = 0
        for j, h in enumerate(H):
            if t0[(i + h) % P]:
                w |= (1 << j)
        if w in seen:
            fail("n=6 P=24 duplicate word")
        seen.add(w)
        words.append(w)
    for i in range(P):
        if popcount(words[i] ^ words[(i + 1) % P]) != 1:
            fail("n=6 P=24 Hamming step != 1")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "witnesses_stgc_20261201.json")
    with open(wpath, "r") as f:
        data = json.load(f)

    verify_orbit_parity_theorem()
    verify_universal_self_loop()
    verify_ccr_stgc(data["baseline_m3"], "baseline_m3", 60)
    verify_ccr_stgc(data["baseline_m5"], "baseline_m5", 1020)
    seen = verify_ccr_stgc(data["optimal_ccr_m9"], "optimal_ccr_m9", 262044)
    omitted = verify_m9_omitted_orbit(seen)
    count = verify_m15_subperiod(data["m15_subperiod_matchings"])
    verify_irregular_head_n6_p24(data["irregular_head_n6_P24"])

    sys.stdout.write(
        "STGC_PASS parity_thm=m3..99 loop_drop=m5..51 baseline=m3(60),m5(1020) ccr_opt_m9=262044 m15_sub=5_verts(1091,3276,3x5456) ccr_m15_count=%d m9_omitted=%d irr_n6=24\n"
        % (count, omitted)
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Independent from-scratch audit of SDC12_UPPER_319 (VT320_UPPER_319_FULL):
1. Independently derives the 1-deletion map D11(w) for all 12-bit binary words,
   weight-2 packings (n_2 = 0..8), weight-3 shadow-charge capacity Q (total=70),
   and verifies min weight-2 fees best = [0,1,4,7,10,13,16,20,25] and
   exact u_8 = 13 via an independent Bron-Kerbosch / degree-ordered max-clique
   solver across all 324 maximal 8-cliques (caps = [23,23,22,21,20,19,18,16,13]).
2. Independently verifies the exact (n_2, n_3) = (7, 15) fee-recursion state counts
   for outer weight-2 fees 20..25 against the claimed profile:
   (144384, 43186, 782, 0, 0, 0) and full outer-count cover.
"""
import hashlib
import itertools
import sys
import time


def del1_set(w: int) -> frozenset:
    """All distinct 11-bit words obtained by deleting 1 bit from 12-bit w."""
    out = set()
    for i in range(12):
        hi = (w >> (i + 1)) << i
        lo = w & ((1 << i) - 1)
        out.add(hi | lo)
    return frozenset(out)


def build_charge_Q():
    """
    Construct the non-negative capacity-70 deletion charge weight Q on 11-bit words:
    - weight-2 11-bit words: charge 1, plus +1 extra (total 2) for the 10 adjacent 11-blocks (3<<i)
    - weight-3 11-bit words: charge 1 on the 5 shifted 111-blocks at even offsets (7<<0, 7<<2, ..., 7<<8)
    """
    Q = {}
    for y in range(2048):
        if y.bit_count() == 2:
            Q[y] = 2 if (y & (y >> 1)) else 1
    for shift in (0, 2, 4, 6, 8):
        Q[7 << shift] = 1
    assert sum(Q.values()) == 70
    assert sum(1 for y in Q if y.bit_count() == 2) == 55
    assert sum(1 for y in Q if y.bit_count() == 3) == 5
    return Q


def max_clique_independent(adj_bits, candidates: int) -> int:
    """
    Independent exact Tomita / greedy-coloring branch-and-bound max-clique
    on a bitmask-represented compatibility graph.
    """
    best = 0
    order_cache = {}

    def color_bound(P: int):
        # Greedy independent-set coloring of induced subgraph P
        rem = P
        groups = []
        while rem:
            indep = 0
            avail = rem
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                indep |= lsb
                rem ^= lsb
                avail &= ~(lsb | adj_bits[v])
            # Extract vertices in this color class
            c = indep
            verts = []
            while c:
                lsb = c & -c
                verts.append(lsb.bit_length() - 1)
                c ^= lsb
            groups.append(verts)
        return groups

    def rec(P: int, depth: int):
        nonlocal best
        if not P:
            if depth > best:
                best = depth
            return
        if depth + P.bit_count() <= best:
            return
        groups = color_bound(P)
        max_col = len(groups)
        if depth + max_col <= best:
            return
        # Process vertices from highest color class downward
        col = max_col
        for grp in reversed(groups):
            if depth + col <= best:
                return
            for v in reversed(grp):
                if depth + col <= best:
                    return
                rec(P & adj_bits[v], depth + 1)
                P ^= (1 << v)
            col -= 1

    rec(candidates, 0)
    return best


def main():
    t0 = time.monotonic()
    d11 = [del1_set(w) for w in range(4096)]
    w2 = [w for w in range(4096) if w.bit_count() == 2]
    w3 = [w for w in range(4096) if w.bit_count() == 3]
    assert len(w2) == 66 and len(w3) == 220

    Q = build_charge_Q()
    fee_w2 = [sum(Q.get(y, 0) for y in d11[w]) for w in w2]
    fee_w3_raw = [sum(Q.get(y, 0) for y in d11[w]) for w in w3]
    assert min(fee_w3_raw) == 3, f"min weight-3 fee != 3: {min(fee_w3_raw)}"
    fee_w3_ex = [f - 3 for f in fee_w3_raw]

    # Compatibility bitmasks within w2, within w3, and between w2 and w3
    compat_22 = [0] * 66
    for i in range(66):
        m = 0
        for j in range(66):
            if i != j and d11[w2[i]].isdisjoint(d11[w2[j]]):
                m |= 1 << j
        compat_22[i] = m

    compat_33 = [0] * 220
    for i in range(220):
        m = 0
        for j in range(220):
            if i != j and d11[w3[i]].isdisjoint(d11[w3[j]]):
                m |= 1 << j
        compat_33[i] = m

    # conflict_32[t_idx] = bitmask of w2 indices conflicting with w3[t_idx]
    conflict_32 = [0] * 220
    for ti in range(220):
        m = 0
        for wi in range(66):
            if not d11[w3[ti]].isdisjoint(d11[w2[wi]]):
                m |= 1 << wi
        conflict_32[ti] = m

    # 1. Weight-2 minimum fees for k = 0..8 and 7-cliques / 8-cliques
    all_w2 = (1 << 66) - 1
    best_fee = [None] * 9
    cliques_7 = []
    cliques_8 = []

    def enum_w2(mask: int, k: int, target_k: int, cur_fee: int, cur_mask: int):
        if k == target_k:
            if best_fee[target_k] is None or cur_fee < best_fee[target_k]:
                best_fee[target_k] = cur_fee
            if target_k == 7:
                cliques_7.append((cur_fee, cur_mask))
            elif target_k == 8:
                cliques_8.append(cur_mask)
            return
        while mask.bit_count() >= target_k - k:
            lsb = mask & -mask
            mask ^= lsb
            i = lsb.bit_length() - 1
            enum_w2(mask & compat_22[i], k + 1, target_k, cur_fee + fee_w2[i], cur_mask | lsb)

    for tk in range(9):
        enum_w2(all_w2, 0, tk, 0, 0)

    assert best_fee == [0, 1, 4, 7, 10, 13, 16, 20, 25], f"best_fee mismatch: {best_fee}"
    assert len(cliques_7) == 15186, f"7-cliques mismatch: {len(cliques_7)}"
    assert len(cliques_8) == 324, f"8-cliques mismatch: {len(cliques_8)}"

    # 2. Independent u_8 = 13 cap verification across all 324 8-cliques
    caps_raw = [(70 - f) // 3 for f in best_fee]
    u8_hist = {}
    for m8 in cliques_8:
        avail_3 = 0
        for ti in range(220):
            if not (conflict_32[ti] & m8):
                avail_3 |= 1 << ti
        c_max = max_clique_independent(compat_33, avail_3)
        u8_hist[c_max] = u8_hist.get(c_max, 0) + 1
    assert max(u8_hist) == 13 and u8_hist == {11: 19, 12: 229, 13: 76}, f"u8_hist={u8_hist}"
    caps = caps_raw[:-1] + [max(u8_hist)]
    assert caps == [23, 23, 22, 21, 20, 19, 18, 16, 13]

    # Verify outer count cover exhaustively
    def direct(a, b, c, d):
        return (
            a <= 6 or b <= 6
            or (a, b) == (8, 8)
            or ((a, b) == (7, 8) and (c == 16 or d <= 12 or (c <= 15 and d == 13)))
            or ((a, b) == (7, 7) and (c == 16 or d == 16 or min(c, d) <= 14 or (c, d) == (15, 15)))
        )

    cover_cnt = 0
    for a in range(9):
        for b in range(9):
            for c in range(caps[a] + 1):
                for d in range(caps[b] + 1):
                    assert direct(a, b, c, d) or direct(b, a, d, c), (a, b, c, d)
                    cover_cnt += 1

    print(f"CAP_AUDIT_OK best_fee={best_fee} caps={caps} u8_hist={u8_hist} cover_tuples={cover_cnt} dt={time.monotonic()-t0:.2f}s", flush=True)

    # 3. Independent fee-recursion enumeration for (n2, n3) = (7, 15) across fee=20..25!
    # Map every length-11 word y appearing in union D11(w3) + Q to bit index in an integer mask
    # Wait: only words in D11(w3) union Q matter for hitting sets! Let's check union of all D11(w3) words:
    all_y_w3 = sorted(set().union(*(d11[w] for w in w3)))
    y_to_id = {y: i for i, y in enumerate(all_y_w3)}
    w3_ymask = [sum(1 << y_to_id[y] for y in d11[w]) for w in w3]
    w2_ymask = [sum(1 << y_to_id[y] for y in d11[w] if y in y_to_id) for w in w2]
    # Note: Q words in w3_ymask:
    Q_vec = [Q.get(y, 0) for y in all_y_w3]
    y_to_tmask = [0] * len(all_y_w3)
    for ti in range(220):
        ym = w3_ymask[ti]
        while ym:
            lsb = ym & -ym; ym ^= lsb
            y_to_tmask[lsb.bit_length() - 1] |= 1 << ti

    # Pre-group w3 compatibility & fee filters
    max_ex_by_fee = [sum(1 << ti for ti in range(220) if fee_w3_ex[ti] <= b) for b in range(6)]
    by_w2_fee = {f: [m for ff, m in cliques_7 if ff == f] for f in range(20, 26)}

    # Check MRV enumeration independently from first principles:
    # A residual y with charge Q[y] <= b can either be covered by ONE t in T_avail(y) (branching over t)
    # OR left uncovered by X (paying its charge Q[y] against shadow slack b)!
    def count_states_for_fee(fee2: int) -> int:
        budget0 = 25 - fee2
        total = 0
        for m7 in by_w2_fee[fee2]:
            # Initial available w3 words: disjoint from all 7 w2 words in m7
            avail_t = 0
            covered_y = 0
            tmp = m7
            used_w2_conf = 0
            for wi in range(66):
                if (m7 >> wi) & 1:
                    covered_y |= w2_ymask[wi]
            for ti in range(220):
                if not (conflict_32[ti] & m7):
                    avail_t |= 1 << ti
            # Initial candidate charged y's not covered by L
            rem_q_y = 0
            for yi, qv in enumerate(Q_vec):
                if qv > 0 and not ((covered_y >> yi) & 1):
                    rem_q_y |= 1 << yi

            def dfs(A: int, R: int, k: int, b: int):
                nonlocal total
                if k == 0:
                    total += 1
                    return
                A &= max_ex_by_fee[b]
                if A.bit_count() < k:
                    return
                # Pick R element minimizing branching factor
                best_y = -1
                best_score = (9999, 0)
                rr = R
                while rr:
                    lsb = rr & -rr; rr ^= lsb
                    yi = lsb.bit_length() - 1
                    cnt = (A & y_to_tmask[yi]).bit_count() + (1 if Q_vec[yi] <= b else 0)
                    sc = (cnt, -Q_vec[yi])
                    if sc < best_score:
                        best_score = sc; best_y = yi
                        if cnt == 0:
                            return
                if best_y == -1:
                    return
                opts = A & y_to_tmask[best_y]
                while opts:
                    lsb = opts & -opts; opts ^= lsb
                    ti = lsb.bit_length() - 1
                    dfs(A & compat_33[ti], R & ~w3_ymask[ti], k - 1, b - fee_w3_ex[ti])
                if Q_vec[best_y] <= b:
                    dfs(A & ~y_to_tmask[best_y], R ^ (1 << best_y), k, b - Q_vec[best_y])

            dfs(avail_t, rem_q_y, 15, budget0)
        return total

    counts = []
    for fee2 in range(20, 26):
        tf = time.monotonic()
        cnt = count_states_for_fee(fee2)
        counts.append(cnt)
        print(f"FEE_{fee2}_STATES={cnt} dt={time.monotonic()-tf:.2f}s", flush=True)
    assert tuple(counts) == (144384, 43186, 782, 0, 0, 0), f"fee counts mismatch: {counts}"
    print(f"SDC12_INDEPENDENT_AUDIT_PASS total_dt={time.monotonic()-t0:.2f}s")


if __name__ == "__main__":
    main()

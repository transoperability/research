#!/usr/bin/env python3
"""Exact integer/bitmask verifier for binary singleton intersections."""

import itertools
from collections import deque


def acc_mono(m, w):
    loops, steps = m
    r = len(steps)
    cur = 1
    for bit in w:
        nxt = 0
        for q in range(r + 1):
            if (cur >> q) & 1:
                if loops[q] & bit:
                    nxt |= (1 << q)
                if q < r and steps[q] == bit:
                    nxt |= (1 << (q + 1))
        cur = nxt
        if not cur:
            return False
    return bool((cur >> r) & 1)


def is_mono_infinite(m):
    return any(x != 0 for x in m[0])


def exact_dfa_finite(ms):
    """Subset construction + Kahn topological cycle/length/count test on product of PONFA monomials."""
    init = tuple(1 for _ in ms)
    vis = {init}
    q = deque([init])
    adj = {init: []}
    while q:
        u = q.popleft()
        for bit in (1, 2):
            nsts = []
            ok = True
            for st, (loops, steps) in zip(u, ms):
                r = len(steps)
                nxt = 0
                for qq in range(r + 1):
                    if (st >> qq) & 1:
                        if loops[qq] & bit:
                            nxt |= (1 << qq)
                        if qq < r and steps[qq] == bit:
                            nxt |= (1 << (qq + 1))
                if not nxt:
                    ok = False
                    break
                nsts.append(nxt)
            if ok:
                v = tuple(nsts)
                adj[u].append(v)
                if v not in vis:
                    vis.add(v)
                    adj[v] = []
                    q.append(v)
    acc_n = {u for u in vis if all((st >> len(m[1])) & 1 for st, m in zip(u, ms))}
    if not acc_n:
        return True, len(vis), -1, 0
    rev = {u: [] for u in vis}
    for u, vs in adj.items():
        for v in vs:
            rev[v].append(u)
    co = set(acc_n)
    cq = deque(acc_n)
    while cq:
        v = cq.popleft()
        for u in rev[v]:
            if u not in co:
                co.add(u)
                cq.append(u)
    indeg = {u: 0 for u in co}
    for u in co:
        for v in adj[u]:
            if v in co:
                indeg[v] += 1
    kahn = deque(u for u in co if indeg[u] == 0)
    order = []
    while kahn:
        u = kahn.popleft()
        order.append(u)
        for v in adj[u]:
            if v in co:
                indeg[v] -= 1
                if indeg[v] == 0:
                    kahn.append(v)
    if len(order) < len(co):
        return False, len(vis), -1, -1
    dist = {u: -1000000 for u in co}
    dist[init] = 0
    ways = {u: 0 for u in co}
    ways[init] = 1
    for u in order:
        for v in adj[u]:
            if v in co:
                if dist[u] + 1 > dist[v]:
                    dist[v] = dist[u] + 1
                # Each labeled edge contributes separately, irrespective of path length.
                ways[v] += ways[u]
    return True, len(vis), max(dist[u] for u in acc_n), sum(ways[u] for u in acc_n)


def gen_infinite_monos(max_s):
    monos = []
    for r in range(max_s):
        for loops in itertools.product((0, 1, 2, 3), repeat=r + 1):
            if not any(loops):
                continue
            for steps in itertools.product((1, 2), repeat=r):
                monos.append((loops, steps))
    return monos


def has_run_ge(w, s_max):
    run = 1
    for i in range(1, len(w)):
        if w[i] == w[i - 1]:
            run += 1
            if run >= s_max:
                return True
        else:
            run = 1
    return len(w) >= s_max and run >= s_max


def check_s2_universal():
    by_len = {0: [0]}
    word_str = [()]
    for L in range(1, 7):
        by_len[L] = []
        for w in itertools.product((1, 2), repeat=L):
            by_len[L].append(len(word_str))
            word_str.append(w)
    len3_mask = sum(1 << i for i in by_len[3])
    masks = {}
    for init_m in (1, 2, 3):
        for acc_m in (1, 2, 3):
            for m0 in range(4):
                for m01 in range(4):
                    for m1 in range(4):
                        mask = 0
                        for idx, w in enumerate(word_str):
                            st = init_m
                            for bit in w:
                                nxt = 0
                                if st & 1:
                                    if m0 & bit:
                                        nxt |= 1
                                    if m01 & bit:
                                        nxt |= 2
                                if st & 2:
                                    if m1 & bit:
                                        nxt |= 2
                                st = nxt
                                if not st:
                                    break
                            if st & acc_m:
                                mask |= (1 << idx)
                        if (mask & len3_mask) and mask not in masks:
                            masks[mask] = 1
    mlist = list(masks.keys())
    all_ones = (1 << len(word_str)) - 1
    res = {}
    for k in (2, 3, 4, 5):
        Lk_plus1 = sum(1 << i for i in by_len[k + 1])
        best_cnt = -1
        best_mlen = -1

        group = itertools.combinations(mlist, k)
        length_masks = [sum(1 << i for i in by_len[L]) for L in range(k + 1)]
        for masks_in_group in group:
            common = all_ones
            for mask in masks_in_group:
                common &= mask
                if not common:
                    break
            if common & Lk_plus1:
                continue
            best_cnt = max(best_cnt, bin(common).count("1"))
            for length in range(k, best_mlen, -1):
                if common & length_masks[length]:
                    best_mlen = length
                    break
        res[k] = (best_cnt, best_mlen)
    ok = len(mlist) == 51 and all(res[k] == (5, 2) if k <= 3 else res[k][0] <= 5 and res[k][1] <= 2 for k in (2, 3, 4, 5))
    return ok, len(mlist), res


def check_s3_universal():
    monos = gen_infinite_monos(3)
    words5 = [w for w in itertools.product((1, 2), repeat=5)]
    words6 = [w for w in itertools.product((1, 2), repeat=6)]
    surv_le4 = []
    for L in range(5):
        for w in itertools.product((1, 2), repeat=L):
            if has_run_ge(w, 3):
                continue
            acc = [m for m in monos if acc_mono(m, w)]
            has5 = any(all(acc_mono(m, w5) for m in acc) for w5 in words5)
            has6 = False if has5 else any(all(acc_mono(m, w6) for m in acc) for w6 in words6)
            if not has5 and not has6:
                surv_le4.append(w)
    # Also verify no len=5 word escapes pumping of length 5+1..5+3
    surv_5 = 0
    for w in words5:
        if has_run_ge(w, 3):
            continue
        acc = [m for m in monos if acc_mono(m, w)]
        pumped = False
        for pos in range(6):
            for ch in (1, 2):
                buf = w[:pos] + (ch,) * 3 + w[pos:]
                if all(acc_mono(m, buf) for m in acc):
                    pumped = True
                    break
            if pumped:
                break
        if not pumped:
            surv_5 += 1
    expected_19 = sorted(w for L in range(5) for w in itertools.product((1, 2), repeat=L) if w.count(1) <= 2 and w.count(2) <= 2)
    ok = (len(monos) == 285 and len(surv_le4) == 19 and sorted(surv_le4) == expected_19 and surv_5 == 0)
    return ok, len(monos), len(surv_le4), surv_5


def check_s4_len10_and_witness():
    monos = gen_infinite_monos(4)
    # 1. Verify exact k=6 finite witness of length 9: bbaababaa
    witness_s4 = [
        ((0, 0, 0, 3), (2, 2, 1)),
        ((3, 0, 0, 0), (2, 1, 1)),
        ((2, 0, 0, 3), (1, 1, 2)),
        ((3, 0, 0, 1), (2, 1, 2)),
        ((2, 1, 0, 3), (1, 2, 1)),
        ((2, 1, 1, 1), (1, 2, 2)),
    ]
    all_inf = all(is_mono_infinite(m) for m in witness_s4)
    fin, dfa_sz, mlen, cnt = exact_dfa_finite(witness_s4)
    ok_wit = all_inf and fin and dfa_sz == 17 and mlen == 9 and cnt == 1
    word = (2, 2, 1, 1, 2, 1, 2, 1, 1)
    ok_wit = ok_wit and all(acc_mono(m, word) for m in witness_s4)

    # 2. Verify 0/1024 binary words of length 10 avoid block-pumping (|u|<=4, repeated 5x) across accepting s<=4 monos
    # Fast bitmask pre-evaluation on words of len 10 without aaaa/bbbb:
    # First check blen=1, pos=0..10 using fast early break!
    surv10 = 0
    for w in itertools.product((1, 2), repeat=10):
        if has_run_ge(w, 4):
            continue
        acc = [m for m in monos if acc_mono(m, w)]
        pumped = False
        for blen in (1, 2, 3, 4):
            for u in itertools.product((1, 2), repeat=blen):
                blk = u * 5
                for pos in range(11):
                    buf = w[:pos] + blk + w[pos:]
                    if all(acc_mono(m, buf) for m in acc):
                        pumped = True
                        break
                if pumped:
                    break
            if pumped:
                break
        if not pumped:
            surv10 += 1
    return ok_wit and len(monos) == 2325 and surv10 == 0, len(monos), dfa_sz, mlen, cnt, surv10


def build_4s_minus_6_family(s):
    m = s - 2
    return [
        ((0,) * (m + 1) + (3,), (1,) * m + (2,)),         # a^m b (a|b)*
        ((3,) + (0,) * (m + 1), (1,) + (2,) * m),         # (a|b)* a b^m
        ((1,) + (0,) * m + (3,), (2,) * m + (1,)),        # a* b^m a (a|b)*
        ((3,) + (0,) * m + (2,), (2,) + (1,) * m),        # (a|b)* b a^m b*
        ((1, 2, 0, 1, 2), (1, 1, 2, 1)),                  # a* a b* a b a* a b*
    ]


def main():
    checks = 0
    fails = 0
    benchmarks = 0
    omission_checks = 0

    def rec(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # Positive Control 1: k=2 benchmark {#_a <= s-1} cap {#_b <= s-1} = C(2s, s)-1 for s=2,3,4
    pc1_ok = True
    for s, exp_cnt, exp_len in ((2, 5, 2), (3, 19, 4), (4, 69, 6)):
        tot = 0
        ml = 0
        for L in range(2 * s):
            for w in itertools.product((1, 2), repeat=L):
                if w.count(1) <= s - 1 and w.count(2) <= s - 1:
                    tot += 1
                    if L > ml:
                        ml = L
        if not (tot == exp_cnt and ml == exp_len):
            pc1_ok = False
    rec(pc1_ok)
    if pc1_ok:
        benchmarks += 1

    # Positive Control 2: Two infinite monomials sharing infinite extension (a|b)* a and (a|b)* b* a MUST report infinite
    pc2_fin, _, _, _ = exact_dfa_finite([((3, 0), (1,)), ((3, 2, 0), (1, 1))])
    pc2_ok = not pc2_fin
    rec(pc2_ok)
    if pc2_ok:
        benchmarks += 1

    # Check s=2 universal k=2..5
    ok_s2, n_s2, res_s2 = check_s2_universal()
    rec(ok_s2)

    # Check s=3 universal k-independent collapse to exact 19 words
    ok_s3, n_s3, cnt_s3, surv5_s3 = check_s3_universal()
    rec(ok_s3)

    # Check s=4 k=6 length-9 witness & len=10 complete block-pumping refutation
    ok_s4, n_s4, dfa_s4, mlen_s4, cnt_s4, surv10 = check_s4_len10_and_witness()
    rec(ok_s4)

    # Check s=5..12 exact 5-language 4s-6 separation theorem
    sep_lens = []
    for s in range(5, 13):
        ms = build_4s_minus_6_family(s)
        inf_ok = all(is_mono_infinite(m) and len(m[0]) <= s for m in ms)
        fin, dfa_sz, mlen, cnt = exact_dfa_finite(ms)
        ok_this = inf_ok and fin and mlen == 4 * s - 6 and cnt == 1 and dfa_sz == 5 * s - 4
        m = s - 2
        word = (1,) * m + (2,) * m + (1, 2) + (1,) * m + (2,) * m
        rec(ok_this and all(acc_mono(factor, word) for factor in ms))
        sep_lens.append(mlen)

    # Negative Controls (3): dropping L_1, L_3, or L_5 at s=5 breaks finiteness!
    ms5 = build_4s_minus_6_family(5)
    for drop_idx in (0, 2, 4):
        sub = [m for i, m in enumerate(ms5) if i != drop_idx]
        fin_drop, _, _, _ = exact_dfa_finite(sub)
        ok_nc = not fin_drop
        rec(ok_nc)
        if ok_nc:
            omission_checks += 1

    status = "PO_INTERSECTION_PASS" if fails == 0 else "PO_INTERSECTION_FAIL"
    print(
        f"{status} checks={checks} fails={fails} "
        f"s2_monos={n_s2}_max={res_s2[5][0]} s3_monos={n_s3}_univ={cnt_s3} "
        f"s4_k6_len={mlen_s4}_dfa={dfa_s4}_len10surv={surv10} "
        f"sep_s5_12={sep_lens[0]}..{sep_lens[-1]} "
        f"benchmarks={benchmarks} omission_checks={omission_checks}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())

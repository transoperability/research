import sys


def is_even(n):
    return (n & 1) == 0


def divmod_pos(a, b):
    """Exact integer quotient and remainder for a >= 0, b > 0 without /, //, %."""
    q = 0
    r = a
    while r >= b:
        shift = 0
        scaled = b
        while (scaled << 1) <= r:
            scaled = scaled << 1
            shift += 1
        r -= scaled
        q += (1 << shift)
    return q, r


def half(n):
    return n >> 1


def residue_qr(p, d):
    return divmod_pos(p - 3, d + 1)


def exact_type(p, d):
    _, r = residue_qr(p, d)
    if d == 2:
        if r == 0:
            return 2
        if r == 1:
            return 1
        return 3
    if not is_even(d):
        if r == 0:
            return 1
        if (not is_even(r)) and 1 <= r <= d - 2:
            return 3
        return 2
    if r == 0 or r == 1:
        return 2
    if is_even(r) and 2 <= r <= d - 2:
        return 4
    return 3


def exact_bitmask(p, d):
    """Exact 4-tuple (x-d, x-1, x, x+1) in tr(S(p,d)) for p >= 4, d >= 2."""
    _, r = residue_qr(p, d)
    if d == 2:
        return (1, 1, 1, 1)
    if not is_even(d):
        if r == 0:
            return (1, 1, 1, 1)
        if r == 1 or r == d:
            return (1, 1, 1, 0)
        if d == 3 and r == 2:
            return (1, 1, 0, 1)
        if d >= 5 and (r == 2 or r == d - 1):
            return (1, 1, 0, 0)
        return (1, 0, 0, 0)
    if r == 0:
        return (0, 1, 1, 1)
    if r == 1:
        return (0, 1, 1, 1) if d == 4 else (0, 1, 1, 0)
    if r == d:
        return (0, 1, 1, 0)
    return (0, 0, 0, 0)


def compute_apery(p, d):
    x = p * d + 2
    INF = x * x * 100
    ap = [INF] * x
    ap[0] = 0
    heap = [(0, 0)]

    def hpush(item):
        heap.append(item)
        i = len(heap) - 1
        while i > 0:
            par = half(i - 1)
            if heap[i][0] < heap[par][0]:
                heap[i], heap[par] = heap[par], heap[i]
                i = par
            else:
                break

    def hpop():
        top = heap[0]
        last = heap.pop()
        if heap:
            heap[0] = last
            i = 0
            n = len(heap)
            while True:
                left = (i << 1) + 1
                right = left + 1
                sm = i
                if left < n and heap[left][0] < heap[sm][0]:
                    sm = left
                if right < n and heap[right][0] < heap[sm][0]:
                    sm = right
                if sm != i:
                    heap[i], heap[sm] = heap[sm], heap[i]
                    i = sm
                else:
                    break
        return top

    while heap:
        val, rem = hpop()
        if val != ap[rem]:
            continue
        for gen in (x - d, x - 1, x + 1):
            nrem = rem + gen
            while nrem >= x:
                nrem -= x
            nval = val + gen
            if nval < ap[nrem]:
                ap[nrem] = nval
                hpush((nval, nrem))
    return x, ap


def direct_trace_bitmask(p, d):
    """Canonical trace bitmask via the corrected PF criterion:
    a in tr(S) iff exists f in PF(S) with a + (f - f') in S for all f' in PF(S).
    """
    x, ap = compute_apery(p, d)
    gens = (x - d, x - 1, x, x + 1)
    pf = []
    for rem in range(x):
        w = ap[rem]
        maximal = True
        for gen in (x - d, x - 1, x + 1):
            nrem = rem + gen
            while nrem >= x:
                nrem -= x
            if ap[nrem] == w + gen:
                maximal = False
                break
        if maximal:
            pf.append(w - x)

    def in_S(n):
        if n < 0:
            return False
        _, rem = divmod_pos(n, x)
        return n >= ap[rem]

    bits = []
    for a in gens:
        found = False
        for f in pf:
            ok = True
            for fp in pf:
                if not in_S(a + f - fp):
                    ok = False
                    break
            if ok:
                found = True
                break
        bits.append(1 if found else 0)
    return tuple(bits), len(pf)


def definition_trace_bitmask(p, d):
    """Independent definition-level computation:
    tr(S) = K + (S - K), where K = {z in Z : F - z not in S}
    and S - K = {u in Z : u + K subseteq S}.
    No PF criterion is used.
    """
    x, ap = compute_apery(p, d)
    gens = (x - d, x - 1, x, x + 1)

    def in_S(n):
        if n < 0:
            return False
        _, rem = divmod_pos(n, x)
        return n >= ap[rem]

    F = ap[0] - x
    for w in ap:
        if w - x > F:
            F = w - x

    # Truncation sufficiency: 0 in K forces u >= 0; a <= x+1 and k >= 0 force u <= x+1;
    # elements z > F lie in K automatically and satisfy u + z > F (inside the conductor).
    K = []
    for z in range(F + 1):
        if not in_S(F - z):
            K.append(z)
    K_set = set(K)

    S_minus_K = set()
    for u in range(x + 2):
        ok = True
        for k in K:
            if not in_S(u + k):
                ok = False
                break
        if ok:
            S_minus_K.add(u)

    bits = []
    for a in gens:
        found = False
        for k in K:
            if k <= a and (a - k) in S_minus_K:
                found = True
                break
        bits.append(1 if found else 0)
    return tuple(bits)


def main():
    if sys.argv[1:] not in ([], ["--negative"]):
        print("usage: verify_self_w2_p01_oq63.py [--negative]", file=sys.stderr)
        sys.exit(2)
    neg = (sys.argv[1:] == ["--negative"])

    def bm_fn(p, d):
        val = exact_bitmask(p, d)
        if neg and p == 5 and d == 4:
            return (1, 0, 0, 0)
        return val

    gates = []

    # Gate 1: Exact 4-bit bitmask vs corrected PF criterion (d=2..12, p=4..22)
    g1_ok = True
    g1_cnt = 0
    for d in range(2, 13):
        for p in range(4, 23):
            g1_cnt += 1
            dir_bm, _ = direct_trace_bitmask(p, d)
            if dir_bm != bm_fn(p, d):
                g1_ok = False
    gates.append(("Gate 1 (Exact 4-bit bitmask vs PF criterion)", g1_ok, g1_cnt))

    # Gate 2: Exact (d+1)-periodicity over 3 periods (d=2..12, all r)
    g2_ok = True
    g2_cnt = 0
    for d in range(2, 13):
        for r in range(d + 1):
            m0 = 1 if r == 0 else 0
            p0 = m0 * (d + 1) + 3 + r
            p1 = (m0 + 1) * (d + 1) + 3 + r
            p2 = (m0 + 2) * (d + 1) + 3 + r
            g2_cnt += 1
            b0, _ = direct_trace_bitmask(p0, d)
            b1, _ = direct_trace_bitmask(p1, d)
            b2, _ = direct_trace_bitmask(p2, d)
            if (b0 != b1 or b1 != b2
                    or b0 != bm_fn(p0, d)
                    or b1 != bm_fn(p1, d)
                    or b2 != bm_fn(p2, d)):
                g2_ok = False
    gates.append(("Gate 2 (Exact (d+1)-periodicity, 3 periods)", g2_ok, g2_cnt))

    # Gate 3: Exact zero-trace locus (d=2..12, p=4..22)
    g3_ok = True
    g3_cnt = 0
    for d in range(2, 13):
        for p in range(4, 23):
            g3_cnt += 1
            _, r = residue_qr(p, d)
            dir_bm, _ = direct_trace_bitmask(p, d)
            is_zero = (sum(dir_bm) == 0)
            pred_zero = (sum(bm_fn(p, d)) == 0)
            closed_zero = (is_even(d) and d >= 4 and 2 <= r <= d - 1)
            if is_zero != pred_zero or pred_zero != closed_zero:
                g3_ok = False
    gates.append(("Gate 3 (Exact zero-trace locus)", g3_ok, g3_cnt))

    # Gate 4: One-line type equivalence: zero-trace iff d even >= 4, t >= 3, r != d
    g4_ok = True
    g4_cnt = 0
    for d in range(2, 13):
        for p in range(4, 23):
            g4_cnt += 1
            _, r = residue_qr(p, d)
            t = exact_type(p, d)
            pred_zero = (sum(bm_fn(p, d)) == 0)
            type_zero = (is_even(d) and d >= 4 and t >= 3 and r != d)
            if pred_zero != type_zero:
                g4_ok = False
    gates.append(("Gate 4 (Type equiv: d even>=4, t>=3, r!=d)", g4_ok, g4_cnt))

    # Gate 5: Exact cardinality |G cap tr(S)| in {0,1,2,3,4} and parity splits
    g5_ok = True
    g5_cnt = 0
    for d in range(2, 31):
        for p in range(4, 61):
            g5_cnt += 1
            cnt = sum(bm_fn(p, d))
            if cnt < 0 or cnt > 4:
                g5_ok = False
            if d == 2 and cnt != 4:
                g5_ok = False
            if (not is_even(d)) and cnt == 0:
                g5_ok = False
            if is_even(d) and d >= 6 and cnt not in (0, 2, 3):
                g5_ok = False
    gates.append(("Gate 5 (Cardinality range & split)", g5_ok, g5_cnt))

    # Gate 6: Exact residue-class count distribution summing to d+1 (d=2..18)
    g6_ok = True
    g6_cnt = 0
    for d in range(2, 19):
        g6_cnt += 1
        hist = [0, 0, 0, 0, 0]
        for r in range(d + 1):
            m0 = 1 if r == 0 else 0
            p = m0 * (d + 1) + 3 + r
            hist[sum(bm_fn(p, d))] += 1
        if sum(hist) != d + 1:
            g6_ok = False
        if d == 2 and hist != [0, 0, 0, 0, 3]:
            g6_ok = False
        elif d == 3 and hist != [0, 0, 0, 3, 1]:
            g6_ok = False
        elif d == 4 and hist != [2, 0, 1, 2, 0]:
            g6_ok = False
        elif (not is_even(d)) and d >= 5:
            if hist != [0, d - 4, 2, 2, 1]:
                g6_ok = False
        elif is_even(d) and d >= 6:
            if hist != [d - 2, 0, 2, 1, 0]:
                g6_ok = False
    gates.append(("Gate 6 (Exact residue distribution)", g6_ok, g6_cnt))

    # Gate 7: Table 1 exact benchmark witnesses (13 rows)
    witnesses = [
        (4, 2, 1, 1, (1, 1, 1, 1), 4),
        (6, 2, 0, 2, (1, 1, 1, 1), 4),
        (5, 2, 2, 3, (1, 1, 1, 1), 4),
        (7, 3, 0, 1, (1, 1, 1, 1), 4),
        (4, 3, 1, 3, (1, 1, 1, 0), 3),
        (5, 3, 2, 2, (1, 1, 0, 1), 3),
        (6, 3, 3, 2, (1, 1, 1, 0), 3),
        (8, 4, 0, 2, (0, 1, 1, 1), 3),
        (5, 4, 2, 4, (0, 0, 0, 0), 0),
        (7, 4, 4, 3, (0, 1, 1, 0), 2),
        (5, 5, 2, 2, (1, 1, 0, 0), 2),
        (4, 6, 1, 2, (0, 1, 1, 0), 2),
        (7, 7, 4, 2, (1, 0, 0, 0), 1),
    ]
    g7_ok = True
    for (p, d, exp_r, exp_t, exp_bm, exp_cnt) in witnesses:
        _, r = residue_qr(p, d)
        dir_bm, dir_t = direct_trace_bitmask(p, d)
        def_bm = definition_trace_bitmask(p, d)
        if (r != exp_r or dir_t != exp_t or dir_bm != exp_bm
                or def_bm != exp_bm or sum(dir_bm) != exp_cnt
                or bm_fn(p, d) != exp_bm):
            g7_ok = False
    gates.append(("Gate 7 (Table 1 benchmark witnesses)", g7_ok, len(witnesses)))

    # Gate 8: Exact zero-trace density (d=3..40, pure integer)
    g8_ok = True
    g8_cnt = 0
    for d in range(3, 41):
        g8_cnt += 1
        zeros = 0
        for r in range(d + 1):
            m0 = 1 if r == 0 else 0
            p = m0 * (d + 1) + 3 + r
            if sum(bm_fn(p, d)) == 0:
                zeros += 1
        if not is_even(d):
            if zeros != 0:
                g8_ok = False
        else:
            if zeros != d - 2:
                g8_ok = False
    gates.append(("Gate 8 (Exact zero-trace density)", g8_ok, g8_cnt))

    # Gate 9: Independent definition-level tr(S) = K + (S - K) vs bm_fn (d=2..12, p=4..22)
    g9_ok = True
    g9_cnt = 0
    for d in range(2, 13):
        for p in range(4, 23):
            g9_cnt += 1
            def_bm = definition_trace_bitmask(p, d)
            if def_bm != bm_fn(p, d):
                g9_ok = False
    gates.append(("Gate 9 (Definition-level K+(S-K) check)", g9_ok, g9_cnt))

    passed = 0
    for name, ok, cnt in gates:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        print(f"[{status}] {name}: checked={cnt}")
    print(f"SUMMARY: {passed}/{len(gates)} PASS (neg={neg})")
    sys.exit(0 if passed == len(gates) else 1)


if __name__ == "__main__":
    main()

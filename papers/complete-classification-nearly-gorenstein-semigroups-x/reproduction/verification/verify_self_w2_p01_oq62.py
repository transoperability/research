import sys


def is_even(n):
    return (n & 1) == 0


def half(n):
    return n >> 1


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


def residue_qr(p, d):
    return divmod_pos(p - 3, d + 1)


def expected_type(p, d):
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
        if (not is_even(r)) and r <= d - 2:
            return 3
        return 2
    if r in (0, 1):
        return 2
    if is_even(r) and 2 <= r <= d - 2:
        return 4
    return 3


def apery_set(p, d, c=2):
    # Compute Ap(S; x) where x = p*d + c. Generator x is omitted because 0 != r < x
    # implies no minimal representative in residue class r mod x uses generator x.
    x = p * d + c
    gens = (x - d, x - 1, x + 1)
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
        for gen in gens:
            nrem = rem + gen
            while nrem >= x:
                nrem -= x
            nval = val + gen
            if nval < ap[nrem]:
                ap[nrem] = nval
                hpush((nval, nrem))
    return x, ap


def invariants_and_trace(p, d, check_direct_k=False, c=2):
    """Return (x, pf_desc, in_tr_tuple, is_ng, is_as, is_sym, direct_ok)."""
    x, ap = apery_set(p, d, c=c)
    gens = (x - d, x - 1, x, x + 1)
    pf = []
    total_ap = 0
    for rem in range(x):
        w = ap[rem]
        total_ap += w
        maximal = True
        # Generator x is omitted: for every Ap(S; x) element w, w + x is in S automatically.
        for gen in (x - d, x - 1, x + 1):
            nrem = rem + gen
            while nrem >= x:
                nrem -= x
            if ap[nrem] == w + gen:
                maximal = False
                break
        if maximal:
            pf.append(w - x)
    pf.sort(reverse=True)
    F = pf[0]
    t = len(pf)
    g, _ = divmod_pos(total_ap - half(x * (x - 1)), x)
    sd = 2 * g - F - 1
    is_sym = (sd == 0)
    is_as = (sd == t - 1)

    def in_S(n):
        if n < 0:
            return False
        _, rem = divmod_pos(n, x)
        return n >= ap[rem]

    # Shift criterion: a in tr(S) iff exists f in PF(S) with a + (f - f') in S for all f' in PF(S)
    in_tr = []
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
        in_tr.append(found)
    in_tr_t = tuple(in_tr)

    direct_ok = True
    if check_direct_k:
        # Independent definition: K(S) = {k >= 0 : F - k not in S}, tr(S) = K(S) + (S - K(S)).
        # Truncating K(S) to k <= F is exact: for any y >= 0 and k > F, y + k > F so y + k in S automatically.
        k_le_F = [k for k in range(F + 1) if not in_S(F - k)]
        in_tr_def = []
        for a in gens:
            found = False
            for k in k_le_F:
                if k > a:
                    break
                y = a - k
                if in_S(y):
                    ok = True
                    for kp in k_le_F:
                        if not in_S(y + kp):
                            ok = False
                            break
                    if ok:
                        found = True
                        break
            in_tr_def.append(found)
        direct_ok = (tuple(in_tr_def) == in_tr_t)

    is_ng = all(in_tr_t)
    return x, pf, in_tr_t, is_ng, is_as, is_sym, direct_ok


def predicted_ng(p, d):
    if d == 2:
        return True
    _, r = residue_qr(p, d)
    return (not is_even(d)) and (r == 0)


def main():
    args = sys.argv[1:]
    if args == []:
        neg = False
    elif args == ["--negative"]:
        neg = True
    else:
        sys.stderr.write("Usage: verify_self_w2_p01_oq62.py [--negative]\n")
        sys.exit(2)

    def pred_fn(p, d):
        val = predicted_ng(p, d)
        if neg and p == 6 and d == 2:
            return False
        return val

    gates = []

    # Gate 1: NG classification vs direct canonical trace (d=2..30, p=4..60, 1653 pairs)
    g1_ok = True
    g1_cnt = 0
    for d in range(2, 31):
        for p in range(4, 61):
            g1_cnt += 1
            _, pf, _, is_ng, is_as, is_sym, _ = invariants_and_trace(p, d)
            if is_ng != pred_fn(p, d):
                g1_ok = False
            if len(pf) != expected_type(p, d):
                g1_ok = False
            if is_as != is_sym:
                g1_ok = False
    gates.append(("Gate 1 (NG classification, type, AS=sym on 1653-pair grid)", g1_ok, g1_cnt))

    # Gate 2: All d=2 pairs are nearly Gorenstein (p=4..60, 57 pairs)
    g2_ok = True
    g2_cnt = 0
    for p in range(4, 61):
        g2_cnt += 1
        _, pf, _, is_ng, is_as, is_sym, _ = invariants_and_trace(p, 2)
        if (not is_ng) or (not pred_fn(p, 2)):
            g2_ok = False
        _, r = residue_qr(p, 2)
        if r == 1 and (not is_sym or not is_as):
            g2_ok = False
        if r != 1 and is_as:
            g2_ok = False
    gates.append(("Gate 2 (All d=2 nearly Gorenstein)", g2_ok, g2_cnt))

    # Gate 3: All odd d>=3, r=0 are symmetric and hence NG (d=3..29, m=1..3, 42 pairs)
    g3_ok = True
    g3_cnt = 0
    for d in range(3, 30, 2):
        for m in range(1, 4):
            p = m * (d + 1) + 3
            g3_cnt += 1
            _, pf, in_tr, is_ng, is_as, is_sym, _ = invariants_and_trace(p, d)
            if not (is_sym and is_as and is_ng and pred_fn(p, d) and len(pf) == 1 and all(in_tr)):
                g3_ok = False
    gates.append(("Gate 3 (Odd d>=3, r=0 symmetric => NG)", g3_ok, g3_cnt))

    # Gate 4: Exact obstruction pattern for odd d>=3, r!=0 (d in [3,29], p in [4,60])
    g4_ok = True
    g4_cnt = 0
    for d in range(3, 30, 2):
        for p in range(4, 61):
            _, r = residue_qr(p, d)
            if r == 0:
                continue
            g4_cnt += 1
            _, _, in_tr, is_ng, _, _, _ = invariants_and_trace(p, d)
            if is_ng or pred_fn(p, d):
                g4_ok = False
            if r == 1 or r == d:
                exp = (True, True, True, False)
            elif d == 3 and r == 2:
                exp = (True, True, False, True)
            elif r == 2 or r == d - 1:
                exp = (True, True, False, False)
            else:
                exp = (True, False, False, False)
            if in_tr != exp:
                g4_ok = False
    gates.append(("Gate 4 (Odd d>=3 non-sym obstruction)", g4_ok, g4_cnt))

    # Gate 5: Exact obstruction pattern for even d>=4 (d in [4,30], p in [4,60])
    g5_ok = True
    g5_cnt = 0
    for d in range(4, 31, 2):
        for p in range(4, 61):
            _, r = residue_qr(p, d)
            g5_cnt += 1
            _, _, in_tr, is_ng, _, _, _ = invariants_and_trace(p, d)
            if is_ng or pred_fn(p, d):
                g5_ok = False
            if r == 0 or (d == 4 and r == 1):
                exp = (False, True, True, True)
            elif (d >= 6 and r == 1) or r == d:
                exp = (False, True, True, False)
            else:
                exp = (False, False, False, False)
            if in_tr != exp:
                g5_ok = False
    gates.append(("Gate 5 (Even d>=4 obstruction)", g5_ok, g5_cnt))

    # Gate 6: Exact F - PF shift structure and delta laws (d=2..30, p=4..60, 1653 pairs)
    g6_ok = True
    g6_cnt = 0
    for d in range(2, 31):
        for p in range(4, 61):
            g6_cnt += 1
            _, r = residue_qr(p, d)
            x, pf, _, _, _, _, _ = invariants_and_trace(p, d)
            diffs = [pf[0] - f for f in pf]
            if d == 2:
                if r == 1 and diffs != [0]:
                    g6_ok = False
                if r == 0 and diffs != [0, 1]:
                    g6_ok = False
                if r == 2 and diffs != [0, 1, 2]:
                    g6_ok = False
            elif not is_even(d):
                if r == 0 and diffs != [0]:
                    g6_ok = False
                elif r != 0:
                    if (not is_even(r)) and r <= d - 2:
                        if not (len(diffs) == 3 and diffs[0] == 0 and diffs[2] == diffs[1] + 1):
                            g6_ok = False
                    else:
                        if not (len(diffs) == 2 and diffs[0] == 0):
                            g6_ok = False
                    if r in (1, 2) and diffs[1] != d - 1:
                        g6_ok = False
                    elif r >= 3:
                        j = half(r - 1)
                        exp_d = j * d * p + d + j - 1 + (1 if r == d else 0)
                        if diffs[1] != exp_d:
                            g6_ok = False
            else:
                if r == 0:
                    if diffs != [0, 1]:
                        g6_ok = False
                elif r == 1:
                    if not (len(diffs) == 2 and diffs[0] == 0 and diffs[1] == x - (d - 1)):
                        g6_ok = False
                elif is_even(r) and r <= d - 2:
                    if not (len(diffs) == 4 and diffs[0] == 0 and diffs[1] == 1 and diffs[3] == diffs[2] + 1):
                        g6_ok = False
                    if r == 2 and diffs[2] != d - 1:
                        g6_ok = False
                    elif r >= 4:
                        j = half(r) - 1
                        exp_d = j * d * p + d + j - 1 + (1 if r == d else 0)
                        if diffs[2] != exp_d:
                            g6_ok = False
                else:
                    if not (len(diffs) == 3 and diffs[0] == 0 and diffs[1] == 1):
                        g6_ok = False
                    if r == 3 and diffs[2] != d - 1:
                        g6_ok = False
                    elif r >= 4:
                        j = half(r) - 1
                        exp_d = j * d * p + d + j - 1 + (1 if r == d else 0)
                        if diffs[2] != exp_d:
                            g6_ok = False
    gates.append(("Gate 6 (Exact F-PF shift structure and delta laws)", g6_ok, g6_cnt))

    # Gate 7: Table 1 exact benchmark witnesses (12 rows) with independent K+(S-K) check
    witnesses = [
        (4, 2, 1, 1, None, (True, True, True, True), True, True),
        (6, 2, 0, 2, None, (True, True, True, True), True, False),
        (5, 2, 2, 3, None, (True, True, True, True), True, False),
        (7, 3, 0, 1, None, (True, True, True, True), True, True),
        (4, 3, 1, 3, 2, (True, True, True, False), False, False),
        (5, 3, 2, 2, 2, (True, True, False, True), False, False),
        (6, 3, 3, 2, 22, (True, True, True, False), False, False),
        (8, 4, 0, 2, None, (False, True, True, True), False, False),
        (4, 4, 1, 2, 15, (False, True, True, True), False, False),
        (5, 4, 2, 4, 3, (False, False, False, False), False, False),
        (6, 4, 3, 3, 3, (False, False, False, False), False, False),
        (7, 4, 4, 3, 33, (False, True, True, False), False, False),
    ]
    g7_ok = True
    for (p, d, exp_r, exp_t, exp_delta, exp_tr, exp_ng, exp_as) in witnesses:
        _, r = residue_qr(p, d)
        _, pf, in_tr, is_ng, is_as, _, direct_ok = invariants_and_trace(p, d, check_direct_k=True)
        diffs = [pf[0] - f for f in pf]
        if exp_delta is not None:
            if (not is_even(d)) or r == 1:
                actual_delta = diffs[1]
            else:
                actual_delta = diffs[2]
            if actual_delta != exp_delta:
                g7_ok = False
        if (r != exp_r or len(pf) != exp_t or in_tr != exp_tr
                or is_ng != exp_ng or is_as != exp_as or pred_fn(p, d) != exp_ng or not direct_ok):
            g7_ok = False
    gates.append(("Gate 7 (Table 1 benchmark witnesses)", g7_ok, len(witnesses)))

    # Gate 8: Strict hierarchy sym => AS => NG, with strict NG \ AS witness at d=2 (1653 pairs)
    g8_ok = True
    g8_cnt = 0
    found_strict_ng = False
    for d in range(2, 31):
        for p in range(4, 61):
            g8_cnt += 1
            _, _, _, is_ng, is_as, is_sym, _ = invariants_and_trace(p, d)
            if is_sym and not is_as:
                g8_ok = False
            if is_as and not is_ng:
                g8_ok = False
            if is_ng and not is_as:
                found_strict_ng = True
            if neg and p == 6 and d == 2 and not pred_fn(p, d):
                g8_ok = False
    if not found_strict_ng:
        g8_ok = False
    gates.append(("Gate 8 (Hierarchy sym=>AS=>NG)", g8_ok, g8_cnt))

    # Gate 9: Independent K + (S - K) cross-check against shift criterion (d=2..8, p=4..12)
    g9_ok = True
    g9_cnt = 0
    for d in range(2, 9):
        for p in range(4, 13):
            g9_cnt += 1
            _, _, _, _, _, _, direct_ok = invariants_and_trace(p, d, check_direct_k=True)
            if not direct_ok:
                g9_ok = False
    gates.append(("Gate 9 (Independent K+(S-K) cross-check)", g9_ok, g9_cnt))

    # Gate 10: p=3 boundary (d=2..60)
    g10_ok = True
    g10_cnt = 0
    for d in range(2, 61):
        g10_cnt += 1
        _, pf, in_tr, is_ng, is_as, is_sym, _ = invariants_and_trace(3, d)
        if d == 2:
            ok = (len(pf) == 2 and is_ng and in_tr == (True, True, True, True))
        elif not is_even(d):
            ok = (is_sym and len(pf) == 1 and is_ng)
        else:
            ok = (len(pf) == 2 and not is_ng and in_tr == (False, True, True, True))
        if not ok:
            g10_ok = False
    gates.append(("Gate 10 (p=3 boundary, d=2..60)", g10_ok, g10_cnt))

    # Gate 11: Open Question 1 slice x = p*d + c (c=3..8, d=2..10, p=4..60)
    g11_ok = True
    g11_cnt = 0
    for c_val in range(3, 9):
        for d in range(2, 11):
            for p in range(4, 61):
                g11_cnt += 1
                _, _, _, is_ng, _, _, _ = invariants_and_trace(p, d, c=c_val)
                if d == 2:
                    if not is_ng:
                        g11_ok = False
                elif is_even(d):
                    if is_ng:
                        g11_ok = False
                elif c_val == 3 and d == 3:
                    _, p_mod_4 = divmod_pos(p, 4)
                    if is_ng != (p_mod_4 == 0):
                        g11_ok = False
    gates.append(("Gate 11 (x=pd+c slice, c=3..8, d=2..10, p=4..60)", g11_ok, g11_cnt))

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

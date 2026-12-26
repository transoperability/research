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
    """Return (m, r) with p - 3 = m * (d + 1) + r, 0 <= r <= d."""
    return divmod_pos(p - 3, d + 1)

def exact_type(p, d):
    """Exact Cohen-Macaulay type t(S(p,d)) in {1, 2, 3, 4} for p >= 4, d >= 2."""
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

def exact_alpha_beta_m0(d, r):
    """Exact linearity coefficients (alpha, beta, m0) for sd(S(m*(d+1)+3+r, d)) = alpha*m + beta."""
    if d == 2:
        if r == 0:
            return 2, 2, 1
        if r == 1:
            return 0, 0, 0
        return 4, 6, 0
    if not is_even(d):
        if r == 0:
            return 0, 0, 1
        M = d + 1 - r
        q = half(M)
        alpha = d * (d + 1 - r)
        if not is_even(M):
            beta = half(d + 3) + q * (d + 3 - 2 * q)
        else:
            beta = q * (d + 5 - 2 * q)
        return alpha, beta, 0
    k = half(d)
    if r == 0:
        return d * k, 3 * k - 1, 1
    if r == 1:
        return (d - 2) * k, 3 * (k - 1), 0
    M = d + 1 - r
    q = half(M)
    alpha = d * (d + 1 - r + k)
    if not is_even(M):
        beta = (2 * k + 1) * (k + 1) + 2 * q * (2 - q)
    else:
        beta = (2 * k + 1) * (k + 1) + 2 * q * (3 - q) - 2
    return alpha, beta, 0

def exact_sd(p, d):
    m, r = residue_qr(p, d)
    alpha, beta, _ = exact_alpha_beta_m0(d, r)
    return alpha * m + beta

def exact_gap(p, d):
    """Almost-symmetry gap Delta(S) = sd(S) - (t(S) - 1) = 2g(S) - F(S) - t(S)."""
    return exact_sd(p, d) - (exact_type(p, d) - 1)

def direct_apery_invariants(p, d):
    """Compute (t, F, g, sd, gap) directly from Ap(S, x) shortest-path DP without /, //, %."""
    x = p * d + 2
    gens = (x - d, x - 1, x + 1)
    INF = x * x * 100
    ap = [INF] * x
    ap[0] = 0
    # Bucketed/iterative Dijkstra using simple list heap (binary min-heap)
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
    pf_count = 0
    F = -1
    total_ap = 0
    for rem in range(x):
        w = ap[rem]
        total_ap += w
        maximal = True
        for gen in gens:
            nrem = rem + gen
            while nrem >= x:
                nrem -= x
            if ap[nrem] == w + gen:
                maximal = False
                break
        if maximal:
            pf_count += 1
            cand = w - x
            if cand > F:
                F = cand
    g, _ = divmod_pos(total_ap - half(x * (x - 1)), x)
    sd = 2 * g - F - 1
    gap = sd - (pf_count - 1)
    return pf_count, F, g, sd, gap

def main():
    neg = ("--negative" in sys.argv[1:])

    def gap_fn(p, d):
        val = exact_gap(p, d)
        if neg and p == 6 and d == 3:
            return val - 1
        return val

    def sd_fn(p, d):
        val = exact_sd(p, d)
        if neg and p == 6 and d == 3:
            return val - 1
        return val

    gates = []

    # Gate 1: Exact cross-check of (t, sd, gap) against direct Apery maxima (d=2..10, p=4..16)
    g1_ok = True
    g1_cnt = 0
    for d in range(2, 11):
        for p in range(4, 17):
            g1_cnt += 1
            t_d, _, _, sd_d, gap_d = direct_apery_invariants(p, d)
            if t_d != exact_type(p, d) or sd_d != sd_fn(p, d) or gap_d != gap_fn(p, d):
                g1_ok = False
    gates.append(("Gate 1 (Direct Apery cross-check)", g1_ok, g1_cnt))

    # Gate 2: Almost-symmetry dichotomy: gap == 0 iff t == 1 (d=2..30, p=4..60)
    g2_ok = True
    g2_cnt = 0
    for d in range(2, 31):
        for p in range(4, 61):
            g2_cnt += 1
            t = exact_type(p, d)
            gp = gap_fn(p, d)
            if (gp == 0) != (t == 1):
                g2_ok = False
            if gp < 0:
                g2_ok = False
    gates.append(("Gate 2 (Almost-symmetry iff symmetric)", g2_ok, g2_cnt))

    # Gate 3: Nonexistence of gap == 1 and exact gap == 2 locus {(6,3),(4,4)}
    g3_ok = True
    g3_cnt = 0
    for d in range(2, 31):
        for p in range(4, 61):
            g3_cnt += 1
            gp = gap_fn(p, d)
            if gp == 1:
                g3_ok = False
            if (gp == 2) != ((p == 6 and d == 3) or (p == 4 and d == 4)):
                g3_ok = False
    gates.append(("Gate 3 (Gap=1 absent, Gap=2 locus)", g3_ok, g3_cnt))

    # Gate 4: Strict linearity of gap(m*(d+1)+3+r, d) with slope alpha(d,r)
    g4_ok = True
    g4_cnt = 0
    for d in range(2, 25):
        for r in range(d + 1):
            alpha, beta, m0 = exact_alpha_beta_m0(d, r)
            p0 = m0 * (d + 1) + 3 + r
            t0 = exact_type(p0, d)
            for m in range(m0, m0 + 6):
                g4_cnt += 1
                p = m * (d + 1) + 3 + r
                expected = alpha * m + (beta - t0 + 1)
                if gap_fn(p, d) != expected:
                    g4_ok = False
    gates.append(("Gate 4 (Exact linearity of gap)", g4_ok, g4_cnt))

    # Gate 5: Per-type global lower bounds (t=2: >=2, t=3: >=4, t=4: >=14)
    g5_ok = True
    g5_cnt = 0
    for d in range(2, 31):
        for p in range(4, 61):
            g5_cnt += 1
            t = exact_type(p, d)
            gp = gap_fn(p, d)
            if t == 2 and gp < 2:
                g5_ok = False
            if t == 3 and gp < 4:
                g5_ok = False
            if t == 4 and gp < 14:
                g5_ok = False
    gates.append(("Gate 5 (Per-type lower bounds)", g5_ok, g5_cnt))

    # Gate 6: Exact minimum gap formulas per (d, t) across d=3..24
    g6_ok = True
    g6_cnt = 0
    for d in range(3, 25):
        mins = {}
        for r in range(d + 1):
            alpha, beta, m0 = exact_alpha_beta_m0(d, r)
            p = m0 * (d + 1) + 3 + r
            t = exact_type(p, d)
            gp = gap_fn(p, d)
            if t not in mins or gp < mins[t]:
                mins[t] = gp
        if not is_even(d):
            g6_cnt += 2
            if mins[2] != half(d + 1):
                g6_ok = False
            if mins[3] != half(3 * d + 1):
                g6_ok = False
        else:
            k = half(d)
            g6_cnt += 3
            if mins[2] != 3 * k - 4:
                g6_ok = False
            if mins[4] != 11 * k - 8:
                g6_ok = False
            exp_t3 = (2 * k * k + 3 * k - 1) if k <= 3 else (13 * k - 11)
            if mins[3] != exp_t3:
                g6_ok = False
    gates.append(("Gate 6 (Exact min-gap formulas)", g6_ok, g6_cnt))

    # Gate 7: Type-4 inversion: for all even d >= 6, min_{t=4} gap < min_{t=3} gap
    g7_ok = True
    g7_cnt = 0
    for k in range(3, 21):
        d = 2 * k
        g7_cnt += 1
        m3 = None
        m4 = None
        for r in range(d + 1):
            _, _, m0 = exact_alpha_beta_m0(d, r)
            p = m0 * (d + 1) + 3 + r
            t = exact_type(p, d)
            gp = gap_fn(p, d)
            if t == 3 and (m3 is None or gp < m3):
                m3 = gp
            if t == 4 and (m4 is None or gp < m4):
                m4 = gp
        if not (m4 < m3):
            g7_ok = False
    gates.append(("Gate 7 (Type-4 inversion, even d>=6)", g7_ok, g7_cnt))

    # Gate 8: Table 1 exact benchmark witnesses (12 rows)
    witnesses = [
        (4, 2, 1, 1, 23, 12, 0, 0),
        (6, 2, 0, 2, 47, 26, 4, 3),
        (5, 2, 2, 3, 29, 18, 6, 4),
        (6, 3, 3, 2, 86, 45, 3, 2),
        (4, 3, 1, 3, 34, 21, 7, 5),
        (4, 4, 1, 2, 58, 31, 3, 2),
        (5, 4, 2, 4, 74, 46, 17, 14),
        (7, 4, 4, 3, 158, 87, 15, 13),
        (8, 5, 5, 2, 303, 154, 4, 3),
        (6, 5, 3, 3, 169, 90, 10, 8),
        (5, 6, 2, 4, 139, 84, 28, 25),
        (9, 6, 6, 3, 459, 244, 28, 26),
    ]
    g8_ok = True
    for (p, d, exp_r, exp_t, exp_F, exp_g, exp_sd, exp_gap) in witnesses:
        _, r = residue_qr(p, d)
        t_d, F_d, g_d, sd_d, gap_d = direct_apery_invariants(p, d)
        if (r != exp_r or t_d != exp_t or F_d != exp_F or g_d != exp_g
                or sd_d != exp_sd or gap_d != exp_gap
                or gap_fn(p, d) != exp_gap):
            g8_ok = False
    gates.append(("Gate 8 (Table 1 witnesses)", g8_ok, len(witnesses)))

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

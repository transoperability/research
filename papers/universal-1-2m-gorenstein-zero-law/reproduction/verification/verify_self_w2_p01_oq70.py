"""Pure-integer verifier for S_{w,2}(p, d) = <x-d, x-w, ..., x+w>.

Audits the w-independent Gorenstein zero residue r0 == 1 - 2m (mod T),
the m=3 six-point colength and generator stencils (w=3..7), the m=3 odd-w
twin-peak midpoint crater (w=3,5,7), the m=2 odd-w midpoint spike triple
(w=3,5,7), and the full 18-pair grid (w=2..7, m=1..3) with
x = p*d + 2, d = 2 - w + 2*w*m, and T = 2*(w*m + 1).

Uses the exact pseudo-Frobenius reduction: K_S is generated as an S-module
by {F - f : f in PF(S)}, so (S : K_S) = {y in S : y + (F - f) in S for all
f in PF(S)} and tr(S) = K_S + (S : K_S). Imports only sys; zero floats,
zero /, //, %, and zero assert statements. Compatible with Python 3.9+.
"""

import sys


def is_even(n):
    return (n & 1) == 0


def half(n):
    return n >> 1


def popcount(x):
    """Exact bit population count compatible with Python 3.9+."""
    if hasattr(x, "bit_count"):
        return x.bit_count()
    cnt = 0
    while x != 0:
        x &= x - 1
        cnt += 1
    return cnt


def divmod_pos(a, b):
    """Exact integer quotient and remainder for a >= 0, b > 0 using bit shifts."""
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


def mod_pos(a, b):
    while a < 0:
        a += b
    _, rem = divmod_pos(a, b)
    return rem


def direct_colen_and_mu(p, d, w):
    """Exact pure-integer computation of (colen(tr(S)), mu(tr(S))) via Ap(S, x-d) and PF(S)."""
    x = p * d + 2
    m = x - d
    gens = [m]
    for j in range(-w, w + 1):
        gens.append(x + j)

    inf_val = 1000000000000
    dist = [inf_val] * m
    dist[0] = 0
    heap = [(0, 0)]

    def heap_push(item):
        heap.append(item)
        idx = len(heap) - 1
        while idx > 0:
            parent = (idx - 1) >> 1
            if heap[idx][0] < heap[parent][0]:
                heap[idx], heap[parent] = heap[parent], heap[idx]
                idx = parent
            else:
                break

    def heap_pop():
        top = heap[0]
        last = heap.pop()
        if heap:
            heap[0] = last
            idx = 0
            n = len(heap)
            while True:
                left = (idx << 1) + 1
                right = left + 1
                smallest = idx
                if left < n and heap[left][0] < heap[smallest][0]:
                    smallest = left
                if right < n and heap[right][0] < heap[smallest][0]:
                    smallest = right
                if smallest != idx:
                    heap[idx], heap[smallest] = heap[smallest], heap[idx]
                    idx = smallest
                else:
                    break
        return top

    while heap:
        val, rem = heap_pop()
        if val != dist[rem]:
            continue
        for g in gens:
            nv = val + g
            nr = rem + g
            while nr >= m:
                nr -= m
            if nv < dist[nr]:
                dist[nr] = nv
                heap_push((nv, nr))

    # Minimal generators of S: non-zero Apéry elements not expressible as a sum of two others
    # Actually we only need to check maximal elements of Ap(S, m) under the S-poset for PF(S).
    # f in PF(S) <=> f + m = a_r is maximal in Ap(S, m) w.r.t. <=_S (i.e., a_r + g > a_{(r+g) mod m} for all g in gens \ {m}).
    non_pivot_gens = gens[1:]
    pf = []
    frob = 0
    for r in range(m):
        ar = dist[r]
        if ar == 0:
            continue
        if ar - m > frob:
            frob = ar - m
        is_max = True
        for g in non_pivot_gens:
            nr = r + g
            while nr >= m:
                nr -= m
            if ar + g == dist[nr]:
                is_max = False
                break
        if is_max:
            pf.append(ar - m)

    # Canonical module generators: c_j = F - f_j for f_j in PF(S)
    k_gens = [frob - f for f in pf]

    # Compute Apéry thresholds for (S : K_S):
    # y in (S : K_S) <=> for every c in k_gens, y + c in S
    # <=> for residue r = y mod m, y >= max_{c in k_gens} (dist[(r + c) mod m] - c).
    # Also y in S requires y >= dist[r]. (Since 0 in K_S, 0 in k_gens holds when frob in PF(S).)
    colon_min = [0] * m
    for r in range(m):
        req = dist[r]
        for c in k_gens:
            nr = r + c
            while nr >= m:
                nr -= m
            cand = dist[nr] - c
            if cand > req:
                req = cand
        # Align req up to a value congruent to r mod m if needed (req is already == r mod m!)
        colon_min[r] = req

    # Compute Apéry thresholds for tr(S) = K_S + (S : K_S):
    # t in tr(S) <=> exists c in k_gens such that t - c in (S : K_S)
    # <=> for residue r = t mod m, t >= min_{c in k_gens} (colon_min[(r - c) mod m] + c).
    tr_min = [inf_val] * m
    for r in range(m):
        best = inf_val
        for c in k_gens:
            nr = r - c
            while nr < 0:
                nr += m
            while nr >= m:
                nr -= m
            cand = colon_min[nr] + c
            if cand < best:
                best = cand
        tr_min[r] = best

    # colen(tr(S)) = |S \ tr(S)| = sum_{r=0}^{m-1} (tr_min[r] - dist[r]) / m
    colen = 0
    for r in range(m):
        diff = tr_min[r] - dist[r]
        q_step, _ = divmod_pos(diff, m)
        colen += q_step

    # mu(tr(S)) = |{t in tr(S) : t - g not in tr(S) for all g in gens}|.
    # For each residue r, t = tr_min[r] + k*m cannot be minimal if k >= 1 (since t - m in tr(S)).
    # Thus only the m elements tr_min[r] can be minimal generators!
    mu = 0
    for r in range(m):
        tr_r = tr_min[r]
        minimal = True
        for g in non_pivot_gens:
            nr = r - g
            while nr < 0:
                nr += m
            while nr >= m:
                nr -= m
            if tr_r - g >= tr_min[nr]:
                minimal = False
                break
        if minimal:
            mu += 1

    return colen, mu


def run_all(neg_shift):
    cache = {}

    def eval_cm(p, d, w):
        key = (p, d, w)
        if key not in cache:
            cache[key] = direct_colen_and_mu(p, d, w)
        return cache[key]

    gates = []

    # G1: Even-w unified zero r0 == 1 - 2m (mod T) and antipode r0 + T/2 (7 core pairs)
    even_pairs = [(2, 1), (2, 2), (2, 3), (4, 1), (4, 2), (4, 3), (6, 1)]
    ok = 0
    for w, m in even_pairs:
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m + neg_shift, T)
        r1 = mod_pos(r0 + half(T), T)
        c0, u0 = eval_cm(2 * T + r0, d, w)
        c1, u1 = eval_cm(2 * T + r1, d, w)
        if c0 == 0 and u0 == 1 and c1 == 0 and u1 == 1:
            ok += 1
    gates.append(("G1 even-w core unified zero 1-2m & +T/2", ok, len(even_pairs)))

    # G2: Odd-w unified zero r0 == 1 - 2m (mod T) (6 core pairs)
    odd_pairs = [(3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (5, 3)]
    ok = 0
    for w, m in odd_pairs:
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m + neg_shift, T)
        c0, u0 = eval_cm(2 * T + r0, d, w)
        if c0 == 0 and u0 == 1:
            ok += 1
    gates.append(("G2 odd-w core unified zero 1-2m", ok, len(odd_pairs)))

    # G3: Algebraic collapse identity across w=2..7, m=1..3 (18 checks)
    ok = 0
    tot = 0
    for w in [2, 3, 4, 5, 6, 7]:
        for m in [1, 2, 3]:
            tot += 1
            T = 2 * (w * m + 1)
            r_new = mod_pos(1 - 2 * m + neg_shift, T)
            if is_even(w):
                r_old = mod_pos((w - 2) * m + 2, T)
                if r_new == mod_pos(r_old + half(T), T):
                    ok += 1
            else:
                r_old = mod_pos(2 * (w - 1) * m + 3, T)
                if r_new == r_old:
                    ok += 1
    gates.append(("G3 algebraic identity old == 1-2m (mod T)", ok, tot))

    # G4: m=3 six-point colength stencil [0, 2w+1, 4w+2, 6w+3, 4w+7, 2w+5] for w=3..5
    w_core = [3, 4, 5]
    ok = 0
    for w in w_core:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        expected = [
            0 + neg_shift,
            2 * w + 1 + neg_shift,
            4 * w + 2 + neg_shift,
            6 * w + 3 + neg_shift,
            4 * w + 7 + neg_shift,
            2 * w + 5 + neg_shift,
        ]
        got = [eval_cm(2 * T + mod_pos(r0 + k, T), d, w)[0] for k in range(6)]
        if got == expected:
            ok += 1
    gates.append(("G4 m=3 six-point colen stencil (w=3,4,5)", ok, len(w_core)))

    # G5: m=3 six-point mu stencil [1, 2w+2, 2w+1, 3w+1, 4w-1, 2w+2] for w=3..5
    ok = 0
    for w in w_core:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        expected = [
            1 + neg_shift,
            2 * w + 2 + neg_shift,
            2 * w + 1 + neg_shift,
            3 * w + 1 + neg_shift,
            4 * w - 1 + neg_shift,
            2 * w + 2 + neg_shift,
        ]
        got = [eval_cm(2 * T + mod_pos(r0 + k, T), d, w)[1] for k in range(6)]
        if got == expected:
            ok += 1
    gates.append(("G5 m=3 six-point mu stencil (w=3,4,5)", ok, len(w_core)))

    # G6: m=3 odd-w midpoint crater (colen, mu) = (6w+5, 3w) at k=T/2 for w=3,5
    odd_m3 = [3, 5]
    ok = 0
    for w in odd_m3:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        mid = half(T)
        c, u = eval_cm(2 * T + mod_pos(r0 + mid, T), d, w)
        if c == 6 * w + 5 + neg_shift and u == 3 * w + neg_shift:
            ok += 1
    gates.append(("G6 m=3 odd-w midpoint crater (w=3,5)", ok, len(odd_m3)))

    # G7: m=3 odd-w twin peaks (colen, mu) = (6w+4, 4w+2) at k=T/2 +/- 1 for w=3,5
    ok = 0
    for w in odd_m3:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        mid = half(T)
        cm, um = eval_cm(2 * T + mod_pos(r0 + mid - 1, T), d, w)
        cp, up = eval_cm(2 * T + mod_pos(r0 + mid + 1, T), d, w)
        tc = 6 * w + 4 + neg_shift
        tu = 4 * w + 2 + neg_shift
        if cm == tc and um == tu and cp == tc and up == tu:
            ok += 1
    gates.append(("G7 m=3 odd-w twin peaks (w=3,5)", ok, len(odd_m3)))

    # G8: Extended m=3 stencil (w=6,7) and crater/twin peaks at (7,3)
    ext_m3 = [6, 7]
    ok = 0
    for w in ext_m3:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        exp_c = [0 + neg_shift, 2 * w + 1 + neg_shift, 4 * w + 2 + neg_shift,
                 6 * w + 3 + neg_shift, 4 * w + 7 + neg_shift, 2 * w + 5 + neg_shift]
        exp_u = [1 + neg_shift, 2 * w + 2 + neg_shift, 2 * w + 1 + neg_shift,
                 3 * w + 1 + neg_shift, 4 * w - 1 + neg_shift, 2 * w + 2 + neg_shift]
        got_c = [eval_cm(2 * T + mod_pos(r0 + k, T), d, w)[0] for k in range(6)]
        got_u = [eval_cm(2 * T + mod_pos(r0 + k, T), d, w)[1] for k in range(6)]
        if got_c == exp_c and got_u == exp_u:
            ok += 1
    w7, m3 = 7, 3
    T7 = 2 * (w7 * m3 + 1)
    d7 = 2 - w7 + 2 * w7 * m3
    r0_7 = mod_pos(1 - 2 * m3, T7)
    mid7 = half(T7)
    cm7, um7 = eval_cm(2 * T7 + mod_pos(r0_7 + mid7 - 1, T7), d7, w7)
    c0_7, u0_7 = eval_cm(2 * T7 + mod_pos(r0_7 + mid7, T7), d7, w7)
    cp7, up7 = eval_cm(2 * T7 + mod_pos(r0_7 + mid7 + 1, T7), d7, w7)
    if (cm7 == 6 * w7 + 4 + neg_shift and um7 == 4 * w7 + 2 + neg_shift
            and c0_7 == 6 * w7 + 5 + neg_shift and u0_7 == 3 * w7 + neg_shift
            and cp7 == 6 * w7 + 4 + neg_shift and up7 == 4 * w7 + 2 + neg_shift):
        ok += 1
    gates.append(("G8 m=3 extended stencils (w=6,7) & crater (7,3)", ok, 3))

    # G9: m=2 odd-w midpoint spike triple (w+2, 2w+2), (4w+3, 4w+2), (w+2, 2w+2) for w=3,5,7
    odd_m2 = [3, 5, 7]
    ok = 0
    for w in odd_m2:
        m = 2
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        mid = half(T)
        cm, um = eval_cm(2 * T + mod_pos(r0 + mid - 1, T), d, w)
        c0, u0 = eval_cm(2 * T + mod_pos(r0 + mid, T), d, w)
        cp, up = eval_cm(2 * T + mod_pos(r0 + mid + 1, T), d, w)
        if (cm == w + 2 + neg_shift and um == 2 * w + 2 + neg_shift
                and c0 == 4 * w + 3 + neg_shift and u0 == 4 * w + 2 + neg_shift
                and cp == w + 2 + neg_shift and up == 2 * w + 2 + neg_shift):
            ok += 1
    gates.append(("G9 m=2 odd-w midpoint spike triple (w=3,5,7)", ok, len(odd_m2)))

    # G10: Remaining 5 pairs completing the full w=2..7, m=1..3 zero grid: (6,2),(6,3),(7,1),(7,2),(7,3)
    extra_pairs = [(6, 2), (6, 3), (7, 1), (7, 2), (7, 3)]
    ok = 0
    for w, m in extra_pairs:
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m + neg_shift, T)
        c0, u0 = eval_cm(2 * T + r0, d, w)
        if is_even(w):
            r1 = mod_pos(r0 + half(T), T)
            c1, u1 = eval_cm(2 * T + r1, d, w)
            if c0 == 0 and u0 == 1 and c1 == 0 and u1 == 1:
                ok += 1
        else:
            if c0 == 0 and u0 == 1:
                ok += 1
    gates.append(("G10 extended zeros (6,2),(6,3),(7,1),(7,2),(7,3)", ok, len(extra_pairs)))

    passed = 0
    tot_items = 0
    ok_items = 0
    for name, g_ok, g_tot in gates:
        tot_items += g_tot
        ok_items += g_ok
        tag = "PASS" if g_ok == g_tot else "FAIL"
        if g_ok == g_tot:
            passed += 1
        sys.stdout.write(f"[{tag}] {name}: {g_ok}/{g_tot}\n")
    sys.stdout.write(f"ITEMS: {ok_items}/{tot_items}\n")
    sys.stdout.write(f"SUMMARY: {passed}/{len(gates)} PASS\n")
    return 0 if passed == len(gates) else 1


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        neg = False
    elif len(args) == 1 and args[0] == "--negative":
        neg = True
    else:
        sys.stderr.write(f"ERROR: invalid arguments: {args}\n")
        sys.exit(2)
    rc = run_all(1 if neg else 0)
    sys.exit(rc)


if __name__ == "__main__":
    main()

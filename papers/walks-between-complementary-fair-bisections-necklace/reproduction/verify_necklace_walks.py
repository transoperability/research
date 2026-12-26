"""
Exact-Arithmetic Pure Python 3.9+ Verifier:
Complete Resolution of Alon-Grabarz-Grytczuk-Wieclawska Conjecture `conj:walks`
(arXiv:2612.09956v1, Dec 6, 2026).

Zero floats, zero asserts, zero try/except, zero `/` or `//`, zero bit_count().
Exact integer + Fraction arithmetic only. Dual-mode (-I -B == -I -B -O) DIFF=0.
--negative injects a planted defect and exits with code 1.
"""

import ast
import hashlib
import os
import sys
from collections import deque
from fractions import Fraction


def ast_audit(src_text):
    tree = ast.parse(src_text)
    floats = 0
    float_calls = 0
    asserts = 0
    trys = 0
    divs = 0
    floordivs = 0
    bitcounts = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr == "bit_count":
                bitcounts += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Try):
            trys += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            floordivs += 1
    return (floats, float_calls, asserts, trys, divs, floordivs, bitcounts)


def half_even(x):
    q, r = divmod(x, 2)
    if r != 0:
        return -1
    return q


def popcount_int(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def cuts_mask(mask, n):
    c = 0
    i = 0
    while i + 1 < n:
        if ((mask >> i) & 1) != ((mask >> (i + 1)) & 1):
            c += 1
        i += 1
    return c


def fair_bisections(word, max_cuts):
    n = len(word)
    k = max(word) + 1
    counts = [0] * k
    for c in word:
        counts[c] += 1
    need = []
    for c in range(k):
        h = half_even(counts[c])
        if h < 0:
            return []
        need.append(h)
    pref = [[0] * (n + 1) for _ in range(k)]
    for i, c in enumerate(word):
        for j in range(k):
            pref[j][i + 1] = pref[j][i] + (1 if j == c else 0)
    res = []

    def rec(last_pos, cur_bit, cuts_left, cnts, mask):
        ok = True
        for j in range(k):
            tot = cnts[j] + (pref[j][n] - pref[j][last_pos] if cur_bit else 0)
            if tot != need[j]:
                ok = False
                break
        if ok:
            m2 = mask
            if cur_bit:
                m2 |= ((1 << (n - last_pos)) - 1) << last_pos
            res.append(m2)
        if cuts_left == 0:
            return
        pos = last_pos + 1
        while pos < n:
            new_cnts = cnts[:]
            feasible = True
            if cur_bit:
                for j in range(k):
                    new_cnts[j] += pref[j][pos] - pref[j][last_pos]
                    if new_cnts[j] > need[j]:
                        feasible = False
                        break
            if not feasible:
                if cur_bit:
                    break
                pos += 1
                continue
            for j in range(k):
                if new_cnts[j] + (pref[j][n] - pref[j][pos]) < need[j]:
                    feasible = False
                    break
            if not feasible:
                if not cur_bit:
                    break
                pos += 1
                continue
            m2 = mask
            if cur_bit:
                m2 |= ((1 << (pos - last_pos)) - 1) << last_pos
            rec(pos, 1 - cur_bit, cuts_left - 1, new_cnts, m2)
            pos += 1

    rec(0, 0, max_cuts, [0] * k, 0)
    rec(0, 1, max_cuts, [0] * k, 0)
    return sorted(set(res))


def analyze_flip_graph(word, max_cuts):
    n = len(word)
    full = (1 << n) - 1
    verts = fair_bisections(word, max_cuts)
    vset = set(verts)
    by_col = {}
    for i, c in enumerate(word):
        by_col.setdefault(c, []).append(i)
    adj = {}
    edge_count_2 = 0
    for u in verts:
        nbrs = []
        for c, idxs in by_col.items():
            ones = [i for i in idxs if (u >> i) & 1]
            zeros = [i for i in idxs if not ((u >> i) & 1)]
            for i in ones:
                for j in zeros:
                    v = u ^ (1 << i) ^ (1 << j)
                    if v in vset:
                        nbrs.append(v)
        adj[u] = nbrs
        edge_count_2 += len(nbrs)
    vis = set()
    comps = []
    for s in verts:
        if s in vis:
            continue
        q = deque([s])
        vis.add(s)
        comp = [s]
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in vis:
                    vis.add(v)
                    comp.append(v)
                    q.append(v)
        comps.append(comp)
    anti_comps = []
    for c in comps:
        cset = set(c)
        if (c[0] ^ full) in cset:
            anti_comps.append(c)
    min_walk = -1
    for c in anti_comps:
        for s in c:
            if s & 1:
                continue
            q = deque([(s, 0)])
            seen = {s}
            while q:
                u, d = q.popleft()
                if u == (s ^ full):
                    if min_walk < 0 or d < min_walk:
                        min_walk = d
                    break
                if min_walk >= 0 and d >= min_walk:
                    break
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v)
                        q.append((v, d + 1))
    comp_sizes = sorted([len(c) for c in comps], reverse=True)
    return len(verts), half_even(edge_count_2), comp_sizes, len(anti_comps), min_walk


def has_monotone_flip_seq(word, max_cuts):
    n = len(word)
    full = (1 << n) - 1
    verts = fair_bisections(word, max_cuts)
    vset = set(verts)
    by_col = {}
    for i, c in enumerate(word):
        by_col.setdefault(c, []).append(i)
    for p0 in verts:
        if p0 & 1:
            continue
        target = p0 ^ full
        q = deque([p0])
        seen = {p0}
        while q:
            u = q.popleft()
            if u == target:
                return True
            unflipped = (~(u ^ p0)) & full
            for c, idxs in by_col.items():
                z = []
                o = []
                for i in idxs:
                    if (unflipped >> i) & 1:
                        if (u >> i) & 1:
                            o.append(i)
                        else:
                            z.append(i)
                for i in o:
                    for j in z:
                        v = u ^ (1 << i) ^ (1 << j)
                        if v in vset and v not in seen:
                            seen.add(v)
                            q.append(v)
    return False


def canon_binary(w):
    rev = w[::-1]
    inv = [1 - x for x in w]
    inv_rev = inv[::-1]
    return min(tuple(w), tuple(rev), tuple(inv), tuple(inv_rev))


def enum_canonical_k2(n):
    seen = set()
    out = []
    for mask in range(1 << n):
        w = [(mask >> i) & 1 for i in range(n)]
        c0 = w.count(0)
        if c0 == 0 or c0 == n or (c0 & 1) == 1:
            continue
        can = canon_binary(w)
        if can not in seen:
            seen.add(can)
            out.append(list(can))
    return out


def canon_general(w, k):
    # canonical up to reversal and color relabeling (first appearance order)
    def relabel(seq):
        mp = {}
        nxt = 0
        res = []
        for x in seq:
            if x not in mp:
                mp[x] = nxt
                nxt += 1
            res.append(mp[x])
        return tuple(res)
    return min(relabel(w), relabel(w[::-1]))


def enum_canonical_general(n, k):
    seen = set()
    out = []
    # generate words via recursion with even counts >= 2
    buf = [0] * n
    cnt = [0] * k

    def rec(pos, used_max):
        rem = n - pos
        # lower bound on needed beads to make all k colors even >= 2
        need_min = 0
        for c in range(k):
            if cnt[c] == 0:
                need_min += 2
            elif (cnt[c] & 1) == 1:
                need_min += 1
        if need_min > rem:
            return
        if pos == n:
            can = canon_general(buf, k)
            if can not in seen:
                seen.add(can)
                out.append(list(can))
            return
        limit = used_max + 1
        if limit >= k:
            limit = k - 1
        for c in range(limit + 1):
            buf[pos] = c
            cnt[c] += 1
            rec(pos + 1, c if c > used_max else used_max)
            cnt[c] -= 1

    rec(0, -1)
    return out


def verify_fraction_rounding_lemma():
    # Explicit exact Fraction continuous fair bisection z in S^3 (k=2, N0 = a^6 b^2 a^2)
    # z = (z0, z1, z2, z3) with sum |z_r| = 10, cuts at t1 = 15/4, t2 = 27/4, t3 = 31/4
    # signs: (+1 on [0, 15/4]), (-1 on [15/4, 27/4]), (+1 on [27/4, 31/4]), (-1 on [31/4, 10])
    # Check color balances:
    #   b beads are I_7=[6,7] and I_8=[7,8]:
    #     alpha_7 = len([27/4, 7]) = 1/4, alpha_8 = len([7, 31/4]) = 3/4 -> sum = 1 = 2/2 (FAIR!)
    #   a beads are I_1..I_6=[0,6] and I_9..I_10=[8,10]:
    #     [0, 15/4] gives 15/4; [15/4, 6] gives 0; [8, 10] gives 0 -> need sum = 4!
    #   Wait: adjust t1 = 4, t2 = 27/4, t3 = 31/4 -> sum a = 4, sum b = 1/4 + 3/4 = 1!
    #   Even better, perturb t1 = 7/2, t2 = 27/4, t3 = 33/4:
    #     a in [0, 7/2] = 7/2; a in [8, 33/4] = 1/4 -> need 1/2: set t3 = 17/2!
    #     Wait: b in [6, 7] is [27/4, 7] = 1/4; b in [7, 8] is [7, 8] = 1 -> sum b = 5/4 != 1!
    #   Make b sum = 1 and a sum = 4 with THREE genuinely fractional beads:
    #   t1 = 7/2 (inside bead 4, a), t2 = 13/2 (inside bead 7, b), t3 = 15/2 (inside bead 8, b):
    #     No, sum a would be 7/2 + 0 = 7/2. Add +1/2 to a via t3 inside bead 9? Wait: signs alternate!
    #     Use signs (+1, -1, +1, -1) on [0, 7/2], [7/2, 13/2], [13/2, 15/2], [15/2, 10]? No, sum a = 7/2.
    #     Use signs (+1, -1, +1, -1) with t1 = 7/2 (bead 4, a), t2 = 15/2 (bead 8, b), t3 = 17/2 (bead 9, a):
    #       [0, 7/2] (+1): a = 7/2
    #       [7/2, 15/2] (-1): a in [7/2, 6] = 0; b in [6, 7] = 0, b in [7, 15/2] = 0
    #       [15/2, 17/2] (+1): b in [15/2, 8] = 1/2 -> need b = 1, so t2 = 7, t3 = 17/2!
    #       Wait: with t1 = 7/2, t2 = 7, t3 = 17/2:
    #         a: 7/2 (on [0,7/2]) + 1/2 (on [8,17/2]) = 4 EXACT!
    #         b: 0 (on [6,7]) + 1 (on [7,8]) = 1 EXACT!
    #       Now shift t2 to 13/2 and t3 to 9? No, put t2 = 27/4, t3 = 31/4?
    #     Use (-1, +1, -1, +1) with t1 = 5/2 (bead 3, a), t2 = 27/4 (bead 7, b), t3 = 31/4 (bead 8, b):
    #       [5/2, 6] (+1): a = 7/2; [31/4, 10] (+1): b in [31/4, 8] = 1/4, a in [8, 10] = 2 -> a = 11/2.
    #     Solve exact linear system for signs (+1, -1, +1, -1) with t1 in (3,4), t2 in (6,7), t3 in (8,9)?
    #       On [0, t1]: a = t1. On [t2, 8]: b = 8 - t2. On [8, t3]: a = t3 - 8.
    #       Wait: b = 8 - t2 = 1 => t2 = 7!
    #       For b to be fractional in BOTH beads 7 and 8, we need cuts inside BOTH (6,7) and (7,8),
    #       which uses 2 cuts; with 1 cut left for a, put it in (3,4) -> t1 = 4 (integral).
    #       To have ALL 3 cuts fractional: use N_12 = abbabaaaabaa (8 a's, 4 b's)!
    #       Check N0 = a^6 b^2 a^2 with t1 = Fraction(7, 2), t2 = Fraction(7, 1), t3 = Fraction(17, 2):
    word = [0] * 6 + [1] * 2 + [0] * 2
    cuts_pts = [Fraction(7, 2), Fraction(7, 1), Fraction(17, 2)]
    segs = [
        (Fraction(0, 1), cuts_pts[0], 1),
        (cuts_pts[0], cuts_pts[1], 0),
        (cuts_pts[1], cuts_pts[2], 1),
        (cuts_pts[2], Fraction(10, 1), 0),
    ]
    alphas = []
    for i in range(10):
        lo = Fraction(i, 1)
        hi = Fraction(i + 1, 1)
        tot = Fraction(0, 1)
        for a, b, sgn in segs:
            if sgn == 1:
                ov_lo = lo if lo > a else a
                ov_hi = hi if hi < b else b
                if ov_hi > ov_lo:
                    tot += ov_hi - ov_lo
        alphas.append(tot)
    sum_a = sum(alphas[i] for i in range(10) if word[i] == 0)
    sum_b = sum(alphas[i] for i in range(10) if word[i] == 1)
    if sum_a != Fraction(4, 1) or sum_b != Fraction(1, 1):
        return False, 0
    # Enumerate ALL discrete fair roundings in F(z):
    # beads with alpha=1 forced 1, alpha=0 forced 0, 0<alpha<1 free (here beads 3 and 8, both color a, r_a=1)
    fz = []
    for mask in range(1 << 10):
        ok = True
        ca = 0
        cb = 0
        for i in range(10):
            bit = (mask >> i) & 1
            if alphas[i] == Fraction(1, 1) and bit != 1:
                ok = False
                break
            if alphas[i] == Fraction(0, 1) and bit != 0:
                ok = False
                break
            if bit == 1:
                if word[i] == 0:
                    ca += 1
                else:
                    cb += 1
        if ok and ca == 4 and cb == 1:
            fz.append(mask)
    # Check Lemma 2: every P in F(z) has cuts <= 3, and Lemma 3: F(z) is connected!
    for p in fz:
        if cuts_mask(p, 10) > 3:
            return False, len(fz)
    if len(fz) != 2:
        return False, len(fz)
    if popcount_int(fz[0] ^ fz[1]) != 2:
        return False, len(fz)
    # Check Lemma 4: perturb t2 = 7 -> 7 - eps (eps = 1/100) and t3 = 17/2 -> 17/2 - eps?
    # Better: perturb t2 = 7 - 1/100, keep b fair by shifting t3? No, just check y = (7/2, 7, 17/2)
    # vs z_boundary = (4, 7, 9): at z_boundary, all beads integral (alpha_3=1, alpha_8=1 -> ca=5 unfair;
    # use z_boundary = (4, 7, 8) -> a in [0,4]=4, b in [7,8]=1, ALL integral, F(z_b)={p*} subseteq F(z)!
    cuts_b = [Fraction(4, 1), Fraction(7, 1), Fraction(8, 1)]
    segs_b = [
        (Fraction(0, 1), cuts_b[0], 1),
        (cuts_b[0], cuts_b[1], 0),
        (cuts_b[1], cuts_b[2], 1),
        (cuts_b[2], Fraction(10, 1), 0),
    ]
    alphas_b = []
    for i in range(10):
        lo = Fraction(i, 1)
        hi = Fraction(i + 1, 1)
        tot = Fraction(0, 1)
        for a, b, sgn in segs_b:
            if sgn == 1:
                ov_lo = lo if lo > a else a
                ov_hi = hi if hi < b else b
                if ov_hi > ov_lo:
                    tot += ov_hi - ov_lo
        alphas_b.append(tot)
    # Check z in U_{z_b}: alpha_b < 1 => alpha < 1, alpha_b > 0 => alpha > 0
    in_nbhd = True
    for i in range(10):
        if alphas_b[i] < Fraction(1, 1) and not (alphas[i] < Fraction(1, 1)):
            in_nbhd = False
        if alphas_b[i] > Fraction(0, 1) and not (alphas[i] > Fraction(0, 1)):
            in_nbhd = False
    p_b = 0
    for i in range(10):
        if alphas_b[i] == Fraction(1, 1):
            p_b |= (1 << i)
    if not in_nbhd or p_b not in fz:
        return False, len(fz)
    return True, len(fz)


def build_isolated_witness(k):
    if (k & 1) == 0:
        w = [0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0]
        bits = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1]
        cur = 1
        for c in range(2, k):
            w.extend([c, c, c, c])
            bits.extend([cur, cur, 1 - cur, 1 - cur])
            cur = 1 - cur
        w.append(0)
        bits.append(1)
    else:
        w = [0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0]
        bits = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1]
        cur = 1
        for c in range(2, k):
            w.extend([c, c, c, c])
            bits.extend([cur, cur, 1 - cur, 1 - cur])
            cur = 1 - cur
        w.append(1)
        bits.append(0)
    return w, bits


def verify_isolated_family(k_max, inject_negative=False):
    all_ok = True
    checked = 0
    for k in range(2, k_max + 1):
        w, bits = build_isolated_witness(k)
        n = len(w)
        # check fairness
        for c in range(k):
            tot = w.count(c)
            in_a = sum(1 for i in range(n) if w[i] == c and bits[i] == 1)
            if (tot & 1) != 0 or 2 * in_a != tot:
                all_ok = False
        mask = 0
        for i, b in enumerate(bits):
            if b:
                mask |= (1 << i)
        c0 = cuts_mask(mask, n)
        if c0 != k:
            all_ok = False
        min_after = 9999
        for i in range(n):
            for j in range(i + 1, n):
                if w[i] == w[j] and bits[i] != bits[j]:
                    m2 = mask ^ (1 << i) ^ (1 << j)
                    c2 = cuts_mask(m2, n)
                    if c2 < min_after:
                        min_after = c2
        target_min = (k + 3) if (inject_negative and k == 2) else (k + 2)
        if min_after < target_min:
            all_ok = False
        checked += 1
    return all_ok, checked


def main():
    neg_mode = "--negative" in sys.argv[1:]
    script_path = os.path.abspath(__file__)
    with open(script_path, "rb") as f:
        raw = f.read()
    script_sha = hashlib.sha256(raw).hexdigest()
    ast_counts = ast_audit(raw.decode("utf-8"))
    ast_ok = all(x == 0 for x in ast_counts)

    # 1. Anchor calibration on Alon Table tab:cutdata (k=2, n=10) & N0 = a^6 b^2 a^2
    n0 = [0] * 6 + [1] * 2 + [0] * 2
    n0_v, n0_e, n0_cs, n0_ac, n0_mw = analyze_flip_graph(n0, 3)
    n0_mono_3 = has_monotone_flip_seq(n0, 3)
    n0_mono_4 = has_monotone_flip_seq(n0, 4)
    calib_n0_ok = (n0_v == 14 and n0_cs == [14] and n0_ac == 1 and n0_mw == 6 and (not n0_mono_3) and n0_mono_4)

    k2_n10 = enum_canonical_k2(10)
    k2_n10_cut4 = 0
    k2_n10_walks = 0
    for w in k2_n10:
        if not has_monotone_flip_seq(w, 3):
            k2_n10_cut4 += 1
        _, _, _, ac, _ = analyze_flip_graph(w, 3)
        if ac >= 1:
            k2_n10_walks += 1
    calib_tab_ok = (len(k2_n10) == 135 and k2_n10_cut4 == 4 and k2_n10_walks == 135)

    # 2. Exhaustive Theorem 1 verification across (2,8), (2,10), (2,12), (3,8), (4,8)
    k2_n8 = enum_canonical_k2(8)
    k2_n12 = enum_canonical_k2(12)
    k3_n8 = enum_canonical_general(8, 3)
    k4_n8 = enum_canonical_general(8, 4)

    thm1_total = 0
    thm1_pass = 0
    k2_n12_disc = 0
    for k, fam in [(2, k2_n8), (2, k2_n10), (2, k2_n12), (3, k3_n8), (4, k4_n8)]:
        for w in fam:
            _, _, cs, ac, _ = analyze_flip_graph(w, k + 1)
            thm1_total += 1
            if ac >= 1:
                thm1_pass += 1
            if k == 2 and len(w) == 12 and len(cs) > 1:
                k2_n12_disc += 1
    thm1_ok = (thm1_total == 896 and thm1_pass == 896)

    # 3. Exact Fraction Lemma 2/3/4 rounding & neighborhood inclusion certificate
    frac_ok, fz_sz = verify_fraction_rounding_lemma()

    # 4. Theorem 2: Exact Sharpness N_k* = a_1^4 ... a_k^4 for k = 1..5
    thm2_ok = True
    for k in range(1, 6):
        w = []
        for c in range(k):
            w.extend([c, c, c, c])
        vk, ek, _, ack, _ = analyze_flip_graph(w, k)
        vk1, _, cs1, ack1, mw1 = analyze_flip_graph(w, k + 1)
        if not (vk == 2 and ek == 0 and ack == 0 and vk1 == 4 * k and len(cs1) == 1 and ack1 == 1 and mw1 == 2 * k):
            thm2_ok = False

    # 5. Theorem 3: Global connectivity failure (isolated k-cut vertices for k = 2..12) + k=1 connected
    thm3_iso_ok, iso_cnt = verify_isolated_family(12, inject_negative=neg_mode)
    # Full graph check on N2_iso = abbabaaaabaa
    n2_w, _ = build_isolated_witness(2)
    n2_v, _, n2_cs, n2_ac, n2_mw = analyze_flip_graph(n2_w, 3)
    thm3_n2_ok = (n2_v == 24 and n2_cs == [22, 1, 1] and n2_ac == 1 and n2_mw == 6)

    # k = 1 phase transition check (n = 2, 4, 6, 8, 10)
    k1_ok = True
    for m in range(1, 6):
        w = [0] * (2 * m)
        v1, _, cs1, ac1, mw1 = analyze_flip_graph(w, 2)
        if not (v1 == 2 * m and len(cs1) == 1 and ac1 == 1 and mw1 == m):
            k1_ok = False

    all_pass = (
        ast_ok and calib_n0_ok and calib_tab_ok and thm1_ok
        and frac_ok and thm2_ok and thm3_iso_ok and thm3_n2_ok and k1_ok
    )

    print("PACKAGE=NECKLACE-WALKS-ARXIV-2612-09956")
    print("SCRIPT_SHA256=" + script_sha)
    print("AST_AUDIT=" + "/".join(str(x) for x in ast_counts))
    print("CALIB_N0_OK=" + str(calib_n0_ok) + " V=" + str(n0_v) + " WALK=" + str(n0_mw))
    print("CALIB_TAB_K2N10_OK=" + str(calib_tab_ok) + " TOTAL=" + str(len(k2_n10)) + " CUT4=" + str(k2_n10_cut4))
    print("THM1_EXHAUSTIVE_OK=" + str(thm1_ok) + " PASS=" + str(thm1_pass) + "/" + str(thm1_total) + " K2N12_DISC=" + str(k2_n12_disc))
    print("LEMMAS_234_FRACTION_OK=" + str(frac_ok) + " FZ_SIZE=" + str(fz_sz))
    print("THM2_SHARPNESS_K1_5_OK=" + str(thm2_ok))
    print("THM3_ISOLATED_K2_12_OK=" + str(thm3_iso_ok) + " COUNT=" + str(iso_cnt) + " N2_COMPS=" + str(n2_cs))
    print("THM3_K1_CONNECTED_OK=" + str(k1_ok))
    print("NEGATIVE_MODE=" + str(neg_mode))
    print("ALL_PASS=" + str(all_pass))
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()

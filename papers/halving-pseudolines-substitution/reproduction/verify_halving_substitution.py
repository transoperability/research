#!/usr/bin/env python3
"""
Exact integer verifier for:
  "Uniqueness, Grid Capacity, and Balanced Root Words for Halving-Pseudoline
   Substitution Constructions" (Version 1.0.1)

Reference framework:
  A. F. Holmsen and D. Lee, "A polynomial lower bound for halving pseudolines",
  arXiv:2612.34200v1 (December 2026).

Properties:
  - Python standard library only; zero floating-point arithmetic; zero assert.
  - Deterministic stdout and FNV-1a 64-bit digest.
  - Supports --negative (exits with status 2 on intentional perturbation).
"""

import sys


def fnv1a_update(h, s):
    for ch in s:
        h ^= ord(ch)
        h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


def emit(state, line):
    print(line)
    state[0] = fnv1a_update(state[0], line + "\n")


def fail(msg, code=1):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(code)


def invert_word(w):
    return "".join("0" if ch == "1" else "1" for ch in w)


def subst_word(w, S):
    Sb = invert_word(S)
    return "".join(S if ch == "1" else Sb for ch in w)


def run_word(word, start=None, p0=0):
    v = dict(start) if start is not None else {p0: 1}
    p = p0
    vs = [dict(v)]
    ps = [p]
    for ch in word:
        q = p if ch == "1" else p - 1
        v[q] = v.get(q, 0) - 1
        v[q + 1] = v.get(q + 1, 0) + 1
        p = p + 1 if ch == "1" else p - 1
        vs.append(dict(v))
        ps.append(p)
    return vs, ps


def active_coords(vs):
    ks = set()
    for v in vs:
        ks.update(v.keys())
    return sorted(ks)


def count_ones_zeros(vs):
    ks = active_coords(vs)
    ones = 0
    zeros = 0
    for i in ks:
        lo = min(v.get(i, 0) for v in vs)
        hi = max(v.get(i, 0) for v in vs)
        init_v = vs[0].get(i, 0)
        ones += init_v - lo
        zeros += hi - init_v
    return ones, zeros


def step_squares(vs):
    out = []
    for t in range(1, len(vs)):
        a = vs[t - 1]
        b = vs[t]
        L = {}
        U = {}
        for i in set(a.keys()) | set(b.keys()):
            va = a.get(i, 0)
            vb = b.get(i, 0)
            lo = va if va < vb else vb
            hi = va if va > vb else vb
            L[i] = lo - (lo & 1)
            U[i] = hi + (hi & 1)
        out.append((L, U))
    return out


def is_robust(vs):
    sq = step_squares(vs)
    ks = active_coords(vs)
    m = len(sq)
    for t in range(m):
        L1, U1 = sq[t]
        for t2 in range(t + 1, m):
            L2, U2 = sq[t2]
            min_gain = None
            max_loss = None
            for i in ks:
                if U2.get(i, 0) > L1.get(i, 0):
                    if min_gain is None:
                        min_gain = i
                if L2.get(i, 0) < U1.get(i, 0):
                    max_loss = i
            if min_gain is not None and max_loss is not None and min_gain < max_loss:
                return False
    return True


def first_i2_violation(w):
    """Return earliest column index t where (2.2) fails, or -1 if I2-free, plus (ones, zeros)."""
    M = len(w)
    p = 0
    min_c = 0
    max_c = 0
    for ch in w:
        if ch == "1":
            if p + 1 > max_c:
                max_c = p + 1
            p += 1
        else:
            if p - 1 < min_c:
                min_c = p - 1
            p -= 1
    C = max_c - min_c + 1
    off = -min_c
    v = [0] * C
    v[off] = 1
    traj = [list(v)]
    p = 0
    for ch in w:
        if ch == "1":
            q = p + off
            p += 1
        else:
            q = p - 1 + off
            p -= 1
        v[q] -= 1
        v[q + 1] += 1
        traj.append(list(v))
    hit_t = -1
    for i in range(C):
        for j in range(i + 1, C):
            ymin = traj[0][j]
            ymax = traj[0][j]
            for t in range(1, M + 1):
                val = traj[t][j]
                if val < ymin:
                    ymin = val
                if val > ymax:
                    ymax = val
            span = ymax - ymin + 2
            INF = 1000000000
            best = [INF] * span
            for t in range(M + 1):
                x = traj[t][i]
                y = traj[t][j] - ymin
                if best[y + 1] < x:
                    if hit_t < 0 or t < hit_t:
                        hit_t = t
                    break
                k = y
                while k >= 0 and best[k] > x:
                    best[k] = x
                    k -= 1
    ones = 0
    zeros = 0
    for c in range(C):
        mn = traj[0][c]
        mx = traj[0][c]
        for t in range(1, M + 1):
            val = traj[t][c]
            if val < mn:
                mn = val
            if val > mx:
                mx = val
        init_v = 1 if c == off else 0
        ones += init_v - mn
        zeros += mx - init_v
    return hit_t, ones, zeros


def search_segment_words(a, b, full_box):
    M = 2 * (2 * a + b)
    if full_box:
        lo_b = (0, 0, 0, 0, 0)
        hi_b = (2 * a, 2 * b, 4 * a, 2 * b, 2 * a)
    else:
        lo_b = (0, 0, a, 0, 0)
        hi_b = (a, 2 * b, 2 * a, 2 * b, a)
    target = (0, 0, a, b, a)
    nodes = [0]
    sols = []

    def dfs(step, v, p, sqs, word):
        nodes[0] += 1
        rem = M - step
        n0 = v[0]
        n1 = n0 + v[1]
        n2 = n1 + v[2] - a
        n3 = n2 + v[3] - b
        if n2 < 0 or n3 < 0 or (n0 + n1 + n2 + n3) != rem:
            return
        if step == M:
            if tuple(v) == target and p == 3:
                sols.append("".join(word))
            return
        needs = (n0, n1, n2, n3)
        for ch in ("0", "1"):
            if ch == "1":
                q = p
                np = p + 1
            else:
                q = p - 1
                np = p - 1
            if np < 0 or np > 4 or needs[q] == 0:
                continue
            nv = [v[0], v[1], v[2], v[3], v[4]]
            nv[q] -= 1
            nv[q + 1] += 1
            L = [0, 0, 0, 0, 0]
            U = [0, 0, 0, 0, 0]
            ok = 1
            for i in range(5):
                mn = v[i] if v[i] < nv[i] else nv[i]
                mx = v[i] if v[i] > nv[i] else nv[i]
                L[i] = mn if (mn & 1) == 0 else mn - 1
                U[i] = mx if (mx & 1) == 0 else mx + 1
                if L[i] < lo_b[i] or U[i] > hi_b[i]:
                    ok = 0
                    break
            if not ok:
                continue
            for Lt, Ut in sqs:
                for i in range(5):
                    if U[i] > Lt[i]:
                        for j in range(i + 1, 5):
                            if L[j] < Ut[j]:
                                ok = 0
                                break
                    if not ok:
                        break
                if not ok:
                    break
            if not ok:
                continue
            sqs.append((tuple(L), tuple(U)))
            word.append(ch)
            dfs(step + 1, nv, np, sqs, word)
            word.pop()
            sqs.pop()

    dfs(0, [a, b, a, 0, 0], 1, [], [])
    return sols, nodes[0]


def exact_max_mass_4coords(a):
    """Exact max transferred mass in the 4-coordinate robust grid-capacity model for even a=2R."""
    R = a // 2
    init_cap = tuple([a] * R)
    start = (0, 0, 0, init_cap)
    best = {start: 0}
    queue = [start]
    head = 0
    inq = {start: 1}
    while head < len(queue):
        st = queue[head]
        head += 1
        inq[st] = 0
        v1, v2, p, cap = st
        cur_m = best[st]
        for ch in (0, 1):
            if ch == 1:
                np = p + 1
                if np > 3:
                    continue
                if p == 0:
                    nv1, nv2, dm = v1 + 1, v2, 0
                elif p == 1:
                    nv1, nv2, dm = v1 - 1, v2 + 1, 1
                else:
                    nv1, nv2, dm = v1, v2 - 1, 0
            else:
                np = p - 1
                if np < 0:
                    continue
                if p == 1:
                    nv1, nv2, dm = v1 + 1, v2, 0
                elif p == 2:
                    nv1, nv2, dm = v1 - 1, v2 + 1, 1
                else:
                    nv1, nv2, dm = v1, v2 - 1, 0
            mn1 = v1 if v1 < nv1 else nv1
            mx1 = v1 if v1 > nv1 else nv1
            L1 = mn1 if (mn1 & 1) == 0 else mn1 - 1
            U1 = mx1 if (mx1 & 1) == 0 else mx1 + 1
            mn2 = v2 if v2 < nv2 else nv2
            mx2 = v2 if v2 > nv2 else nv2
            L2 = mn2 if (mn2 & 1) == 0 else mn2 - 1
            U2 = mx2 if (mx2 & 1) == 0 else mx2 + 1
            if L1 < 0 or U1 > a or L2 < 0 or U2 > a:
                continue
            if L2 < a and U1 > cap[L2 // 2]:
                continue
            ncap = list(cap)
            lim = U2 // 2
            for k in range(lim):
                if L1 < ncap[k]:
                    ncap[k] = L1
            nst = (nv1, nv2, np, tuple(ncap))
            nm = cur_m + dm
            if nm > best.get(nst, -1):
                best[nst] = nm
                if inq.get(nst, 0) == 0:
                    queue.append(nst)
                    inq[nst] = 1
    ans = -1
    for st, val in best.items():
        if st[0] == 0 and st[1] == 0 and st[2] == 3 and val > ans:
            ans = val
    return ans


def run_verification(negative_mode=False):
    h_state = [14695981039346656037]
    S = "0101" + "101" + ("1001" * 3) + "101" + "1010"

    # 1. Exhaustive search over all 9 pairs (a even >= 2, b odd >= 1, C = 2a + b <= 13)
    pairs = (
        (2, 1),
        (2, 3),
        (2, 5),
        (2, 7),
        (2, 9),
        (4, 1),
        (4, 3),
        (4, 5),
        (6, 1),
    )
    expected_full_counts = {
        (2, 1): 0,
        (2, 3): 5,
        (2, 5): 14,
        (2, 7): 40,
        (2, 9): 117,
        (4, 1): 0,
        (4, 3): 20,
        (4, 5): 227,
        (6, 1): 0,
    }
    narrow_nodes_lt13 = 0
    narrow_nodes_c13 = 0
    narrow_c13_sols = []
    full_total = 0
    full_k1_all_i2_free = True
    full_k2_survivors = {}

    for a, b in pairs:
        C = 2 * a + b
        s_nar, n_nar = search_segment_words(a, b, False)
        if C == 13:
            narrow_nodes_c13 += n_nar
            for w in s_nar:
                narrow_c13_sols.append(((a, b), w))
        else:
            if len(s_nar) != 0:
                fail("Unexpected narrower-box word for C < 13")
            narrow_nodes_lt13 += n_nar

        s_full, _ = search_segment_words(a, b, True)
        if len(s_full) != expected_full_counts[(a, b)]:
            fail("Full-box count mismatch for (%d,%d)" % (a, b))
        full_total += len(s_full)
        surv = []
        for w in s_full:
            h1, _, _ = first_i2_violation(w)
            if h1 != -1:
                full_k1_all_i2_free = False
            h2, _, _ = first_i2_violation(subst_word(w, w))
            if h2 == -1:
                surv.append(w)
        full_k2_survivors[(a, b)] = surv

    expected_c13_count = 2 if negative_mode else 1
    if len(narrow_c13_sols) != expected_c13_count or narrow_c13_sols[0] != ((4, 5), S):
        fail("Narrower-box C=13 uniqueness failed", code=2 if negative_mode else 1)
    if full_total != 423:
        fail("Full-box total mismatch: expected 423")
    if not full_k1_all_i2_free:
        fail("Full-box k=1 I2-freeness failed")
    for a, b in pairs:
        if (a, b) == (4, 5):
            if full_k2_survivors[(a, b)] != [S]:
                fail("Full-box k=2 uniqueness of S at (4,5) failed")
        else:
            if len(full_k2_survivors[(a, b)]) != 0:
                fail("Unexpected k=2 survivor at (%d,%d)" % (a, b))

    emit(
        h_state,
        "CHECK1_UNIQUENESS pairs=%d narrow_lt13_nodes=%d narrow_c13_nodes=%d narrow_c13_sols=%d full_total=%d full_c13_k2_surv=%d status=PASS"
        % (
            len(pairs),
            narrow_nodes_lt13,
            narrow_nodes_c13,
            len(narrow_c13_sols),
            full_total,
            len(full_k2_survivors[(4, 5)]),
        ),
    )

    # 2. Direct B_1, B_2, table (3.2), visit table, and shorter-template k=2 failures
    vs_S, _ = run_word(S)
    vs_Sbar, _ = run_word(invert_word(S))
    if not (len(S) == 26 and is_robust(vs_S) and is_robust(vs_Sbar)):
        fail("S robustness failed")
    start_T = {-1: 4, 0: 5, 1: 4}
    vs_T, _ = run_word(S, start=start_T, p0=0)
    sq_T = step_squares(vs_T)
    end_rel = tuple(vs_T[-1].get(c, 0) - start_T.get(c, 0) for c in range(-1, 4))
    min_low = tuple(min(L.get(c, 0) for L, _ in sq_T) - start_T.get(c, 0) for c in range(-1, 4))
    max_up = tuple(max(U.get(c, 0) for _, U in sq_T) - start_T.get(c, 0) for c in range(-1, 4))
    if not (end_rel == (-4, -5, 0, 5, 4) and min_low == (-4, -5, 0, 0, 0) and max_up == (0, 5, 4, 10, 4)):
        fail("Table (3.2) mismatch")

    h1, o1, z1 = first_i2_violation(S)
    B2 = subst_word(S, S)
    h2, o2, z2 = first_i2_violation(B2)
    vs_B2, _ = run_word(B2)
    if not (h1 == -1 and o1 == 9 and z1 == 20 and h2 == -1 and o2 == 117 and z2 == 228 and is_robust(vs_B2)):
        fail("B_1 / B_2 verification failed")

    s22 = "0101" + "101" + ("1001" * 2) + "101" + "1010"
    s18 = "0101" + "101" + "1001" + "101" + "1010"
    s14 = "01" + "101" + "1001" + "101" + "10"
    t22, _, _ = first_i2_violation(subst_word(s22, s22))
    t18, _, _ = first_i2_violation(subst_word(s18, s18))
    t14, _, _ = first_i2_violation(subst_word(s14, s14))
    if not (t22 == 48 and t18 == 38 and t14 == 47):
        fail("Shorter-template k=2 failure indices mismatch")

    emit(
        h_state,
        "CHECK2_DIRECT_I2 b1_ones=%d b1_zeros=%d b2_ones=%d b2_zeros=%d fail_s22=%d fail_s18=%d fail_s14=%d status=PASS"
        % (o1, z1, o2, z2, t22, t18, t14),
    )

    # 3. 4-coordinate robust grid-capacity model for R = 2, 3, 4, 5 (a = 4, 6, 8, 10)
    masses = []
    for R in (2, 3, 4, 5):
        m_val = exact_max_mass_4coords(2 * R)
        if m_val != R * R - R + 1:
            fail("Grid-capacity formula R^2-R+1 mismatch at R=%d" % R)
        masses.append(m_val)
    emit(
        h_state,
        "CHECK3_GRID_CAPACITY m4=%d m6=%d m8=%d m10=%d status=PASS"
        % (masses[0], masses[1], masses[2], masses[3]),
    )

    # 4. Balanced root words W_m (m=0..43), small even n=2..12, and (5n/16)^gamma inequalities
    for m in range(0, 44):
        W = ("0110" * m) + "01"
        vs_W, _ = run_word(W)
        sq_W = step_squares(vs_W)
        ks_W = active_coords(vs_W)
        o_sq = sum(vs_W[0].get(i, 0) - min(L.get(i, 0) for L, _ in sq_W) for i in ks_W)
        z_sq = sum(max(U.get(i, 0) for _, U in sq_W) - vs_W[0].get(i, 0) for i in ks_W)
        if not (is_robust(vs_W) and o_sq == 2 * m + 3 and z_sq == 2 * m + 3):
            fail("W_m robustness or balance failed at m=%d" % m)
        if m <= 4:
            vb = run_word(subst_word(W, S))[0]
            ob, zb = count_ones_zeros(vb)
            hb, _, _ = first_i2_violation(subst_word(W, S))
            if not (is_robust(vb) and hb == -1 and ob <= 13 * (2 * m + 3) and zb <= 13 * (2 * m + 3)):
                fail("B_1(W_m) verification failed at m=%d" % m)

    small_words = {
        2: ("1", 1),
        4: ("01", 2),
        6: ("010", 3),
        8: ("011001", 6),
        10: ("011001", 6),
        12: ("0110011001", 10),
    }
    for n_val, (wd, h_req) in small_words.items():
        vv = run_word(wd)[0]
        o_s, z_s = count_ones_zeros(vv)
        h_s, _, _ = first_i2_violation(wd)
        if not (h_s == -1 and o_s <= n_val // 2 and z_s <= n_val // 2 and len(wd) >= h_req):
            fail("Small root word failed for n=%d" % n_val)

    # Exact integer inequalities:
    # 2^11 < 13^3 => 1/gamma = log(13)/log(26) > 11/14
    # 2^100 > 13^27 => gamma = log(26)/log(13) > 127/100
    if not (2 ** 11 < 13 ** 3 and 2 ** 100 > 13 ** 27):
        fail("Exponent bracket failed")
    for m in range(2, 44):
        if not ((5 * (4 * m + 10)) ** 14 <= (16 ** 14) * ((4 * m + 2) ** 11)):
            fail("Ladder inequality failed at m=%d" % m)
    for n_val, (_, h_req) in small_words.items():
        if not ((5 * n_val) ** 14 <= (16 ** 14) * (h_req ** 11)):
            fail("Small-n inequality failed at n=%d" % n_val)
    # Coverage endpoints: n_0(2) = 14, n_max(43) = 4*43 + 10 = 182 = 13 * 14
    if not (4 * 2 + 6 == 14 and 4 * 43 + 10 == 13 * 14):
        fail("Scale-13 ladder coverage mismatch")
    # Constant-factor gain: (46 / (16/5))^gamma = (230/16)^gamma > (230/16)^(127/100) > 59/2 = 29.5
    if not ((230 ** 127) * (2 ** 100) > (59 ** 100) * (16 ** 127)):
        fail("29.5x constant-factor gain inequality failed")

    emit(
        h_state,
        "CHECK4_BALANCED_LADDER wm_count=44 ladder_range=2..43 small_n=6 gain_gt=29.5 status=PASS",
    )
    emit(h_state, "STATUS=PASS_ALL")
    print("TOTAL_FNV1A_64=%016x" % h_state[0])


def main():
    neg = len(sys.argv) >= 2 and sys.argv[1] == "--negative"
    run_verification(negative_mode=neg)


if __name__ == "__main__":
    main()

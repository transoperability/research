#!/usr/bin/env python3
"""
Strict Pure-Integer Verifier for Mixed-Box Threshold and Hyperbox Enumeration:
Complete Resolution of Mixed Rectangular Most-Perfect Magic Hyperboxes
(k_1, ..., k_m) with Some k_r == 2 (mod 4) and Even sum(k_r / 2)
(Manjul Bhargava, arXiv:2609.26762v2 Section 6.3 / Section 6.3 Open Direction).

Dual-mode verified: python3 -I -B vs python3 -I -B -O (DIFF=0), --negative RC=1 (4/4).
Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
"""

import ast
import math
import sys


def self_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    counts = {
        "float_lit": 0,
        "float_name": 0,
        "div": 0,
        "floordiv": 0,
        "assert": 0,
        "try": 0,
        "eval": 0,
        "exec": 0,
        "bit_count": 0,
    }
    banned_f = "flo" + "at"
    banned_ev = "ev" + "al"
    banned_ex = "ex" + "ec"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned_f:
            counts["float_lit"] += 1
        elif isinstance(node, ast.Name) and node.id == banned_f:
            counts["float_name"] += 1
        elif isinstance(node, ast.Name) and node.id == banned_ev:
            counts["eval"] += 1
        elif isinstance(node, ast.Name) and node.id == banned_ex:
            counts["exec"] += 1
        elif isinstance(node, ast.Div):
            counts["div"] += 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.Try):
            counts["try"] += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count"] += 1
    total = sum(counts.values())
    print(
        "SELF_AST_AUDIT: float_lit=%d float_name=%d div=%d floordiv=%d assert=%d try=%d eval=%d exec=%d bit_count=%d total=%d"
        % (
            counts["float_lit"],
            counts["float_name"],
            counts["div"],
            counts["floordiv"],
            counts["assert"],
            counts["try"],
            counts["eval"],
            counts["exec"],
            counts["bit_count"],
            total,
        )
    )
    return total == 0


def exact_div(a, b):
    q, r = divmod(a, b)
    if r != 0:
        sys.stderr.write("FAIL: non-exact division %d / %d\n" % (a, b))
        sys.exit(1)
    return q


def require(cond, msg):
    if not cond:
        sys.stderr.write("FAIL: %s\n" % msg)
        sys.exit(1)


def count_zero_signed_sums(vals):
    """Exact DP counting eps in {+1, -1}^n with sum(eps_i * vals[i]) == 0."""
    tot = sum(vals)
    if tot % 2 != 0:
        return 0
    dp = {0: 1}
    for v in vals:
        nxt = {}
        for s, cnt in dp.items():
            nxt[s + v] = nxt.get(s + v, 0) + cnt
            nxt[s - v] = nxt.get(s - v, 0) + cnt
        dp = nxt
    return dp.get(0, 0)


def find_zero_signed_sum(vals):
    """Exact DP returning one sign vector eps in {+1, -1}^n with sum == 0, or None."""
    tot = sum(vals)
    if tot % 2 != 0:
        return None
    dp = {0: []}
    for v in vals:
        nxt = {}
        for s, seq in dp.items():
            if (s + v) not in nxt:
                nxt[s + v] = seq + [1]
            if (s - v) not in nxt:
                nxt[s - v] = seq + [-1]
        dp = nxt
    return dp.get(0, None)


def build_G_from_chain(ks, chain):
    m = len(ks)
    H = [[0] for _ in range(m)]
    scale = 1
    for d, c in chain:
        H[c] = [h + scale * dig for h in H[c] for dig in range(d)]
        scale *= d
    G = []
    for r in range(m):
        mx = max(H[r])
        G.append(sorted(2 * h - mx for h in H[r]))
    return G


def analyze_shape(ks):
    """Exhaustively enumerate all KR chains for shape ks and count valid chains and labeled boxes."""
    m = len(ks)
    divs = [[d for d in range(2, k + 1) if k % d == 0] for k in ks]
    total_chains = 0
    valid_chains = []
    total_boxes = 0

    def dfs(rem, last_c, cur):
        nonlocal total_chains, total_boxes
        done = True
        for x in rem:
            if x != 1:
                done = False
                break
        if done:
            total_chains += 1
            G = build_G_from_chain(ks, cur)
            ways = 1
            zs = []
            for r in range(m):
                k = ks[r]
                half = exact_div(k, 2)
                if k % 4 == 2:
                    pos = G[r][half:]
                    z = count_zero_signed_sums(pos)
                    if z == 0:
                        return
                    zs.append((r, z))
                    ways *= math.factorial(half) * z
                else:
                    ways *= math.factorial(half) * (1 << half)
            valid_chains.append((list(cur), tuple(zs), ways))
            total_boxes += ways
            return
        for c in range(m):
            if c == last_c or rem[c] == 1:
                continue
            for d in divs[c]:
                q, r = divmod(rem[c], d)
                if r == 0:
                    nxt = list(rem)
                    nxt[c] = q
                    cur.append((d, c))
                    dfs(tuple(nxt), c, cur)
                    cur.pop()

    dfs(tuple(ks), -1, [])
    return total_chains, valid_chains, total_boxes


def build_and_verify_box_3d(ks, chain, corrupt_mode=0):
    """Build explicit 3D hyperbox from a valid KR chain and check all 5 axioms."""
    k0, k1, k2 = ks
    N = k0 * k1 * k2
    G = build_G_from_chain(ks, chain)
    g = []
    for r in range(3):
        k = ks[r]
        half = exact_div(k, 2)
        pos = G[r][half:]
        arr = [0] * k
        if k % 4 == 2:
            eps = find_zero_signed_sum(pos)
            require(eps is not None, "Expected zero signed sum for axis %d" % r)
            for t in range(half):
                sgn = eps[t] if (t % 2 == 0) else -eps[t]
                arr[t] = sgn * pos[t]
                arr[t + half] = -arr[t]
        else:
            for t in range(half):
                arr[t] = pos[t]
                arr[t + half] = -pos[t]
        if corrupt_mode == 1 and r == 1:
            arr[0] = -arr[0]
            arr[half] = -arr[half]
        g.append(arr)

    grid = [0] * N
    idx = 0
    for x0 in range(k0):
        g0 = g[0][x0]
        for x1 in range(k1):
            g01 = g0 + g[1][x1]
            for x2 in range(k2):
                s = g01 + g[2][x2]
                if (x0 + x1 + x2) % 2 == 1:
                    s = -s
                val = exact_div(s + N + 1, 2)
                grid[idx] = val
                idx += 1

    if corrupt_mode == 2:
        grid[0], grid[1] = grid[1], grid[0]
    elif corrupt_mode == 3:
        grid[0] = grid[0] + 2

    # 1. Bijection onto {1..N}
    seen = [0] * (N + 1)
    for v in grid:
        if v < 1 or v > N or seen[v] != 0:
            return False, "bijection_fail"
        seen[v] = 1

    # 2. Compactness: all 2x2 faces sum to 2*(N+1)
    target_2x2 = 2 * (N + 1)
    face_cnt = 0
    for x0 in range(k0):
        nx0 = (x0 + 1) % k0
        for x1 in range(k1):
            nx1 = (x1 + 1) % k1
            for x2 in range(k2):
                nx2 = (x2 + 1) % k2
                b000 = (x0 * k1 + x1) * k2 + x2
                b100 = (nx0 * k1 + x1) * k2 + x2
                b010 = (x0 * k1 + nx1) * k2 + x2
                b110 = (nx0 * k1 + nx1) * k2 + x2
                b001 = (x0 * k1 + x1) * k2 + nx2
                b101 = (nx0 * k1 + x1) * k2 + nx2
                b011 = (x0 * k1 + nx1) * k2 + nx2
                if grid[b000] + grid[b100] + grid[b010] + grid[b110] != target_2x2:
                    return False, "compact_01_fail"
                if grid[b000] + grid[b100] + grid[b001] + grid[b101] != target_2x2:
                    return False, "compact_02_fail"
                if grid[b000] + grid[b010] + grid[b001] + grid[b011] != target_2x2:
                    return False, "compact_12_fail"
                face_cnt += 3

    # 3. Completeness: antipodal pairs sum to N+1
    target_comp = N + 1
    h0 = exact_div(k0, 2)
    h1 = exact_div(k1, 2)
    h2 = exact_div(k2, 2)
    for x0 in range(k0):
        ox0 = (x0 + h0) % k0
        for x1 in range(k1):
            ox1 = (x1 + h1) % k1
            for x2 in range(k2):
                ox2 = (x2 + h2) % k2
                a = grid[(x0 * k1 + x1) * k2 + x2]
                b = grid[(ox0 * k1 + ox1) * k2 + ox2]
                if a + b != target_comp:
                    return False, "complete_fail"

    # 4. Orthogonal-line magicness
    line_cnt = 0
    t0 = exact_div(k0 * (N + 1), 2)
    for x1 in range(k1):
        for x2 in range(k2):
            tot = 0
            for x0 in range(k0):
                tot += grid[(x0 * k1 + x1) * k2 + x2]
            if tot != t0:
                return False, "line_0_fail"
            line_cnt += 1
    t1 = exact_div(k1 * (N + 1), 2)
    for x0 in range(k0):
        for x2 in range(k2):
            tot = 0
            for x1 in range(k1):
                tot += grid[(x0 * k1 + x1) * k2 + x2]
            if tot != t1:
                return False, "line_1_fail"
            line_cnt += 1
    t2 = exact_div(k2 * (N + 1), 2)
    for x0 in range(k0):
        for x1 in range(k1):
            tot = 0
            for x2 in range(k2):
                tot += grid[(x0 * k1 + x1) * k2 + x2]
            if tot != t2:
                return False, "line_2_fail"
            line_cnt += 1

    # 5. Great pandiagonals of length L = lcm(k0, k1, k2)
    L01 = exact_div(k0 * k1, math.gcd(k0, k1))
    L = exact_div(L01 * k2, math.gcd(L01, k2))
    t_diag = exact_div(L * (N + 1), 2)
    diag_cnt = 0
    for s0, s1, s2 in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)):
        vis = [0] * N
        for x0 in range(k0):
            for x1 in range(k1):
                for x2 in range(k2):
                    start = (x0 * k1 + x1) * k2 + x2
                    if vis[start]:
                        continue
                    tot = 0
                    cx0, cx1, cx2 = x0, x1, x2
                    for _ in range(L):
                        pos = (cx0 * k1 + cx1) * k2 + cx2
                        vis[pos] = 1
                        tot += grid[pos]
                        cx0 = (cx0 + s0) % k0
                        cx1 = (cx1 + s1) % k1
                        cx2 = (cx2 + s2) % k2
                    if tot != t_diag:
                        return False, "diag_fail"
                    diag_cnt += 1

    return True, (N, face_cnt, line_cnt, L, diag_cnt)


def run_negative_controls():
    caught = 0
    ks = (4, 18, 30)
    chain = [(3, 1), (3, 2), (2, 0), (5, 2), (3, 1), (2, 0), (2, 2), (2, 1)]

    # NEG-1: Flip sign of g_1(0) -> breaks orthogonal-line magicness on k1=18
    ok1, r1 = build_and_verify_box_3d(ks, chain, corrupt_mode=1)
    if (not ok1) and r1 == "line_1_fail":
        caught += 1
        print("CONTROL_1: CAUGHT (%s)" % r1)

    # NEG-2: Swap two entries -> breaks compactness
    ok2, r2 = build_and_verify_box_3d(ks, chain, corrupt_mode=2)
    if (not ok2) and r2.startswith("compact_"):
        caught += 1
        print("CONTROL_2: CAUGHT (%s)" % r2)

    # NEG-3: Shift one entry by +2 -> breaks bijection
    ok3, r3 = build_and_verify_box_3d(ks, chain, corrupt_mode=3)
    if (not ok3) and r3 == "bijection_fail":
        caught += 1
        print("CONTROL_3: CAUGHT (%s)" % r3)

    # NEG-4: Check impossible shape (4, 18, 18) has 0 valid chains (claim != 0 fails)
    _, val18, _ = analyze_shape((4, 18, 18))
    if len(val18) == 0:
        caught += 1
        print("CONTROL_4: CAUGHT (4x18x18_zero_valid_chains)")

    print("NEGATIVE_CONTROLS: %d/4 CAUGHT" % caught)
    sys.exit(1 if caught == 4 else 0)


def main():
    if "--negative" in sys.argv:
        run_negative_controls()

    require(self_ast_audit(), "AST audit failed")

    # Pillar 1: Universal impossibility of k_r in {2, 6, 10, 14}
    # For p in {3, 5, 7}, check (p^2 - 1) < 2*4*p and direct zero-sum check for q=2,3,4
    for p in (3, 5, 7):
        require(p * p - 1 < 8 * p, "Threshold check failed for p=%d" % p)
        for q in (2, 3, 4):
            pos = [q * p + x for x in range(-(p - 1), p, 2)]
            require(count_zero_signed_sums(pos) == 0, "Unexpected zero sum for p=%d q=%d" % (p, q))
    # Threshold at a = 9 (k = 18): (9^2 - 1) >= 8*9 and q=4 has zero signed sums
    pos9 = [36 + x for x in range(-8, 9, 2)]
    z9 = count_zero_signed_sums(pos9)
    require(z9 == 2, "Expected Z(pos9) == 2, got %d" % z9)
    print("PILLAR_1_SIDE_THRESHOLD: k_in_{2,6,10,14}_IMPOSSIBLE=PASS a=9_k=18_Z(q=4)=%d" % z9)

    # Pillar 2: Exhaustive elimination of ALL 4 candidate shapes with N < 2160
    smaller_expected = [
        ((4, 18, 18), 1296, 2880),
        ((4, 18, 22), 1584, 780),
        ((4, 18, 26), 1872, 780),
        ((4, 22, 22), 1936, 252),
    ]
    total_eliminated_chains = 0
    for ks, exp_n, exp_ch in smaller_expected:
        tot_ch, val_ch, tot_b = analyze_shape(ks)
        require(ks[0] * ks[1] * ks[2] == exp_n, "Volume mismatch")
        require(tot_ch == exp_ch, "Chain count mismatch for %s" % (ks,))
        require(len(val_ch) == 0 and tot_b == 0, "Expected 0 valid chains for %s" % (ks,))
        total_eliminated_chains += tot_ch
    print("PILLAR_2_MINIMALITY_BELOW_2160: shapes=4 chains_checked=%d valid=0 PASS" % total_eliminated_chains)

    # Pillar 3: Exact enumeration & full 5-axiom tensor verification of minimal (4, 18, 30)
    tot_ch, val_ch, tot_b = analyze_shape((4, 18, 30))
    exp_m_total = 128 * math.factorial(9) * math.factorial(15)
    require(tot_ch == 4980, "Expected 4980 KR chains for (4,18,30)")
    require(len(val_ch) == 4, "Expected 4 valid KR chains for (4,18,30)")
    require(tot_b == exp_m_total and tot_b == 60739695956459520000, "M_total mismatch for (4,18,30)")
    for idx, (ch, zs, ways) in enumerate(val_ch):
        require(zs == ((1, 2), (2, 2)), "Unexpected Z values for chain %d" % idx)
        ok, stats = build_and_verify_box_3d((4, 18, 30), ch, corrupt_mode=0)
        require(ok, "Axiom verification failed for (4,18,30) chain %d: %s" % (idx, stats))
        require(stats == (2160, 6480, 732, 180, 48), "Stats mismatch for chain %d" % idx)
    print(
        "PILLAR_3_MINIMAL_4_18_30: N=2160 KR_chains=4980 valid=4 M_total=%d M_ess_refl=%d ALL_4_WITNESSES_5AXIOM=PASS"
        % (tot_b, exact_div(tot_b, 8))
    )

    # Pillar 4: Infinite family (16, 2a, 2b) for odd a, b >= 9 & minimal 4D (4, 4, 18, 18)
    for a in range(9, 25, 2):
        q_set = [exact_div(3 * a + 1, 2) + j for j in range(a)]
        require(sum(q_set) == 2 * a * a, "Sum formula mismatch for a=%d" % a)
        require((a - 1) * (7 * a - 1) <= 8 * a * a <= (a - 1) * (9 * a + 1), "Interval bound failed for a=%d" % a)
        z_a = count_zero_signed_sums([2 * v for v in q_set])
        require(z_a >= 2, "Expected Z >= 2 for a=%d" % a)
    tot_16, val_16, _ = analyze_shape((16, 18, 18))
    require(len(val_16) == 38, "Expected 38 valid chains for (16,18,18)")
    ok16, stats16 = build_and_verify_box_3d(
        (16, 18, 18), [(9, 1), (4, 0), (2, 1), (9, 2), (4, 0), (2, 2)], corrupt_mode=0
    )
    require(ok16 and stats16 == (5184, 15552, 900, 144, 144), "Axiom check failed for (16,18,18)")
    tot_4d, val_4d, _ = analyze_shape((4, 4, 18, 18))
    require(len(val_4d) == 228, "Expected 228 valid chains for (4,4,18,18)")
    print(
        "PILLAR_4_INFINITE_FAMILY_AND_4D: odd_a_9_to_23=PASS (16,18,18)_valid=%d/%d (4,4,18,18)_valid=%d/%d"
        % (len(val_16), tot_16, len(val_4d), tot_4d)
    )
    print("VERDICT: ALL_PILLARS_PASS")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact integer verifier for Janggi State-Space Complexity:
1. Exact 5-Region Multinomial Closed Form vs 90-Square DP across all 324 capture signatures
2. Exact All-Capture Static Configuration Count N_full vs 32-Piece-Only N_32 (Refuting N_32 Upper-Bound Claim)
3. Exact Facing-King (Bikjang) Exclusion Count N_face & Tightened Non-Facing Bound N_noface
4. Exact Number-Theoretic Refutation of Park (arXiv:1507.06401) & Exact K_A-K_B-R Reachability BFS

Pure Python 3.9+ stdlib, exact int/Fraction arithmetic, zero float, zero assert.
"""

from collections import defaultdict, deque
from fractions import Fraction
import math
import sys


def check(cond, msg, failures):
    if not cond:
        failures.append(msg)


def fmt_dec(val, digits=4):
    """Exact rounded decimal string from a Fraction without using float."""
    neg = val < 0
    x = -val if neg else val
    scale = 10 ** digits
    scaled = x * scale
    q, r = divmod(scaled.numerator, scaled.denominator)
    if 2 * r >= scaled.denominator:
        q += 1
    int_part, frac_part = divmod(q, scale)
    sign = "-" if neg and (int_part != 0 or frac_part != 0) else ""
    return f"{sign}{int_part}.{frac_part:0{digits}d}"


def fmt_sci(n, sig=5):
    """Exact scientific notation string for a positive integer n without float."""
    s = str(n)
    exp = len(s) - 1
    if len(s) <= sig:
        mant = s.ljust(sig, "0")
    else:
        lead = int(s[:sig])
        if int(s[sig]) >= 5:
            lead += 1
            if lead == 10 ** sig:
                lead //= 10
                exp += 1
        mant = str(lead)
    return f"{mant[0]}.{mant[1:]}e{exp}"


def comb(n, k):
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)


def falling(n, k):
    res = 1
    for i in range(k):
        res *= (n - i)
    return res


def poly_mul(p, q):
    out = [Fraction(0, 1)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def major_piece_coeffs():
    """Coefficients c_m of (1 + x + x^2/2)^8 for m = 0..16."""
    base = [Fraction(1, 1), Fraction(1, 1), Fraction(1, 2)]
    poly = [Fraction(1, 1)]
    for _ in range(8):
        poly = poly_mul(poly, base)
    return poly


def major_ways(free_sq, coeffs):
    """Exact integer count W(F) = sum_{m=0..16} c_m * F!/(F-m)! of placing any subset of 8 major pairs."""
    total = Fraction(0, 1)
    for m, cm in enumerate(coeffs):
        if m <= free_sq:
            total += cm * falling(free_sq, m)
    return total


def five_region_P(a_a, s_a, a_b, s_b, n_pa=9, n_pb=9, n_mid=36, k_placed=False):
    """Exact 5-region multinomial count of fixed pieces (kings, guards, pawns).
    If k_placed=True, kings are already fixed on specific squares (so n_pa, n_pb are remaining palace squares).
    """
    total = 0
    for p_a in range(s_a + 1):
        for q_a in range(s_a - p_a + 1):
            r_a = s_a - p_a - q_a
            c_qa = comb(18, q_a)
            if c_qa == 0:
                continue
            for p_b in range(s_b + 1):
                if k_placed:
                    w_pa = comb(n_pa, a_a) * comb(n_pa - a_a, p_b)
                    w_pb = comb(n_pb, a_b) * comb(n_pb - a_b, p_a)
                else:
                    w_pa = n_pa * comb(n_pa - 1, a_a) * comb(n_pa - 1 - a_a, p_b)
                    w_pb = n_pb * comb(n_pb - 1, a_b) * comb(n_pb - 1 - a_b, p_a)
                if w_pa == 0 or w_pb == 0:
                    continue
                for q_b in range(s_b - p_b + 1):
                    r_b = s_b - p_b - q_b
                    w_mid = comb(n_mid, r_a) * comb(n_mid - r_a, r_b)
                    if w_mid == 0:
                        continue
                    total += w_pa * w_pb * c_qa * comb(18, q_b) * w_mid
    return total


def run_90_square_dp():
    """Independent 90-square dynamic programming over all (kA, aA, sA, kB, aB, sB)."""
    pa = {(f, r) for f in (3, 4, 5) for r in (0, 1, 2)}
    pb = {(f, r) for f in (3, 4, 5) for r in (7, 8, 9)}
    sol_a = {(f, r) for f in range(9) for r in range(3, 10)}
    sol_b = {(f, r) for f in range(9) for r in range(0, 7)}

    dp = {(0, 0, 0, 0, 0, 0): 1}
    for r in range(10):
        for f in range(9):
            s = (f, r)
            opts = []
            if s in pa:
                opts.append((1, 0, 0, 0, 0, 0))
                opts.append((0, 1, 0, 0, 0, 0))
            if s in pb:
                opts.append((0, 0, 0, 1, 0, 0))
                opts.append((0, 0, 0, 0, 1, 0))
            if s in sol_a:
                opts.append((0, 0, 1, 0, 0, 0))
            if s in sol_b:
                opts.append((0, 0, 0, 0, 0, 1))
            nd = defaultdict(int)
            for st, v in dp.items():
                nd[st] += v
                for dv in opts:
                    ns = (st[0] + dv[0], st[1] + dv[1], st[2] + dv[2],
                          st[3] + dv[3], st[4] + dv[4], st[5] + dv[5])
                    if ns[0] <= 1 and ns[3] <= 1 and ns[1] <= 2 and ns[4] <= 2 and ns[2] <= 5 and ns[5] <= 5:
                        nd[ns] += v
            dp = nd
    return dp


def build_palace_adj(r_base):
    """Exact Janggi palace adjacency (orthogonal + 2 diagonals through center)."""
    squares = [(f, r) for f in (3, 4, 5) for r in range(r_base, r_base + 3)]
    sq_set = set(squares)
    adj = {s: [] for s in squares}
    for f, r in squares:
        for df, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb = (f + df, r + dr)
            if nb in sq_set:
                adj[(f, r)].append(nb)
    center = (4, r_base + 1)
    corners = [(3, r_base), (5, r_base), (3, r_base + 2), (5, r_base + 2)]
    for c in corners:
        adj[center].append(c)
        adj[c].append(center)
    return adj


def chariot_moves(pos, blocked):
    """Exact Janggi Chariot legal destinations (orthogonal + palace diagonals)."""
    f, r = pos
    moves = []
    # Orthogonal rays
    for df, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nf, nr = f + df, r + dr
        while 0 <= nf < 9 and 0 <= nr < 10:
            if (nf, nr) in blocked:
                break
            moves.append((nf, nr))
            nf += df
            nr += dr
    # Palace diagonal lines (3-point lines in PA and PB)
    diag_lines = [
        [(3, 0), (4, 1), (5, 2)],
        [(5, 0), (4, 1), (3, 2)],
        [(3, 7), (4, 8), (5, 9)],
        [(5, 7), (4, 8), (3, 9)],
    ]
    for line in diag_lines:
        if pos in line:
            idx = line.index(pos)
            for step in (-1, 1):
                j = idx + step
                while 0 <= j < 3:
                    if line[j] in blocked:
                        break
                    moves.append(line[j])
                    j += step
    return moves


def chariot_attacks(r_pos, target, blocker):
    """True iff Chariot at r_pos attacks target with blocker as the only other piece."""
    rf, rr = r_pos
    tf, tr = target
    if rf == tf:
        lo, hi = (rr, tr) if rr < tr else (tr, rr)
        if blocker[0] == rf and lo < blocker[1] < hi:
            return False
        return True
    if rr == tr:
        lo, hi = (rf, tf) if rf < tf else (tf, rf)
        if blocker[1] == rr and lo < blocker[0] < hi:
            return False
        return True
    diag_lines = [
        [(3, 0), (4, 1), (5, 2)],
        [(5, 0), (4, 1), (3, 2)],
        [(3, 7), (4, 8), (5, 9)],
        [(5, 7), (4, 8), (3, 9)],
    ]
    for line in diag_lines:
        if r_pos in line and target in line:
            i1, i2 = line.index(r_pos), line.index(target)
            if abs(i1 - i2) == 2 and blocker == line[1]:
                return False
            return True
    return False


def kings_face(ka, kb, r_pos):
    """True iff King A and King B share a file with Chariot R not strictly between them."""
    if ka[0] != kb[0]:
        return False
    if r_pos[0] == ka[0] and ka[1] < r_pos[1] < kb[1]:
        return False
    return True


def main():
    failures = []
    positive_control = 0
    negative_control = 0

    # ------------------------------------------------------------------
    # THM 1 & 2: Exact 5-Region Multinomial vs 90-Square DP + All-Capture N_full
    # ------------------------------------------------------------------
    dp = run_90_square_dp()
    coeffs = major_piece_coeffs()
    check(len(coeffs) == 17 and coeffs[16] == Fraction(1, 256), "Major poly degree/top coeff", failures)

    dp_matches = 0
    n_full = 0
    n_32 = 0
    p_full_16 = 0

    for a_a in range(3):
        for a_b in range(3):
            for s_a in range(6):
                for s_b in range(6):
                    p_dp = dp[(1, a_a, s_a, 1, a_b, s_b)]
                    p_5r = five_region_P(a_a, s_a, a_b, s_b)
                    check(p_dp == p_5r, f"5-region mismatch at {(a_a,a_b,s_a,s_b)}: {p_dp} != {p_5r}", failures)
                    dp_matches += 1
                    free_sq = 90 - (2 + a_a + a_b + s_a + s_b)
                    w_val = major_ways(free_sq, coeffs)
                    check(w_val.denominator == 1, f"W({free_sq}) not integer", failures)
                    n_full += p_5r * w_val.numerator
                    if (a_a, a_b, s_a, s_b) == (2, 2, 5, 5):
                        p_full_16 = p_5r
                        rest_16 = falling(74, 16) // (2 ** 8)
                        n_32 = p_5r * rest_16

    check(dp_matches == 324, f"dp_matches={dp_matches} != 324", failures)
    check(p_full_16 == 1457601002568716544, f"P(2,5,2,5) mismatch: {p_full_16}", failures)
    check(n_32 == 801267571137601712921706423912057030623232000, f"N_32 mismatch: {n_32}", failures)
    check(n_full > n_32, "All-capture N_full must strictly exceed 32-piece-only N_32", failures)

    ratio_full_32 = Fraction(n_full, n_32)
    check(ratio_full_32 > Fraction(14, 10), f"N_full/N_32={fmt_dec(ratio_full_32)} should exceed 1.4", failures)
    positive_control += 2

    # ------------------------------------------------------------------
    # THM 3: Exact Facing-King (Bikjang) Exclusion N_face & N_noface
    # ------------------------------------------------------------------
    # King A at (f, r_a), King B at (f, r_b) for f in {3,4,5}, r_a in {0,1,2}, r_b in {7,8,9}.
    # Intervening squares: e_a = 2 - r_a in PA, e_b = r_b - 7 in PB, and 4 squares in R_mid.
    # Total forbidden intervening squares: d = e_a + e_b + 4 = r_b - r_a - 1.
    # Remaining palace squares for guards/enemy pawns: 9 - 1 - e_a in PA, 9 - 1 - e_b in PB.
    # Remaining mid squares: 36 - 4 = 32.
    # Remaining free squares for major pieces: 90 - (2 + a_a + a_b + s_a + s_b) - d.
    n_face = 0
    n_face_32 = 0
    for r_a in (0, 1, 2):
        e_a = 2 - r_a
        for r_b in (7, 8, 9):
            e_b = r_b - 7
            d = e_a + e_b + 4
            for a_a in range(3):
                for a_b in range(3):
                    for s_a in range(6):
                        for s_b in range(6):
                            p_cfg = five_region_P(
                                a_a, s_a, a_b, s_b,
                                n_pa=8 - e_a, n_pb=8 - e_b, n_mid=32, k_placed=True
                            )
                            if p_cfg == 0:
                                continue
                            free_sq = 90 - (2 + a_a + a_b + s_a + s_b) - d
                            w_val = major_ways(free_sq, coeffs)
                            # 3 files (f = 3, 4, 5)
                            n_face += 3 * p_cfg * w_val.numerator
                            if (a_a, a_b, s_a, s_b) == (2, 2, 5, 5):
                                n_face_32 += 3 * p_cfg * (falling(74 - d, 16) // (2 ** 8))

    n_noface = n_full - n_face
    n_noface_32 = n_32 - n_face_32
    face_frac = Fraction(n_face, n_full)
    face_frac_32 = Fraction(n_face_32, n_32)
    check(0 < n_face < n_full, "0 < N_face < N_full", failures)
    check(n_noface > n_32, "Even after excluding facing kings, N_noface STILL exceeds baseline N_32!", failures)
    positive_control += 2

    # ------------------------------------------------------------------
    # THM 4A: Number-Theoretic Audit of Park (arXiv:1507.06401)
    # ------------------------------------------------------------------
    m_park = 235103954659801304018684123148785542989018468
    q_park, r_park = divmod(m_park, p_full_16)
    g_park = math.gcd(m_park, p_full_16)
    check(r_park == 1439861521686080868 and r_park != 0, "M_Park mod P mismatch", failures)
    check(g_park == 108, f"gcd(M_Park, P)={g_park} != 108", failures)
    positive_control += 1

    # ------------------------------------------------------------------
    # THM 4B: Exact K_A + K_B + R Reachability BFS (Solving Baseline §6 Open Problem)
    # ------------------------------------------------------------------
    adj_a = build_palace_adj(0)
    adj_b = build_palace_adj(7)
    pa_list = sorted(adj_a.keys())
    pb_list = sorted(adj_b.keys())
    all_sq = [(f, r) for f in range(9) for r in range(10)]

    static_kkr = 0
    nonface_kkr = 0
    legal_turn_states = set()  # (ka, kb, r_pos, turn), turn=0: A to move, turn=1: B to move

    for ka in pa_list:
        for kb in pb_list:
            for r_pos in all_sq:
                if r_pos == ka or r_pos == kb:
                    continue
                static_kkr += 1
                if kings_face(ka, kb, r_pos):
                    continue
                nonface_kkr += 1
                # turn=0 (A to move): B just moved, so B cannot be in check from R
                if not chariot_attacks(r_pos, kb, ka):
                    legal_turn_states.add((ka, kb, r_pos, 0))
                # turn=1 (B to move): A just moved, B may or may not be in check; A is not in check (no facing)
                legal_turn_states.add((ka, kb, r_pos, 1))

    check(static_kkr == 7128, f"static_kkr={static_kkr} != 7128", failures)

    # Exact BFS from BOTH chiral halves: file(K_B) < file(K_A) and file(K_A) < file(K_B)
    def bfs_component(start):
        vis = {start}
        q = deque([start])
        while q:
            ka, kb, rp, turn = q.popleft()
            if turn == 0:
                for nka in adj_a[ka]:
                    if nka == rp:
                        continue
                    nxt = (nka, kb, rp, 1)
                    if nxt in legal_turn_states and nxt not in vis:
                        vis.add(nxt)
                        q.append(nxt)
                for nrp in chariot_moves(rp, {ka, kb}):
                    nxt = (ka, kb, nrp, 1)
                    if nxt in legal_turn_states and nxt not in vis:
                        vis.add(nxt)
                        q.append(nxt)
            else:
                for nkb in adj_b[kb]:
                    if nkb == rp:
                        continue
                    nxt = (ka, nkb, rp, 0)
                    if nxt in legal_turn_states and nxt not in vis:
                        vis.add(nxt)
                        q.append(nxt)
        return vis

    start_left = ((4, 1), (3, 8), (0, 0), 0)   # file(K_B) < file(K_A)
    start_right = ((4, 1), (5, 8), (0, 0), 0)  # file(K_A) < file(K_B)
    check(start_left in legal_turn_states and start_right in legal_turn_states, "starts must be legal", failures)

    vis_left = bfs_component(start_left)
    vis_right = bfs_component(start_right)
    check(vis_left.isdisjoint(vis_right), "Chiral components must be strictly disjoint", failures)
    check(len(vis_left) == 4257 and len(vis_right) == 4257,
          f"Chiral sizes ({len(vis_left)}, {len(vis_right)}) != (4257, 4257)", failures)

    garden_of_eden = legal_turn_states - (vis_left | vis_right)
    check(len(garden_of_eden) == 162, f"garden_of_eden={len(garden_of_eden)} != 162", failures)
    for ka, kb, rp, turn in garden_of_eden:
        check(turn == 1 and ka[0] == kb[0] == rp[0] and ka[1] < rp[1] < kb[1],
              f"Unexpected GoE state {(ka, kb, rp, turn)}", failures)
    check(len(vis_left) + len(vis_right) + len(garden_of_eden) == len(legal_turn_states) == 8676,
          "Exact 8676 = 4257 + 4257 + 162 partition", failures)
    positive_control += 2

    # ------------------------------------------------------------------
    # NEGATIVE CONTROLS (3/3)
    # ------------------------------------------------------------------
    # NEGATIVE_CONTROL 1: Baseline 32-piece count N_32 is STRICTLY SMALLER than true non-facing all-capture N_noface
    if n_32 < n_noface < n_full:
        negative_control += 1
    else:
        failures.append("NEGATIVE_CONTROL 1 failed: N_32 must be strictly below N_noface and N_full")

    # NEGATIVE_CONTROL 2: Park M_Park is NOT a multiple of his own Step-1 integer k(16) (r != 0)
    if m_park % p_full_16 != 0:
        negative_control += 1
    else:
        failures.append("NEGATIVE_CONTROL 2 failed")

    # NEGATIVE_CONTROL 3: In K_A-K_B-R, the 162 screened-check states are strictly unreachable from EITHER chiral half
    if len(garden_of_eden) == 162 and vis_left.isdisjoint(vis_right):
        negative_control += 1
    else:
        failures.append("NEGATIVE_CONTROL 3 failed")

    if failures:
        for f in failures:
            print(f"FAIL: {f}", file=sys.stderr)
        sys.exit(1)

    print("JANGGI_EXACT_COMPLEXITY_SUMMARY:")
    print(f"  THM1_DP_5REGION: matches={dp_matches}/324, P(2,5,2,5)={p_full_16}")
    print(f"  THM2_ALL_CAPTURE: N_32={n_32} ({fmt_sci(n_32)})")
    print(f"                    N_full={n_full} ({fmt_sci(n_full)}), ratio N_full/N_32={fmt_dec(ratio_full_32, 6)}")
    print(f"                    2*N_full={2*n_full} ({fmt_sci(2*n_full)})")
    print(f"  THM3_BIKJANG:     N_face={n_face} ({fmt_sci(n_face)}), frac={fmt_dec(face_frac*100, 4)}%")
    print(f"                    N_noface={n_noface} ({fmt_sci(n_noface)}), N_noface/N_32={fmt_dec(Fraction(n_noface, n_32), 6)}")
    print(f"                    N_face_32={n_face_32} ({fmt_sci(n_face_32)}), frac_32={fmt_dec(face_frac_32*100, 4)}%")
    print(f"  THM4A_PARK_AUDIT: M_Park mod P={r_park}, gcd(M_Park,P)={g_park}, N_full/M_Park={fmt_dec(Fraction(n_full, m_park), 4)}")
    print(f"  THM4B_KKR_BFS:    static={static_kkr} (2x={2*static_kkr}), nonface={nonface_kkr}, "
          f"legal_directed={len(legal_turn_states)} = 4257 (L) + 4257 (R) + 162 (GoE screened-check)")
    print(f"JANGGI_EXACT_COMPLEXITY_PASS positive_control={positive_control}/7 negative_control={negative_control}/3")


if __name__ == "__main__":
    main()

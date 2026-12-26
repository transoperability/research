#!/usr/bin/env python3
"""
Verifier for the v1.1 cycle addendum on wild-matching Ramsey numbers.
Source paper: Nicholas Crawford, Aleyah Dawkins, Emily Heath, Owen Henderschedt and Coy Schwieder,
"Wild-matching Ramsey numbers", arXiv:2612.40025v1 (math.CO, 23 Dec 2026).

Checks (standard library only, no file access, no network):
  1. C4 arithmetic at q = 5 and q = 8 (used with Lemma 2A and Furedi's bound ex(q^2+q+1, C4) <= q(q+1)^2/2).
  2. The integer inequalities of the long-cycle proof for s = 5..2000 (the graph argument itself is in the note).
  3. Branch-and-bound: no colouring of K_{t+1} avoids red C5 and blue C_t, for t = 5..10.
  4. Step-1 witnesses R_5^* (n = 11) and R_6^* (n = 15): blue degree D on H, no red C_s.
  5. The K7 colouring with no red C6 and no blue C6; branch-and-bound at n = 8 for C6 vs C6;
     branch-and-bound at n = t+1 for C6 vs C_t, t = 7..10.
  The final line is a 64-bit FNV-1a digest of the output, shared with the C program.
"""

import sys


def fnv1a_update(h, data):
    mask = 0xFFFFFFFFFFFFFFFF
    prime = 0x100000001B3
    for b in data:
        h = ((h ^ b) * prime) & mask
    return h


def popcount(x):
    c = 0
    v = x
    while v:
        v &= v - 1
        c += 1
    return c


def verify_c4_extensions(neg_mode, mut_mode):
    # q=5: k=6, n=32, ex(31, C_4) <= 5*36//2 = 90, after deleting 1 vertex from avg-color >= 96-5 = 91 > 90
    q5_lhs = (32 * 6) // 2 - 5
    q5_rhs = (5 * 6 * 6) // 2
    if neg_mode == 1:
        q5_lhs -= 2
    if mut_mode == 1:
        q5_rhs += 2
    if not (q5_lhs > q5_rhs and 6 * 6 - 6 + 2 == 32):
        return False
    # q=8: k=9, n=74, ex(73, C_4) <= 8*81//2 = 324, 333-8 = 325 > 324
    q8_lhs = (74 * 9) // 2 - 8
    q8_rhs = (8 * 9 * 9) // 2
    if not (q8_lhs > q8_rhs and 9 * 9 - 9 + 2 == 74):
        return False
    return True


def verify_long_cycle_ineqs(neg_mode, mut_mode):
    for s in range(5, 2001):
        a = (s - 1) // 3
        h = a + 1
        b = s - 2 * h
        D = s + 2 * a - 3
        t = 4 * s + a - 10
        if neg_mode == 2 and s == 6:
            t -= 1
        if mut_mode == 2 and s == 7:
            t -= 1
        n = t + a
        if not (1 <= b <= h):
            return False
        if 2 * (n // 2) < 2 * h + 2 * (b - 1) + 2 * (D - 1) + 1:
            return False
        if n < (s - 1) + (2 * D - 1) + b:
            return False
        dG = D + 1 - a
        if dG - (s - 2) + 1 < h:
            return False
        if t - (s - 2) + 1 < 2 * (s - h):
            return False
        if (n // 2) - a - (s - 2) < s - 3:
            return False
        xm = (s - 3) - (b - 1)
        if xm < b or 2 * xm < s - h:
            return False
        # Step-1 sharpness identity at t_sharp = 4s + a - 11
        n_sh = (4 * s + a - 11) + a
        if n_sh % 2 != 1:
            return False
        if (n_sh // 2) - h - (D - 1) != b - 1:
            return False
        if h + 2 * (b - 1) + (h - (b - 1)) != s - 1:
            return False
    return True


def has_cycle_len(n, k, adj):
    for s in range(n):
        stack = [(s, 1 << s, 1)]
        while stack:
            u, mask, depth = stack.pop()
            if depth == k:
                if adj[u] & (1 << s):
                    return True
                continue
            cand = adj[u] & ~mask
            while cand:
                lb = cand & -cand
                v = lb.bit_length() - 1
                cand ^= lb
                if v > s:
                    stack.append((v, mask | lb, depth + 1))
    return False


def verify_step1_witnesses(neg_mode, mut_mode):
    for (s, n, h, D) in ((5, 11, 2, 4), (6, 15, 2, 5)):
        adj_r = [0] * n
        adj_b = [0] * n
        for u in range(n):
            for v in range(u + 1, n):
                in_m = (u % 2 == 0) and (v == u + 1) and (v < n - 1)
                is_hu = (u % 2 == 0) and (u < 2 * h)
                is_hv = (v % 2 == 0) and (v < 2 * h)
                forb_u = (u % 2 == 0) and (2 * h <= u < 2 * (h + D - 1))
                forb_v = (v % 2 == 0) and (2 * h <= v < 2 * (h + D - 1))
                red = in_m or (is_hu and not forb_v) or (is_hv and not forb_u)
                if neg_mode == 3 and s == 6 and u == 0 and v == 4:
                    red = True
                if mut_mode == 3 and s == 5 and u == 0 and v == 4:
                    red = True
                if red:
                    adj_r[u] |= (1 << v)
                    adj_r[v] |= (1 << u)
                if in_m or not red:
                    adj_b[u] |= (1 << v)
                    adj_b[v] |= (1 << u)
        for i in range(h):
            if popcount(adj_b[2 * i]) != D:
                return False
        if has_cycle_len(n, s, adj_r):
            return False
    return True


def verify_c6_k7_counterexample(neg_mode, mut_mode):
    n = 7
    red_edges = [
        (0, 1), (0, 2), (0, 3), (0, 6), (1, 2), (1, 3),
        (1, 4), (1, 5), (1, 6), (2, 3), (2, 6), (3, 6), (4, 5),
    ]
    if neg_mode == 4:
        red_edges.append((0, 4))
    if mut_mode == 4:
        red_edges.remove((1, 4))
    matching = [(0, 1), (2, 3), (4, 5)]
    adj_r = [0] * n
    adj_b = [0] * n
    rset = set(red_edges)
    mset = set(matching)
    for u in range(n):
        for v in range(u + 1, n):
            if (u, v) in rset:
                adj_r[u] |= (1 << v)
                adj_r[v] |= (1 << u)
            if (u, v) in mset or (u, v) not in rset:
                adj_b[u] |= (1 << v)
                adj_b[v] |= (1 << u)
    for (u, v) in matching:
        if not (adj_r[u] & (1 << v)) or not (adj_b[u] & (1 << v)):
            return False
    if has_cycle_len(n, 6, adj_r) or has_cycle_len(n, 6, adj_b):
        return False
    return True


def solve_c5_case(t):
    n = t + 1
    full = (1 << n) - 1
    R = [0] * n
    LOCKED = [0] * n
    B = [full ^ (1 << i) for i in range(n)]
    for i in range(1, n, 2):
        R[i - 1] |= (1 << i)
        R[i] |= (1 << (i - 1))
    path = [0] * n
    nodes = [0]
    found_ce = [False]

    def bad_c5(a, b):
        ba = 1 << a
        bb = 1 << b
        bab = ba | bb
        s = R[a] & ~bb
        while s:
            lb = s & -s
            x = lb.bit_length() - 1
            s ^= lb
            tmask = R[b] & ~(ba | lb)
            rx = R[x]
            while tmask:
                lb2 = tmask & -tmask
                y = lb2.bit_length() - 1
                tmask ^= lb2
                if rx & R[y] & ~bab:
                    return True
        return False

    def find_cycle(start, a, rem, d):
        path[d] = a
        if rem == 0:
            return (B[a] & (1 << start)) != 0
        tmask = B[a] & rem
        while tmask:
            lb = tmask & -tmask
            j = lb.bit_length() - 1
            tmask ^= lb
            if find_cycle(start, j, rem ^ lb, d + 1):
                return True
        return False

    def dfs():
        if found_ce[0]:
            return
        nodes[0] += 1
        ok = False
        for skip in range(n):
            s = full ^ (1 << skip)
            lb = s & -s
            j = lb.bit_length() - 1
            if find_cycle(j, j, s ^ lb, 0):
                ok = True
                break
        if not ok:
            found_ce[0] = True
            return
        cand = []
        nm1 = n - 1
        for i in range(nm1):
            a = path[i]
            b = path[(i + 1) % nm1]
            if not ((R[a] | LOCKED[a]) & (1 << b)) and not bad_c5(a, b):
                cand.append((a, b))
        for (a, b) in cand:
            ba = 1 << a
            bb = 1 << b
            B[a] ^= bb
            B[b] ^= ba
            R[a] |= bb
            R[b] |= ba
            dfs()
            R[a] ^= bb
            R[b] ^= ba
            B[a] |= bb
            B[b] |= ba
            LOCKED[a] |= bb
            LOCKED[b] |= ba
            if found_ce[0]:
                break
        for (a, b) in cand:
            LOCKED[a] &= ~(1 << b)
            LOCKED[b] &= ~(1 << a)

    dfs()
    return (not found_ce[0]), nodes[0]


def solve_c6_c6_n8():
    n = 8
    full = (1 << n) - 1
    R = [0] * n
    LOCKED = [0] * n
    B = [full ^ (1 << i) for i in range(n)]
    for i in range(1, n, 2):
        R[i - 1] |= (1 << i)
        R[i] |= (1 << (i - 1))
    path = [0] * 6
    nodes = [0]
    found_ce = [False]

    def has_red_p5(a, b):
        f0 = (1 << a) | (1 << b)
        s1 = R[a] & ~f0
        while s1:
            l1 = s1 & -s1
            v1 = l1.bit_length() - 1
            s1 ^= l1
            f1 = f0 | l1
            s2 = R[v1] & ~f1
            while s2:
                l2 = s2 & -s2
                v2 = l2.bit_length() - 1
                s2 ^= l2
                f2 = f1 | l2
                s3 = R[v2] & ~f2
                while s3:
                    l3 = s3 & -s3
                    v3 = l3.bit_length() - 1
                    s3 ^= l3
                    if R[v3] & R[b] & ~(f2 | l3):
                        return True
        return False

    def find_c6(start, cur, used, depth):
        path[depth] = cur
        if depth == 5:
            return (B[cur] & (1 << start)) != 0
        cand = B[cur] & ~used
        while cand:
            lb = cand & -cand
            nxt = lb.bit_length() - 1
            cand ^= lb
            if find_c6(start, nxt, used | lb, depth + 1):
                return True
        return False

    def dfs():
        if found_ce[0]:
            return
        nodes[0] += 1
        ok = False
        for st in range(n):
            mask = ((1 << st) - 1) | (1 << st)
            if find_c6(st, st, mask, 0):
                ok = True
                break
        if not ok:
            found_ce[0] = True
            return
        cand = []
        for i in range(6):
            a = path[i]
            b = path[(i + 1) % 6]
            if not ((R[a] | LOCKED[a]) & (1 << b)) and not has_red_p5(a, b):
                cand.append((a, b))
        for (a, b) in cand:
            ba = 1 << a
            bb = 1 << b
            B[a] ^= bb
            B[b] ^= ba
            R[a] |= bb
            R[b] |= ba
            dfs()
            R[a] ^= bb
            R[b] ^= ba
            B[a] |= bb
            B[b] |= ba
            LOCKED[a] |= bb
            LOCKED[b] |= ba
            if found_ce[0]:
                break
        for (a, b) in cand:
            LOCKED[a] &= ~(1 << b)
            LOCKED[b] &= ~(1 << a)

    dfs()
    return (not found_ce[0]), nodes[0]


def solve_c6_ct_case(t):
    n = t + 1
    full = (1 << n) - 1
    R = [0] * n
    LOCKED = [0] * n
    B = [full ^ (1 << i) for i in range(n)]
    for i in range(1, n, 2):
        R[i - 1] |= (1 << i)
        R[i] |= (1 << (i - 1))
    path = [0] * n
    nodes = [0]
    found_ce = [False]

    def has_red_p5(a, b):
        f0 = (1 << a) | (1 << b)
        s1 = R[a] & ~f0
        while s1:
            l1 = s1 & -s1
            v1 = l1.bit_length() - 1
            s1 ^= l1
            f1 = f0 | l1
            s2 = R[v1] & ~f1
            while s2:
                l2 = s2 & -s2
                v2 = l2.bit_length() - 1
                s2 ^= l2
                f2 = f1 | l2
                s3 = R[v2] & ~f2
                while s3:
                    l3 = s3 & -s3
                    v3 = l3.bit_length() - 1
                    s3 ^= l3
                    if R[v3] & R[b] & ~(f2 | l3):
                        return True
        return False

    def find_cycle(start, a, rem, d):
        path[d] = a
        if rem == 0:
            return (B[a] & (1 << start)) != 0
        tmask = B[a] & rem
        while tmask:
            lb = tmask & -tmask
            j = lb.bit_length() - 1
            tmask ^= lb
            if find_cycle(start, j, rem ^ lb, d + 1):
                return True
        return False

    def dfs():
        if found_ce[0]:
            return
        nodes[0] += 1
        order = list(range(n))
        degs = [popcount(B[i]) for i in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if degs[order[j]] < degs[order[i]]:
                    order[i], order[j] = order[j], order[i]
        ok = False
        for skip in order:
            s = full ^ (1 << skip)
            bad = False
            tmp = s
            while tmp:
                lb = tmp & -tmp
                v = lb.bit_length() - 1
                tmp ^= lb
                if popcount(B[v] & s) < 2:
                    bad = True
                    break
            if bad:
                continue
            lb = s & -s
            j = lb.bit_length() - 1
            if find_cycle(j, j, s ^ lb, 0):
                ok = True
                break
        if not ok:
            found_ce[0] = True
            return
        cand = []
        nm1 = n - 1
        for i in range(nm1):
            a = path[i]
            b = path[(i + 1) % nm1]
            if not ((R[a] | LOCKED[a]) & (1 << b)) and not has_red_p5(a, b):
                cand.append((a, b))
        for (a, b) in cand:
            ba = 1 << a
            bb = 1 << b
            B[a] ^= bb
            B[b] ^= ba
            R[a] |= bb
            R[b] |= ba
            dfs()
            R[a] ^= bb
            R[b] ^= ba
            B[a] |= bb
            B[b] |= ba
            LOCKED[a] |= bb
            LOCKED[b] |= ba
            if found_ce[0]:
                break
        for (a, b) in cand:
            LOCKED[a] &= ~(1 << b)
            LOCKED[b] &= ~(1 << a)

    dfs()
    return (not found_ce[0]), nodes[0]


def main():
    neg_mode = 0
    mut_mode = 0
    args = sys.argv[1:]
    idx = 0
    while idx < len(args):
        if args[idx] == "--negative" and idx + 1 < len(args):
            neg_mode = int(args[idx + 1])
            idx += 2
        elif args[idx] == "--mutate" and idx + 1 < len(args):
            mut_mode = int(args[idx + 1])
            idx += 2
        else:
            idx += 1

    if not verify_c4_extensions(neg_mode, mut_mode):
        print("FAIL_C4_Q5_Q8")
        sys.exit(1)
    if not verify_long_cycle_ineqs(neg_mode, mut_mode):
        print("FAIL_LONG_CYCLE_INEQS")
        sys.exit(1)
    if not verify_step1_witnesses(neg_mode, mut_mode):
        print("FAIL_STEP1_WITNESSES")
        sys.exit(1)
    if not verify_c6_k7_counterexample(neg_mode, mut_mode):
        print("FAIL_C6_K7_CE")
        sys.exit(1)

    c5_nodes = []
    for t in (5, 6, 7, 8, 9, 10):
        ok, nd = solve_c5_case(t)
        if not ok:
            print("FAIL_C5_T" + str(t))
            sys.exit(1)
        c5_nodes.append(nd)

    ok_c66, nd_c66 = solve_c6_c6_n8()
    if not ok_c66:
        print("FAIL_C6_C6_N8")
        sys.exit(1)

    c6_nodes = []
    for t in (7, 8, 9, 10):
        ok, nd = solve_c6_ct_case(t)
        if not ok:
            print("FAIL_C6_T" + str(t))
            sys.exit(1)
        c6_nodes.append(nd)

    lines = [
        "PKG=wild-matching cycles addendum v1.1",
        "TARGET=arXiv:2612.40025v1 (Crawford-Dawkins-Heath-Henderschedt-Schwieder)",
        "T2_C4_EXACT_Q5=32 Q8=74 PASS",
        "T3_LONG_CYCLES_INEQS_S5_2000=PASS",
        "T3_C5_UNSAT_T5_10=" + ",".join(str(x) for x in c5_nodes),
        "T4_STEP1_SHARPNESS_S5_2000_AND_R5_R6=PASS",
        "T5A_C6_C6_K7_CE=PASS N8_UNSAT_NODES=" + str(nd_c66) + " EXACT=8",
        "T5B_C6_UNSAT_T7_10=" + ",".join(str(x) for x in c6_nodes),
        "STATUS=PASS_ALL",
    ]
    body = "\n".join(lines) + "\n"
    h = fnv1a_update(0xCBF29CE484222325, body.encode("ascii"))
    sys.stdout.write(body)
    sys.stdout.write("FNV1A_64=%016x\n" % h)


if __name__ == "__main__":
    main()

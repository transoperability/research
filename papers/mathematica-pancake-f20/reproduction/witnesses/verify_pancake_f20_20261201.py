#!/usr/bin/env python3
"""
Standalone Zero-Dependency (/usr/bin/python3 -I -B -O) Exact Verifier for MATHEMATICA-pancake-f20.

Verifies independently from first principles:
1. Exact exhaustive BFS on S_2..S_6 matching OEIS A058986 [1, 3, 4, 5, 7], and exact uniqueness
   of the 2 antipodal d=7 permutations in S_6 ([4,6,2,5,1,3] and [5,3,6,1,4,2]).
2. Exact d=13 optimality (explicit 13-flip sorting sequence + exact branch-and-bound d<=12 FALSE)
   for all 6 antipodal permutations EX11_0..EX11_5 of S_11.
3. Exact NEGCTRL padding counterexamples ([7]+B6 -> d=7, [20]+HS19_A -> d=22, [20]+rev(HS19_A) -> d=22).
4. POSCTRL calibration on Jager (2020) / Heydari-Sudborough S_19 witnesses HS19_A, HS19_B (d=22 exact).
5. NEW exact lower bound f(20) >= 23 (giving 23 <= f(20) <= 24) via 5 explicit d=23 witnesses
   W20_0..W20_4 (including W20_0 unique 6+1+6+1+6 survivor and 4 HS19+20 extensions):
   both explicit 23-flip sorting path replay and exact exhaustive proof that NO sorting path of
   length <= 22 exists for any of W20_0..W20_4.
"""
import collections
import json
import os
import time


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


def compute_gap(p, n):
    g = 1 if p[n - 1] != n else 0
    for i in range(n - 1):
        d = p[i] - p[i + 1]
        if d != 1 and d != -1:
            g += 1
    return g


def has_m1(p, n):
    top = p[0]
    if p[n - 1] != n and top == n:
        return True
    for k in range(2, n):
        d1 = p[k - 1] - p[k]
        if d1 != 1 and d1 != -1:
            d2 = top - p[k]
            if d2 == 1 or d2 == -1:
                return True
    return False


def chain_budget0(p, n, gap, prev_k):
    """Exact iterative fast path when wasted-flip budget is 0: every move MUST reduce gap by 1."""
    hist = []
    cur_gap = gap
    pk_prev = prev_k
    while cur_gap > 0:
        top = p[0]
        m1 = []
        if p[n - 1] != n and top == n and pk_prev != n:
            m1.append(n)
        for k in range(2, n):
            if k == pk_prev:
                continue
            d1 = p[k - 1] - p[k]
            if d1 != 1 and d1 != -1:
                d2 = top - p[k]
                if d2 == 1 or d2 == -1:
                    m1.append(k)
        if not m1:
            for kh in reversed(hist):
                p[:kh] = p[kh - 1::-1]
            return False
        if len(m1) == 1:
            k = m1[0]
            p[:k] = p[k - 1::-1]
            hist.append(k)
            cur_gap -= 1
            pk_prev = k
        else:
            for k in m1:
                p[:k] = p[k - 1::-1]
                if chain_budget0(p, n, cur_gap - 1, k):
                    p[:k] = p[k - 1::-1]
                    for kh in reversed(hist):
                        p[:kh] = p[kh - 1::-1]
                    return True
                p[:k] = p[k - 1::-1]
            for kh in reversed(hist):
                p[:kh] = p[kh - 1::-1]
            return False
    for kh in reversed(hist):
        p[:kh] = p[kh - 1::-1]
    return True


def can_sort_within_budget(p, n, gap, budget, prev_k):
    """Exact DFS: returns True iff p can reach identity [1..n] using at most gap + budget flips."""
    if gap == 0:
        return True
    if budget == 0:
        return chain_budget0(p, n, gap, prev_k)
    top = p[0]
    m1, z0, p1 = [], [], []
    for k in range(2, n + 1):
        if k == prev_k:
            continue
        pk = (n + 1) if k == n else p[k]
        old_d = p[k - 1] - pk
        old_g = 1 if (old_d != 1 and old_d != -1) else 0
        new_d = top - pk
        new_g = 1 if (new_d != 1 and new_d != -1) else 0
        dg = new_g - old_g
        if dg == -1:
            m1.append(k)
        elif dg == 0:
            z0.append(k)
        elif budget >= 2:
            p1.append(k)
    for k in m1:
        p[:k] = p[k - 1::-1]
        if can_sort_within_budget(p, n, gap - 1, budget, k):
            p[:k] = p[k - 1::-1]
            return True
        p[:k] = p[k - 1::-1]
    nb = budget - 1
    for k in z0:
        p[:k] = p[k - 1::-1]
        if nb > 0 or has_m1(p, n):
            if can_sort_within_budget(p, n, gap, nb, k):
                p[:k] = p[k - 1::-1]
                return True
        p[:k] = p[k - 1::-1]
    if budget >= 2:
        nb2 = budget - 2
        for k in p1:
            p[:k] = p[k - 1::-1]
            if nb2 > 0 or has_m1(p, n):
                if can_sort_within_budget(p, n, gap + 1, nb2, k):
                    p[:k] = p[k - 1::-1]
                    return True
            p[:k] = p[k - 1::-1]
    return False


def prove_no_sort_le(perm, max_L):
    n = len(perm)
    g = compute_gap(perm, n)
    if max_L < g:
        return True
    p = list(perm)
    return not can_sort_within_budget(p, n, g, max_L - g, -1)


def verify_moves(perm, moves, expected_len):
    n = len(perm)
    require(sorted(perm) == list(range(1, n + 1)), f"Invalid permutation {perm}")
    require(len(moves) == expected_len, f"Expected {expected_len} moves, got {len(moves)}")
    p = list(perm)
    for step, k in enumerate(moves):
        require(2 <= k <= n, f"Illegal flip k={k} at step {step}")
        p[:k] = p[k - 1::-1]
    require(p == list(range(1, n + 1)), f"Moves failed to sort {perm}: ended at {p}")


def check_bfs_small():
    expected = {2: 1, 3: 3, 4: 4, 5: 5, 6: 7}
    for n, exp_d in expected.items():
        id_t = tuple(range(1, n + 1))
        dist = {id_t: 0}
        q = collections.deque([id_t])
        while q:
            u = q.popleft()
            d = dist[u]
            for k in range(2, n + 1):
                v = u[k - 1::-1] + u[k:]
                if v not in dist:
                    dist[v] = d + 1
                    q.append(v)
        mx = max(dist.values())
        require(mx == exp_d, f"S_{n} diameter {mx} != {exp_d}")
        if n == 6:
            d7 = sorted(list(k) for k, v in dist.items() if v == 7)
            require(d7 == [[4, 6, 2, 5, 1, 3], [5, 3, 6, 1, 4, 2]], f"Unexpected S_6 d=7 set: {d7}")
    print("[CHECK 1] Exhaustive BFS on S_2..S_6 matches OEIS A058986 [1,3,4,5,7]; S_6 d=7 unique 2 perms verified.")


def verify_item_list(items, check_lower=True):
    for item in items:
        perm = item["perm"]
        d = item["exact_d"]
        verify_moves(perm, item["moves"], d)
        if check_lower:
            require(prove_no_sort_le(perm, d - 1), f"{item['name']} unexpectedly sorted in <= {d - 1} flips!")


def main():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "witnesses_pancake_f20.json"), "r") as f:
        data = json.load(f)

    check_bfs_small()

    verify_item_list(data["ex11_antipodes"], check_lower=True)
    print(f"[CHECK 2] All {len(data['ex11_antipodes'])} S_11 antipodes verified at exact d=13.")

    verify_item_list(data["negctrl_padding"], check_lower=True)
    print(f"[CHECK 3] {len(data['negctrl_padding'])} NEGCTRL padding bounds ([7]+B6=7, [20]+HS19=22, [20]+rev=22) verified.")

    verify_item_list(data["posctrl_n19"], check_lower=True)
    print(f"[CHECK 4] POSCTRL Jager/HS S_19 witnesses (HS19_A, HS19_B) verified at exact d=22.")

    t_w = time.time()
    # Inputs w_0 through w_4 printed in Section 3 of the accompanying paper.
    w0 = (4, 6, 2, 5, 1, 3, 7, 9, 13, 11, 8, 12, 10, 14, 16, 20, 18, 15, 19, 17)
    prefix = (1, 7, 5, 3, 6, 4, 2, 8, 14, 12, 10, 13, 11, 9, 15)
    tails = (
        (17, 19, 16, 20, 18), (20, 17, 19, 16, 18),
        (20, 18, 16, 19, 17), (18, 20, 16, 19, 17),
    )
    expected = (w0, *(prefix + tail for tail in tails))
    entries = data["n20_d23_witnesses"]
    require(tuple(tuple(item["perm"]) for item in entries) == expected,
            "The size-20 witness list differs from the five stacks printed in the paper.")
    require(all(item["exact_d"] == 23 for item in entries), "Incorrect size-20 distance label.")
    verify_item_list(entries, check_lower=True)
    print(f"[CHECK 5] NEW f(20) >= 23 PROVEN across {len(data['n20_d23_witnesses'])} explicit d=23 witnesses "
          f"in {time.time() - t_w:.2f}s (0 paths <= 22 + 23-flip sorting verified).")

    print(f"ALL STANDALONE VERIFICATIONS PASSED in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()

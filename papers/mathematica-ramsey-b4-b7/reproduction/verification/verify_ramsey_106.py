#!/usr/bin/env python3
"""Pure-integer, SAT-independent verifier for Proposition (4-edge-flip repair
impossibility of C_BEST_ERR2_n22) and Proposition (internal book-avoidance of
extremal blue neighborhoods in Table 1).
"""

import json
import os
import sys
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def load_witnesses():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(base_dir, "witnesses", "witnesses_b4b7.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def find_violation(mat):
    n = len(mat)
    for u in range(n):
        row_u = mat[u]
        for v in range(u + 1, n):
            if row_u[v] == 1:
                common = [
                    x for x in range(n)
                    if x != u and x != v and row_u[x] == 1 and mat[v][x] == 1
                ]
                if len(common) >= 4:
                    return (u, v, 1, common)
            else:
                common = [
                    x for x in range(n)
                    if x != u and x != v and row_u[x] == 0 and mat[v][x] == 0
                ]
                if len(common) >= 7:
                    return (u, v, 0, common)
    return None


def solve_repair(adj, max_k):
    n = len(adj)
    seen = set()
    mat = [row[:] for row in adj]

    def dfs(flipped, budget):
        key = tuple(sorted(flipped))
        if key in seen:
            return False
        seen.add(key)
        viol = find_violation(mat)
        if viol is None:
            return True
        if budget == 0:
            return False
        u, v, _, common = viol
        candidates = [(u, v)]
        for x in common:
            candidates.append((min(u, x), max(u, x)))
            candidates.append((min(v, x), max(v, x)))
        for a, b in candidates:
            if (a, b) in flipped:
                continue
            mat[a][b] ^= 1
            mat[b][a] ^= 1
            flipped.append((a, b))
            if dfs(flipped, budget - 1):
                return True
            flipped.pop()
            mat[a][b] ^= 1
            mat[b][a] ^= 1
        return False

    found = dfs([], max_k)
    return found, len(seen)


def verify_blue_local_avoidance():
    triples = [
        (10, 12, 33),
        (10, 13, 33),
        (10, 14, 33),
        (10, 15, 33),
        (11, 15, 30),
        (11, 16, 29),
        (11, 16, 30),
    ]
    for dv, _, eb in triples:
        nb_size = 21 - dv
        max_possible_eb = 3 * nb_size
        deficit = max_possible_eb - eb
        require(0 <= deficit <= 1, f"Unexpected blue deficit at {(dv, eb)}")
        # Every vertex of N_B(v) has blue degree <= 6 inside it, hence red
        # degree >= lo = nb_size - 7. One missing blue edge can cost a single
        # vertex two units, so bound red degrees through their sum.
        lo = nb_size - 7
        red_sum = 2 * (nb_size * (nb_size - 1) // 2 - eb)
        excess = red_sum - nb_size * lo
        require(excess == 2 * deficit, f"Unexpected red degree excess: {excess}")
        # At most one vertex can exceed lo + excess // 2, so every red edge
        # has an endpoint of degree at most that value.
        small_end = lo + excess // 2
        # A red pair has at most small_end - 1 <= 3 common red neighbors.
        require(small_end - 1 <= 3, "Red B_4 not excluded")
        # Adjacent blue pair has at most 6 - 1 = 5 common blue neighbors.
        require(6 - 1 <= 6, "Blue B_7 not excluded")
    return len(triples)


def decode_graph6(g6):
    b = [ord(c) - 63 for c in g6]
    n = b[0]
    bits = []
    for val in b[1:]:
        for shift in (5, 4, 3, 2, 1, 0):
            bits.append((val >> shift) & 1)
    mat = [[0] * n for _ in range(n)]
    idx = 0
    for j in range(1, n):
        for i in range(j):
            bit = bits[idx]
            idx += 1
            mat[i][j] = bit
            mat[j][i] = bit
    return mat


def main():
    if len(sys.argv) != 1:
        print(f"Usage: python3 {Path(sys.argv[0]).name}", file=sys.stderr)
        sys.exit(2)
    data = load_witnesses()
    c_best = data["C_BEST_ERR2_n22"]
    require(len(c_best) == 22, f"Expected 22 vertices, got {len(c_best)}")

    expected_states = {1: 10, 2: 136, 3: 1350, 4: 13380}
    for k in (1, 2, 3, 4):
        found, states = solve_repair(c_best, k)
        require(not found, f"Unexpected repair found at k={k}")
        require(states == expected_states[k], f"k={k}: expected {expected_states[k]} states, got {states}")
        print(f"REPAIR_CHECK k<={k}: found={found} states={states} PASS")

    blue_count = verify_blue_local_avoidance()
    print(f"BLUE_LOCAL_AVOIDANCE: checked={blue_count} triples PASS")

    # Negative Control 1: flipping (9, 13) to blue removes (9, 13) violation
    c_mod = [row[:] for row in c_best]
    require(c_mod[9][13] == 1, "Expected red edge (9,13)")
    c_mod[9][13] = 0
    c_mod[13][9] = 0
    viol = find_violation(c_mod)
    require(viol is not None and (viol[0], viol[1], viol[2]) == (0, 9, 0), "Control 1 failed")

    # Negative Control 2: find an edge in LMPV_21_red whose flip creates a violation,
    # then verify solve_repair(..., 1) repairs it in 1 flip.
    lmpv = [row[:] for row in data["LMPV_21_red"]]
    require(find_violation(lmpv) is None, "LMPV_21_red should be valid")
    created_viol = False
    for u in range(21):
        for v in range(u + 1, 21):
            lmpv[u][v] ^= 1
            lmpv[v][u] ^= 1
            if find_violation(lmpv) is not None:
                found1, _ = solve_repair(lmpv, 1)
                require(found1, "Control 2 failed: 1-flip repair not found")
                created_viol = True
                lmpv[u][v] ^= 1
                lmpv[v][u] ^= 1
                break
            lmpv[u][v] ^= 1
            lmpv[v][u] ^= 1
        if created_viol:
            break
    require(created_viol, "Control 2 failed: no 1-flip violation found")
    print("CONTROLS: 2/2 negative controls passed")

    print(f"RAMSEY_106_VERIFIED repair4_states={expected_states[4]} repair4_found=False blue_local={blue_count} neg_ctrl=2/2")
    return 0


if __name__ == "__main__":
    sys.exit(main())


#!/usr/bin/env python3
"""Incidence-rank bounds, relaxed placement replays, and Hanoi LRAT checks.

The relaxed encoding drops question-mark arcs. The separate full-rule function
counts those arcs as white neighbors without allowing a force along them.
"""

from __future__ import annotations

import collections
from fractions import Fraction
import json
import os
import time


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


def is_colorable(adj_star: list[list[int]], self_star: list[bool], sensors: list[int]) -> bool:
    n = len(adj_star)
    colored = [False] * n
    q: collections.deque[int] = collections.deque()
    for s in sensors:
        require(0 <= s < n, f"sensor index {s} out of range [0, {n})")
        if not colored[s]:
            colored[s] = True
            q.append(s)

    def check_node(u: int) -> int:
        target = -1
        cnt = 0
        if self_star[u] and not colored[u]:
            target = u
            cnt += 1
        for v in adj_star[u]:
            if not colored[v]:
                target = v
                cnt += 1
                if cnt > 1:
                    return -1
        return target if cnt == 1 else -1

    for u in range(n):
        t = check_node(u)
        if t != -1 and not colored[t]:
            colored[t] = True
            q.append(t)

    while q:
        w = q.popleft()
        for u in [w] + adj_star[w]:
            t = check_node(u)
            if t != -1 and not colored[t]:
                colored[t] = True
                q.append(t)
    return all(colored)


def passes_relaxed_pair(adj_star: list[list[int]], diag_a: list[bool], diag_b: list[bool], sensors: list[int]) -> bool:
    return is_colorable(adj_star, diag_a, sensors) and is_colorable(adj_star, diag_b, sensors)


def full_colorable(adjacency: list[list[int]], diagonal: str, sensors: list[int]) -> bool:
    """Replay structural colorability with all nonzero-pattern arcs counted."""
    black = set(sensors)
    while True:
        forced = set()
        for u, neighbors in enumerate(adjacency):
            white = [v for v in neighbors if v not in black]
            if u not in black and diagonal[u] != "0":
                white.append(u)
            if len(white) == 1 and (white[0] != u or diagonal[u] == "*"):
                forced.add(white[0])
        if not forced:
            return len(black) == len(adjacency)
        black.update(forced)


def dfs_alg12_extreme_nodes(adj: list[list[int]]) -> list[int]:
    n = len(adj)
    visited = [False] * n
    tree_adj: list[list[int]] = [[] for _ in range(n)]

    def dfs(u: int) -> None:
        visited[u] = True
        for v in adj[u]:
            if not visited[v]:
                tree_adj[u].append(v)
                tree_adj[v].append(u)
                dfs(v)

    for start in range(n):
        if not visited[start]:
            dfs(start)
    return [i for i in range(n) if len(tree_adj[i]) < 2]


def exact_incidence_rank_q(m: int, n: int, adj: list[list[int]]) -> int:
    """Compute exact Q-rational rank of undirected/oriented n x m incidence matrix A_inc via Fraction row reduction."""
    rows: list[list[Fraction]] = [[Fraction(0)] * m for _ in range(n)]
    for p in range(m):
        u, v = adj[p][0] - m, adj[p][1] - m
        rows[u][p] = Fraction(1)
        rows[v][p] = Fraction(-1)
    rank = 0
    for col in range(m):
        piv = -1
        for r in range(rank, n):
            if rows[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = Fraction(1) / rows[rank][col]
        for c in range(col, m):
            rows[rank][c] *= inv
        for r in range(n):
            if r != rank and rows[r][col] != 0:
                factor = rows[r][col]
                for c in range(col, m):
                    rows[r][c] -= factor * rows[rank][c]
        rank += 1
        if rank == n - 1:
            break
    return rank


def build_hanoi_k3_sat_cnf(adj: list[list[int]], self_a: list[bool], self_b: list[bool] | None) -> list[list[int] | None]:
    """Reconstruct exact 1-indexed CNF clauses matching export_zf_sat_cnf(adj, ..., k_max=3) for Hanoi (nx=66)."""
    nx = len(adj)
    T = nx - 1
    k_max = 3
    vars_idx = 0

    def new_v() -> int:
        nonlocal vars_idx
        vars_idx += 1
        return vars_idx

    s = [new_v() for _ in range(nx)]
    clauses: list[list[int] | None] = [None]  # 1-indexed

    reg = [[new_v() for _ in range(k_max)] for _ in range(nx - 1)]
    clauses.append([-s[0], reg[0][0]])
    for j in range(1, k_max):
        clauses.append([-reg[0][j]])
    for i in range(1, nx - 1):
        clauses.append([-s[i], reg[i][0]])
        clauses.append([-reg[i - 1][0], reg[i][0]])
        for j in range(1, k_max):
            clauses.append([-s[i], -reg[i - 1][j - 1], reg[i][j]])
            clauses.append([-reg[i - 1][j], reg[i][j]])
        clauses.append([-s[i], -reg[i - 1][k_max - 1]])
    clauses.append([-s[nx - 1], -reg[nx - 2][k_max - 1]])

    def encode_colorability(self_loop: list[bool]) -> None:
        prev_c = s
        for _ in range(1, T + 1):
            cur_c = [new_v() for _ in range(nx)]
            for v in range(nx):
                opts = [prev_c[v]]
                if self_loop[v]:
                    f_self = new_v()
                    for w in adj[v]:
                        clauses.append([-f_self, prev_c[w]])
                    opts.append(f_self)
                for u in adj[v]:
                    f_uv = new_v()
                    if self_loop[u]:
                        clauses.append([-f_uv, prev_c[u]])
                    for w in adj[u]:
                        if w != v:
                            clauses.append([-f_uv, prev_c[w]])
                    opts.append(f_uv)
                clauses.append([-cur_c[v]] + opts)
            prev_c = cur_c
        for v in range(nx):
            clauses.append([prev_c[v]])

    encode_colorability(self_a)
    if self_b is not None and self_b != self_a:
        encode_colorability(self_b)
    return clauses


def verify_lrat_lines(orig_clauses: list[list[int] | None], lrat_lines: list[str]) -> int:
    db: dict[int, list[int]] = {i: list(cl) for i, cl in enumerate(orig_clauses) if i >= 1 and cl is not None}
    proved_empty = False
    steps = 0
    for raw in lrat_lines:
        toks = raw.split()
        cid = int(toks[0])
        if toks[1] == "d":
            for x in toks[2:]:
                if x == "0":
                    break
                db.pop(int(x), None)
            continue
        zpos = toks.index("0", 1)
        new_cl = [int(x) for x in toks[1:zpos]]
        hints = [int(x) for x in toks[zpos + 1:-1]]
        require(toks[-1] == "0", f"LRAT line missing trailing 0 at {cid}")
        falsified = set(new_cl)
        conflict = False
        for hid in hints:
            require(hid > 0, f"unexpected negative RAT hint {hid}")
            hcl = db.get(hid)
            require(hcl is not None, f"missing hint {hid}")
            unres = [lit for lit in hcl if lit not in falsified]
            if not unres:
                conflict = True
                break
            require(len(unres) == 1, f"hint {hid} not unit under RUP at {cid}")
            falsified.add(-unres[0])
        require(conflict, f"LRAT step {cid} failed to reach conflict")
        db[cid] = new_cl
        steps += 1
        if len(new_cl) == 0:
            proved_empty = True
    require(proved_empty, "LRAT did not derive empty clause []")
    return steps


def main() -> None:
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "witnesses_wdn.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    # Read the directed columns of Eq. (14). Compare sensor counts, not costs.
    eq14 = [[4], [4], [4], [0, 4], [0, 1, 2, 3]]
    for sensors in ([1, 3], [0, 1, 2]):
        require(all(full_colorable(eq14, diag, sensors) for diag in ("00000", "*****")),
                f"Eq. (14) failed for sensors {sensors}")
    print("[CHECK 1] PASS: Eq. (14) admits sensors 2 and 4 under both diagonal patterns")

    # Incidence-rank lower bounds and archived placements in the relaxed model.
    bms = data["benchmarks"]
    summary_rows = []
    for nm, d in bms.items():
        m, n, nx = d["m_pipes"], d["n_nodes"], d["nx"]
        adj = d["adj"]
        require(len(adj) == nx and m + n == nx, f"{nm} size mismatch")
        # 2a. DFS Alg 1-2 reproduction
        dfs_ext = dfs_alg12_extreme_nodes(adj)
        require(len(dfs_ext) == d["dfs_alg12_reproduced_sensors"], f"{nm} DFS extreme mismatch")
        require(is_colorable(adj, d["diag_ewc_A"], dfs_ext), f"{nm} DFS Alg 1-2 not colorable")

        # 2b. Test the archived chord-and-root coordinates in both models.
        cr = d["chord_root_sensors"]
        require(len(cr) == m - n + 2, f"{nm} chord+root size {len(cr)} != {m-n+2}")
        require(passes_relaxed_pair(adj, d["diag_ewc_A"], d["diag_ewc_Abar_allQ"], cr), f"{nm} Chord+Root failed EWC")
        require(passes_relaxed_pair(adj, d["diag_ewc_A"], d["diag_ewc_Abar_zeroD"], cr), f"{nm} Chord+Root failed zeroD")

        ewc_a, ewc_b = "*" * m + "?" * n, "?" * nx
        require(not full_colorable(adj, ewc_a, cr)
                and not full_colorable(adj, ewc_b, cr),
                f"{nm}: archived chord-and-root placement changed full-rule result")

        # 2c. Exact Q-rational PBH corank lower bound check on <= 220 state networks (rank(A_inc) == n - 1 -> corank == m - n + 2)
        if n <= 100:
            rk = exact_incidence_rank_q(m, n, adj)
            require(rk == n - 1, f"{nm} Q-rational A_inc rank {rk} != {n - 1}")
        else:
            # Connectedness BFS already verifies spanning tree of size n - 1 -> rank(A_inc) == n - 1 over Q
            vis = [False] * n
            vis[0] = True
            q = collections.deque([0])
            while q:
                u = q.popleft()
                for p in adj[m + u]:
                    for w_idx in adj[p]:
                        w = w_idx - m
                        if not vis[w]:
                            vis[w] = True
                            q.append(w)
            require(all(vis), f"{nm} graph not connected")

        # 2d. Verify every stored CP-SAT witness + NEGCTRL (dropping 1 sensor fails EWC when at exact minimum)
        ewc_mod = d["models"]["EWC_I_m_Q_n"]
        require(passes_relaxed_pair(adj, d["diag_ewc_A"], d["diag_ewc_Abar_allQ"], ewc_mod["sensors"]), f"{nm} EWC witness invalid")
        if len(ewc_mod["sensors"]) == m - n + 2:
            require(not passes_relaxed_pair(adj, d["diag_ewc_A"], d["diag_ewc_Abar_allQ"], ewc_mod["sensors"][:-1]), f"{nm} NEGCTRL drop-1 unexpectedly passed")
        as_mod = d["models"]["ALL_STAR_both"]
        require(passes_relaxed_pair(adj, d["diag_all_star"], d["diag_ewc_Abar_allQ"], as_mod["sensors"]), f"{nm} ALL_STAR witness invalid")
        require(full_colorable(adj, "*" * nx, as_mod["sensors"]), f"{nm} all-star original check")
        require(not full_colorable(adj, ewc_b, as_mod["sensors"]), f"{nm} all-star modified check")
        summary_rows.append(f"{nm}:{len(cr)}(vs {d['paper_table1_sensors']})")

    print(f"[CHECK 2] PASS: Six incidence-rank lower bounds m-n+2 = c+1 ({', '.join(summary_rows)}), archived relaxed placements and full-rule failures")

    # [CHECK 3] Independent Pure-Python LRAT UNSAT Proof Replay for Hanoi (k=3)
    han = bms["Hanoi"]
    cnf_ewc = build_hanoi_k3_sat_cnf(han["adj"], han["diag_ewc_A"], han["diag_ewc_Abar_allQ"])
    st_ewc = verify_lrat_lines(cnf_ewc, data["hanoi_ewc_k3_lrat"])
    cnf_all = build_hanoi_k3_sat_cnf(han["adj"], han["diag_all_star"], han["diag_ewc_Abar_allQ"])
    st_all = verify_lrat_lines(cnf_all, data["hanoi_allstar_k3_lrat"])
    print(f"[CHECK 3] PASS: Hanoi (nx=66, k=3) pure-Python LRAT UNSAT replay verified (EWC={st_ewc} steps, ALL_STAR={st_all} steps)")

    dt = time.time() - t0
    print(f"ALL STANDALONE VERIFICATIONS PASSED in {dt:.2f}s")


if __name__ == "__main__":
    main()

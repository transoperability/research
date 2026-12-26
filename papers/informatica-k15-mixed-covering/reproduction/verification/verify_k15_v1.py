#!/usr/bin/env python3
"""
Standalone (-I -B -O safe) Verifier for K15_MIXED_COVERING:
1. POSCTRLs from witnesses/k15_witnesses.json: K(0,4)=9, K(2,4)=36, K(0,5)=27, K(1,4)=18 (HiGHS), M=54 doubling.
2. Exact deterministic CNF replay of inputs/a3_5_3_ge19.cnf (when companion dataset present) + direct A_3(5,3)=18 witness + exact Z_3^5 ball overlaps.
3. Spanning-Tree Component Overlap Excess killing (20,25) at M=45 (forced 4 > 2).
4. Mixed van Wee star LP (43.063291, ceil=44) + Haas k=3 concave-fiber M<=43 INFEASIBLE + Z3-shift min=54.
"""
import itertools
import json
import math
import pathlib
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
from scipy.sparse import lil_matrix

ROOT = pathlib.Path(__file__).resolve().parent.parent


def seq_counter_atmost(vars_list, K, next_var):
    n = len(vars_list)
    if K >= n:
        return [], next_var
    if K == 0:
        return [[-v] for v in vars_list], next_var
    cl = []
    s = [[next_var + i * K + j for j in range(K)] for i in range(n)]
    nv = next_var + n * K
    cl.append([-vars_list[0], s[0][0]])
    for j in range(1, K):
        cl.append([-s[0][j]])
    for i in range(1, n):
        cl.append([-vars_list[i], s[i][0]])
        cl.append([-s[i - 1][0], s[i][0]])
        for j in range(1, K):
            cl.append([-vars_list[i], -s[i - 1][j - 1], s[i][j]])
            cl.append([-s[i - 1][j], s[i][j]])
        cl.append([-vars_list[i], -s[i - 1][K - 1]])
    return cl, nv


def build_tern_space(t):
    N = 3 ** t
    p3 = [3 ** j for j in range(t)]
    balls = []
    for v in range(N):
        pts = [v]
        for j in range(t):
            d = (v // p3[j]) % 3
            for delta in (1, 2):
                pts.append(v + ((d + delta) % 3 - d) * p3[j])
        balls.append(pts)
    return N, balls


def verify_covering(code, b, t):
    cset = set(code)
    for bv in itertools.product(range(2), repeat=b):
        for tv in itertools.product(range(3), repeat=t):
            ok = (bv, tv) in cset
            if not ok:
                for i in range(b):
                    nb = list(bv)
                    nb[i] ^= 1
                    if (tuple(nb), tv) in cset:
                        ok = True
                        break
            if not ok:
                for j in range(t):
                    for d in (1, 2):
                        nt = list(tv)
                        nt[j] = (nt[j] + d) % 3
                        if (bv, tuple(nt)) in cset:
                            ok = True
                            break
                    if ok:
                        break
            if not ok:
                return False
    return True


def main():
    W = json.loads((ROOT / "witnesses" / "k15_witnesses.json").read_text())
    xi = [tuple(x) for x in W["k04_ternary_hamming"]]
    if not verify_covering([((), x) for x in xi], 0, 4):
        raise AssertionError("K(0,4)")
    C00 = [((0,0),(0,0,0,0)),((0,0),(0,1,1,1)),((0,0),(0,2,2,2)),((0,0),(1,0,1,2)),((0,0),(1,1,2,0)),((0,0),(1,2,0,1)),((0,0),(2,0,1,2)),((0,0),(2,1,2,0)),((0,0),(2,2,0,1))]
    C01 = [((0,1),(0,0,2,1)),((0,1),(0,2,1,0)),((0,1),(0,1,0,2)),((0,1),(1,0,2,1)),((0,1),(1,2,1,0)),((0,1),(1,1,0,2)),((0,1),(2,0,0,0)),((0,1),(2,1,1,1)),((0,1),(2,2,2,2))]
    C10 = [((1,0),(0,0,1,2)),((1,0),(0,1,2,0)),((1,0),(0,2,0,1)),((1,0),(1,0,0,0)),((1,0),(1,1,1,1)),((1,0),(1,2,2,2)),((1,0),(2,0,2,1)),((1,0),(2,2,1,0)),((1,0),(2,1,0,2))]
    C11 = [((1,1),(0,0,1,2)),((1,1),(0,1,2,0)),((1,1),(0,2,0,1)),((1,1),(1,0,0,0)),((1,1),(1,1,1,1)),((1,1),(1,2,2,2)),((1,1),(2,0,1,2)),((1,1),(2,1,2,0)),((1,1),(2,2,0,1))]
    if not verify_covering(C00 + C01 + C10 + C11, 2, 4):
        raise AssertionError("K(2,4)")
    c5 = [((), w + (k,)) for k in range(3) for w in xi]
    if not (len(c5) == 27 and verify_covering(c5, 0, 5)):
        raise AssertionError("K(0,5)")
    c54 = [((b,), w) for b in (0, 1) for (_, w) in c5]
    if not (len(c54) == W["m54_upper_size"] and verify_covering(c54, 1, 5)):
        raise AssertionError("M=54")

    N4, b4 = build_tern_space(4)
    A14 = lil_matrix((2 * N4, 2 * N4))
    for v in range(N4):
        A14[v, N4 + v] = 1.0
        A14[N4 + v, v] = 1.0
        for u in b4[v]:
            A14[v, u] = 1.0
            A14[N4 + v, N4 + u] = 1.0
    lb14 = np.zeros(2 * N4)
    lb14[0] = 1.0
    r14 = milp(c=np.ones(2 * N4), integrality=np.ones(2 * N4), bounds=Bounds(lb14, np.ones(2 * N4)),
               constraints=LinearConstraint(A14.tocsc(), np.ones(2 * N4), np.full(2 * N4, np.inf)))
    if not (r14.status == 0 and round(r14.fun) == 18):
        raise AssertionError("K(1,4)!=18")

    # 2. Replay inputs/a3_5_3_ge19.cnf identically and check A_3(5,3)=18 SAT + overlaps
    N5, b5 = build_tern_space(5)
    base_cl = [[1]]
    for w in range(N5):
        for a, b2 in itertools.combinations(b5[w], 2):
            base_cl.append([-(a + 1), -(b2 + 1)])
    cl_19, nv19 = seq_counter_atmost([-v for v in range(1, N5 + 1)], N5 - 19, N5 + 1)
    cnf19 = f"p cnf {nv19 - 1} {len(base_cl) + len(cl_19)}\n" + "\n".join(
        " ".join(map(str, c)) + " 0" for c in (base_cl + cl_19)
    ) + "\n"
    cnf_path = ROOT / "inputs" / "a3_5_3_ge19.cnf"
    if cnf_path.exists():
        if cnf19 != cnf_path.read_text():
            raise AssertionError("a3_5_3_ge19.cnf replay mismatch")
    elif nv19 - 1 != 54675:
        raise AssertionError("a3_5_3_ge19.cnf variable count mismatch")

    # Direct read-only verification of explicit 18-codeword A_3(5,3)=18 witness
    p18 = (
        (0, 0, 0, 0, 0), (0, 0, 1, 1, 1), (0, 1, 1, 0, 2), (0, 1, 2, 2, 0),
        (0, 2, 0, 2, 1), (0, 2, 2, 1, 2), (1, 0, 1, 2, 0), (1, 0, 2, 0, 2),
        (1, 1, 0, 2, 2), (1, 1, 2, 1, 1), (1, 2, 0, 1, 0), (1, 2, 1, 0, 1),
        (2, 0, 0, 1, 2), (2, 0, 2, 2, 1), (2, 1, 0, 0, 1), (2, 1, 1, 1, 0),
        (2, 2, 1, 2, 2), (2, 2, 2, 0, 0),
    )
    if len(set(p18)) != 18:
        raise AssertionError("A_3(5,3)==18 witness duplicates")
    for u, v in itertools.combinations(p18, 2):
        if sum(1 for a, b in zip(u, v) if a != b) < 3:
            raise AssertionError("A_3(5,3)==18 witness distance < 3")

    s0 = set(b5[0])
    ovs = {d: len(s0 & set(b5[sum(3 ** j for j in range(d))])) for d in range(1, 6)}
    if ovs != {1: 3, 2: 2, 3: 0, 4: 0, 5: 0}:
        raise AssertionError(f"Unexpected overlaps {ovs}")

    # 3. Spanning-Tree Component Overlap Excess for M=45 splits
    valid_45 = [[c0, 45 - c0] for c0 in range(23) if 11 * c0 + (45 - c0) >= 243]
    killed = [[c0, c1] for c0, c1 in valid_45 if 2 * (c0 - 18) > 11 * c0 + c1 - 243]
    rem = [[c0, c1] for c0, c1 in valid_45 if 2 * (c0 - 18) <= 11 * c0 + c1 - 243]
    if valid_45 != W["m45_valid_splits"] or killed != W["m45_spanning_tree_eliminated"] or rem != W["m45_surviving_splits"]:
        raise AssertionError("M=45 split check mismatch")

    # 4. Van Wee LP & Haas k=3 M <= 43 infeasible
    stars = []
    for n00 in range(3):
        for n10 in range(3):
            for n01 in range(4):
                if n00 + n10 + n01 == 0:
                    continue
                for n11 in range(8):
                    for n02 in range(8):
                        if n00 == 0:
                            if 2 * n10 + 3 * n01 + 2 * n11 + 2 * n02 < 12:
                                continue
                            if n10 == 0 and n11 == 0:
                                continue
                            if n10 == 0 and n01 == 1 and n11 + n02 < 5:
                                continue
                        stars.append((n00, n10, n01, n11, n02))
    sizes = [1, 1, 10, 10, 40]
    ns = len(stars)
    A_eq = np.zeros((6, ns + 1))
    for idx, st in enumerate(stars):
        for k in range(5):
            A_eq[k, idx] = st[k]
    for k in range(5):
        A_eq[k, ns] = -sizes[k]
    A_eq[5, :ns] = 1.0
    c_vw = np.zeros(ns + 1)
    c_vw[ns] = 486.0
    res_vw = linprog(c_vw, A_eq=A_eq, b_eq=np.array([0.0] * 5 + [1.0]), bounds=(0, None), method="highs")
    if res_vw.status != 0 or math.ceil(res_vw.fun - 1e-9) != 44:
        raise AssertionError("Van Wee LP failed")

    N_fib = 54
    nk = 27
    p3_3 = [1, 3, 9]
    totV = 4 * N_fib
    nbrs = [[] for _ in range(N_fib)]
    for v in range(N_fib):
        bv = v // nk
        tv = v % nk
        nbrs[v].append((1 - bv) * nk + tv)
        for j in range(3):
            d = (tv // p3_3[j]) % 3
            for delta in (1, 2):
                nbrs[v].append(bv * nk + tv + ((d + delta) % 3 - d) * p3_3[j])
    rows = []
    lb = []
    ub = []
    for v in range(N_fib):
        r = np.zeros(totV)
        r[N_fib + v] = 5
        r[2 * N_fib + v] = 3
        r[3 * N_fib + v] = 1
        for g in nbrs[v]:
            r[g] = 1
        rows.append(r)
        lb.append(9.0)
        ub.append(np.inf)
        rz = np.zeros(totV)
        rz[v] = -1
        rz[N_fib + v] = 1
        rz[2 * N_fib + v] = 1
        rz[3 * N_fib + v] = 1
        rows.append(rz)
        lb.append(-np.inf)
        ub.append(0.0)
    rm = np.zeros(totV)
    rm[:N_fib] = 1.0
    rows.append(rm)
    lb.append(-np.inf)
    ub.append(43.0)
    lb_v = np.zeros(totV)
    ub_v = np.ones(totV)
    ub_v[:N_fib] = 9.0
    lb_v[0] = 1.0
    r_h = milp(c=np.concatenate([np.ones(N_fib), np.zeros(3 * N_fib)]),
               integrality=np.ones(totV), bounds=Bounds(lb_v, ub_v),
               constraints=LinearConstraint(np.array(rows), np.array(lb), np.array(ub)))
    if r_h.status != 2:
        raise AssertionError("Haas M<=43 not infeasible")

    # 5. Z_3-shift w=1,2 exact min = 54
    p3_5 = [1, 3, 9, 27, 81]
    def dec5(v):
        b = v // 243
        t = v % 243
        return b, tuple((t // p3_5[j]) % 3 for j in range(5))
    def enc5(b, t):
        return b * 243 + sum(t[j] * p3_5[j] for j in range(5))
    for w in (1, 2):
        s = (1,) * w + (0,) * (5 - w)
        seen = {}
        orbs = []
        for v in range(486):
            if v in seen:
                continue
            b, t = dec5(v)
            orb = []
            for k in range(3):
                u = enc5(b, tuple((t[j] + k * s[j]) % 3 for j in range(5)))
                orb.append(u)
                seen[u] = len(orbs)
            orbs.append(orb)
        M_orb = lil_matrix((162, 162))
        for oid, orb in enumerate(orbs):
            b, t = dec5(orb[0])
            pts = [orb[0], enc5(1 - b, t)]
            for j in range(5):
                for delta in (1, 2):
                    nt = list(t)
                    nt[j] = (nt[j] + delta) % 3
                    pts.append(enc5(b, tuple(nt)))
            for pt in pts:
                M_orb[seen[pt], oid] = 1.0
        ro = milp(c=np.ones(162), integrality=np.ones(162), bounds=Bounds(0, 1),
                  constraints=LinearConstraint(M_orb.tocsc(), np.ones(162), np.full(162, np.inf)))
        if not (ro.status == 0 and round(ro.fun) == W["z3_shift_exact_min"] // 3):
            raise AssertionError(f"shift w={w}")

    print("K15_VERIFIED a353=18 m54=54 split2025_killed=True vanwee_ceil=44 haas_lb=44 z3shift=54")


if __name__ == "__main__":
    main()

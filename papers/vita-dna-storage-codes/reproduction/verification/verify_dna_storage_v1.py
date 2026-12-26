#!/usr/bin/env python3
"""Independent verifier for VITA_DNA_STORAGE_CODES (arXiv:2501.03833v2 Remark 7)."""
import json, pathlib, time
from itertools import product
import z3

ROOT = pathlib.Path(__file__).resolve().parent.parent


def ds11_ball_int(x, q):
    n = len(x)
    pows = [q ** k for k in range(n - 2, -1, -1)]
    ball = set()
    for j in range(n):
        sub = x[:j] + x[j + 1:]
        base = sum(sub[p] * pows[p] for p in range(n - 1))
        ball.add(base)
        for p in range(n - 1):
            orig = sub[p]
            b0 = base - orig * pows[p]
            for c in range(q):
                if c != orig:
                    ball.add(b0 + c * pows[p])
    return ball


def del1_ball_int(x, q):
    n = len(x)
    pows = [q ** k for k in range(n - 2, -1, -1)]
    return {sum((x[k] if k < j else x[k + 1]) * pows[p] for p, k in enumerate(range(n - 1))) for j in range(n)}


def ex_sym_max(n, q):
    seqs = list(product(range(q), repeat=n))
    cands_x = []
    for x in seqs:
        nxt = 0
        ok = True
        for v in x:
            if v > nxt:
                ok = False; break
            if v == nxt:
                nxt += 1
        if ok:
            cands_x.append(x)
    d1 = [del1_ball_int(x, q) for x in seqs]
    balls = [ds11_ball_int(x, q) for x in seqs]
    idx = {x: i for i, x in enumerate(seqs)}
    best = 0
    for xi in cands_x:
        i = idx[xi]
        di, bi = d1[i], balls[i]
        for j, xj in enumerate(seqs):
            if sum(1 for a, b in zip(xi, xj) if a != b) < 3:
                continue
            if not di.isdisjoint(d1[j]):
                continue
            inter = len(bi & balls[j])
            if inter > best:
                best = inter
    return best


def verify_z3_wildcard_bounds(n, q=10):
    # Check both (a) 4 distinct wildcard lines UNSAT, (b) 3 disjoint wildcard lines UNSAT
    for k_lines, require_disjoint in [(4, False), (3, True)]:
        s = z3.Solver()
        x = [z3.Int(f"x_{i}") for i in range(n)]
        y = [z3.Int(f"y_{i}") for i in range(n)]
        for i in range(n):
            s.add(x[i] >= 0, x[i] < q, y[i] >= 0, y[i] < q)
        s.add(z3.Sum([z3.If(x[i] != y[i], 1, 0) for i in range(n)]) >= 3)
        for j in range(n):
            sx = [x[k] for k in range(n) if k != j]
            for jp in range(n):
                sy = [y[k] for k in range(n) if k != jp]
                s.add(z3.Or([sx[p] != sy[p] for p in range(n - 1)]))
        js = [z3.Int(f"j_{r}") for r in range(k_lines)]
        jps = [z3.Int(f"jp_{r}") for r in range(k_lines)]
        poss = [z3.Int(f"pos_{r}") for r in range(k_lines)]
        W = [[z3.Int(f"W_{r}_{p}") for p in range(n - 1)] for r in range(k_lines)]
        for r in range(k_lines):
            s.add(js[r] >= 0, js[r] < n, jps[r] >= 0, jps[r] < n, poss[r] >= 0, poss[r] < n - 1)
            for p in range(n - 1):
                vx = z3.Int(f"vx_{r}_{p}")
                vy = z3.Int(f"vy_{r}_{p}")
                for jj in range(n):
                    s.add(z3.Implies(js[r] == jj, vx == (x[p] if p < jj else x[p + 1])))
                    s.add(z3.Implies(jps[r] == jj, vy == (y[p] if p < jj else y[p + 1])))
                s.add(z3.Implies(poss[r] == p, z3.And(vx != vy, W[r][p] == -1)))
                s.add(z3.Implies(poss[r] != p, z3.And(vx == vy, W[r][p] == vx)))
        for r1 in range(k_lines):
            for r2 in range(r1 + 1, k_lines):
                if require_disjoint:
                    s.add(z3.Or([z3.And(W[r1][p] >= 0, W[r2][p] >= 0, W[r1][p] != W[r2][p]) for p in range(n - 1)]))
                else:
                    s.add(z3.Or([W[r1][p] != W[r2][p] for p in range(n - 1)]))
        assert s.check() == z3.unsat


def main():
    t0 = time.time()
    wit = json.loads((ROOT / "witnesses/dna_storage_ds11_witnesses.json").read_text(encoding="utf-8"))

    # 1. Exhaustive small-n verification
    for n, exp in [(4, 6), (5, 9), (6, 10), (7, 12), (8, 13), (9, 14), (10, 15)]:
        assert ex_sym_max(n, 2) == exp
    for n, exp in [(4, 10), (5, 13), (6, 16), (7, 18)]:
        assert ex_sym_max(n, 3) == exp
    for n, exp in [(4, 13), (5, 16), (6, 18)]:
        assert ex_sym_max(n, 4) == exp

    # 2. Universal 3q+9 padded constructions
    x2_core = tuple(wit["extremal_families"]["q2_core_len10"]["x"])
    y2_core = tuple(wit["extremal_families"]["q2_core_len10"]["y"])
    for pad in [0, 1, 3]:
        u = (0,) * pad
        v = (1,) * pad
        xa, ya = u + x2_core + v, u + y2_core + v
        assert sum(a != b for a, b in zip(xa, ya)) == 5
        assert del1_ball_int(xa, 2).isdisjoint(del1_ball_int(ya, 2))
        assert len(ds11_ball_int(xa, 2) & ds11_ball_int(ya, 2)) == 15

    x3_core = tuple(wit["extremal_families"]["q_ge_3_core_len8"]["x"])
    y3_core = tuple(wit["extremal_families"]["q_ge_3_core_len8"]["y"])
    for q in [3, 4, 5, 6, 7, 8]:
        for pad in [0, 1, 2, 4]:
            u = (0,) * pad
            v = (1,) * pad
            xa, ya = u + x3_core + v, u + y3_core + v
            assert sum(a != b for a, b in zip(xa, ya)) == 5
            assert del1_ball_int(xa, q).isdisjoint(del1_ball_int(ya, q))
            assert len(ds11_ball_int(xa, q) & ds11_ball_int(ya, q)) == 3 * q + 9

    # 3. Z3 independent confirmation of wildcard collapse bounds at q=10
    for n in [6, 7, 8]:
        verify_z3_wildcard_bounds(n, q=10)

    dt = time.time() - t0
    print(f"VITA_DNA_STORAGE_PASS q2_n10=15 q3_n7=18 q4_n6=18 fam_q3_8=exact_3q9 z3_n6_8=unsat dt={dt:.2f}s")


if __name__ == "__main__":
    main()

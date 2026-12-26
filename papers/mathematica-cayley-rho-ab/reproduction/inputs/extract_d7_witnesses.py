import argparse
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from itertools import product

def make_J(offset):
    a,b,c,d,s = range(offset, offset+5)
    return [(a,b),(a,c),(a,d),(b,c),(b,d),(c,s),(d,s)], s

def make_Bp():
    e1, s1 = make_J(1); e2, s2 = make_J(6)
    return 13, e1 + e2 + [(0, s1), (0, s2), (0, 11), (11, 12)], "Bp"

def make_H():
    e1, s1 = make_J(1); e2, s2 = make_J(6); e3, s3 = make_J(11)
    return 16, e1 + e2 + e3 + [(0, s1), (0, s2), (0, s3)], "H"

def solve_witness(n, edges, kind, dims, d_max):
    elems = list(product(*[range(d) for d in dims]))
    N = len(elems)
    idx = {e: i for i, e in enumerate(elems)}
    neg = [idx[tuple((-elems[i][k]) % dims[k] for k in range(len(dims)))] for i in range(N)]
    sub = [[idx[tuple((elems[i][k] - elems[j][k]) % dims[k] for k in range(len(dims)))] for j in range(N)] for i in range(N)]
    eset = {tuple(sorted(e)) for e in edges}
    reps = {}; rep_list = []
    for g in range(1, N):
        ng = neg[g]; c = min(g, ng)
        if c not in reps:
            reps[c] = len(rep_list)
            rep_list.append((c, 1 if c == ng else 2))
        reps[g] = reps[c]
    R = len(rep_list)
    def xv(v, g): return (v - 1) * (N - 1) + g
    ybase = (n - 1) * (N - 1)
    def yv(r): return ybase + r + 1
    nvars = ybase + R
    clauses = []
    for v in range(1, n):
        clauses.append([xv(v, g) for g in range(1, N)])
        for g1 in range(1, N):
            for g2 in range(g1 + 1, N): clauses.append([-xv(v, g1), -xv(v, g2)])
    for g in range(1, N):
        for v1 in range(1, n):
            for v2 in range(v1 + 1, n): clauses.append([-xv(v1, g), -xv(v2, g)])
    sym_pairs = [(1, 2), (3, 4), (6, 7), (8, 9)]
    if kind == "Bp": sym_pairs.append((5, 10))
    elif kind == "H": sym_pairs.extend([(11, 12), (13, 14), (5, 10), (10, 15)])
    for u, v in sym_pairs:
        for g in range(1, N):
            for h in range(1, g + 1): clauses.append([-xv(u, g), -xv(v, h)])
    for u in range(n):
        for v in range(u + 1, n):
            is_edge = (u, v) in eset
            if u == 0:
                for g in range(1, N):
                    r = reps[g]; clauses.append([-xv(v, g), yv(r) if is_edge else -yv(r)])
            else:
                for g in range(1, N):
                    for h in range(1, N):
                        if g == h: continue
                        r = reps[sub[h][g]]
                        clauses.append([-xv(u, g), -xv(v, h), yv(r) if is_edge else -yv(r)])
    dp = {}
    def get_s(i, w):
        if (i, w) not in dp:
            nonlocal nvars; nvars += 1; dp[(i, w)] = nvars
        return dp[(i, w)]
    for i in range(R):
        w_r = rep_list[i][1]; yr = yv(i)
        for w in range(1, d_max + 2):
            cur = get_s(i, w)
            if i == 0:
                if w <= w_r: clauses.append([-yr, cur])
            else:
                prev = get_s(i - 1, w); clauses.append([-prev, cur])
                if w <= w_r: clauses.append([-yr, cur])
                else: clauses.append([-yr, -get_s(i - 1, w - w_r), cur])
    clauses.append([-get_s(R - 1, d_max + 1)])
    with TemporaryDirectory(prefix="cayley-witness-") as work:
        formula = Path(work) / "witness.cnf"
        with formula.open("w") as f:
            f.write(f"p cnf {nvars} {len(clauses)}\n")
            for clause in clauses:
                f.write(" ".join(map(str, clause)) + " 0\n")
        p = subprocess.run(["kissat", "--plain", str(formula)], capture_output=True, text=True)
        if p.returncode != 10:
            raise RuntimeError(f"Kissat did not produce a witness for {kind}")
    vals = set(int(t) for l in p.stdout.splitlines() if l.startswith("v ") for t in l.split()[1:] if int(t) > 0)
    labels = [list(elems[0])]
    for v in range(1, n):
        g = [gg for gg in range(1, N) if xv(v, gg) in vals][0]
        labels.append(list(elems[g]))
    S = []
    for r_idx, (c, w) in enumerate(rep_list):
        if yv(r_idx) in vals:
            S.append(list(elems[c]))
            if w == 2: S.append(list(elems[neg[c]]))
    return {"dims": list(dims), "degree": len(S), "S": sorted(S), "labels": labels, "edges": edges}

def main():
    parser = argparse.ArgumentParser(description="Search for the two degree-seven witnesses")
    parser.add_argument("output", type=Path, help="Write the generated witnesses to this new file")
    args = parser.parse_args()
    n_b, e_b, k_b = make_Bp()
    b = solve_witness(n_b, e_b, k_b, (2, 16), 7)
    n_h, e_h, k_h = make_H()
    h = solve_witness(n_h, e_h, k_h, (42,), 7)
    with args.output.open("x") as f:
        json.dump({"Bp": b, "H": h}, f, indent=2)


if __name__ == "__main__":
    main()

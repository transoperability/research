#!/usr/bin/env python3
"""Independent check of the case analysis behind Theorem (3,3,4,5): five questions are not 3-separating.
Pure Python, no dependencies. Prints counts; with --tex writes the appendix tables.
Pegs: 1,2 have 3 colours; peg 3 = row (4); peg 4 = column (5)."""
import itertools, sys
R, C, K = 4, 5, 3
cells = [(r, c) for r in range(R) for c in range(C)]

def resolves2(P):
    seen = set()
    for (r, c) in cells:
        a = tuple((pr == r) + (pc == c) for (pr, pc) in P)
        if a in seen: return False
        seen.add(a)
    return True

def shape(P):
    rows = {p[0] for p in P}; cols = {p[1] for p in P}
    er, ec = R - len(rows), C - len(cols)
    if er == 0 and ec == 1: return "I-col"
    if er == 1 and ec == 0: return "I-row"
    if er == 1 and ec == 1:
        mx = max(sum(1 for p in P if p[0] == r) for r in rows)
        return "II-star" if mx == 3 else "II-path"
    return "other"

# 1. count resolving 5-sets of K4 x K5 and their shapes
cnt = {}
for P in itertools.combinations(cells, 5):
    if resolves2(P):
        s = shape(P); cnt[s] = cnt.get(s, 0) + 1
print("resolving 5-sets of K4xK5:", sum(cnt.values()), dict(sorted(cnt.items())))

REP = {  # points A..E
 "I-col":   [(0,0),(1,1),(1,2),(2,3),(3,3)],
 "I-row":   [(0,0),(1,1),(1,2),(2,3),(2,4)],
 "II-path": [(0,0),(0,1),(1,2),(1,3),(2,3)],
 "II-star": [(0,0),(1,0),(2,1),(2,2),(2,3)],
}
for n, P in REP.items():
    if not (resolves2(P) and shape(P) == n):
        raise RuntimeError("verification check failed")

def stabiliser(P):
    S = set(P); out = set()
    for pr in itertools.permutations(range(R)):
        for pc in itertools.permutations(range(C)):
            img = [(pr[r], pc[c]) for (r, c) in P]
            if set(img) == S:
                out.add(tuple(P.index(x) for x in img))
    return out, sum(1 for pr in itertools.permutations(range(R)) for pc in itertools.permutations(range(C))
                    if {(pr[r], pc[c]) for (r, c) in P} == S)

def partitions(n, maxk):
    def rec(i, lab, k):
        if i == n: yield tuple(lab); return
        for x in range(min(k + 1, maxk)):
            yield from rec(i + 1, lab + [x], max(k, x + 1))
    yield from rec(0, [], 0)

def canon(lab):
    m = {}; out = []
    for x in lab:
        if x not in m: m[x] = len(m)
        out.append(m[x])
    return tuple(out)

secrets3 = [(x, r, c) for x in range(K) for r in range(R) for c in range(C)]
def bad_pairs3(P, lab):
    d = {}
    for (x, r, c) in secrets3:
        a = tuple((lab[j] == x) + (P[j][0] == r) + (P[j][1] == c) for j in range(5))
        d.setdefault(a, []).append((x, r, c))
    out = []
    for g in d.values():
        for u, v in itertools.combinations(g, 2): out.append((u, v))
    return out

def pname(lab):
    cl = {}
    for j, x in enumerate(lab): cl.setdefault(x, []).append("ABCDE"[j])
    return "|".join("".join(v) for v in sorted(cl.values()))

TABLE = {}; SURV = {}
for n, P in REP.items():
    stab, order = stabiliser(P)
    allp = list(partitions(5, 3))
    if not (len(allp) == 41):
        raise RuntimeError("verification check failed")
    seen = set(); rows = []; surv = []
    for lab in allp:
        bp = bad_pairs3(P, lab)
        if not bp: surv.append(lab)
        if lab in seen: continue
        orb = {canon(tuple(lab[g[j]] for j in range(5))) for g in stab} | {canon(tuple(lab[g.index(j)] for j in range(5))) for g in stab}
        seen |= orb
        rows.append((lab, len(orb), bp))
    TABLE[n] = rows; SURV[n] = surv
    print(f"{n}: orbit size {2880//order} (stabiliser {order}); partitions 41 in {len(rows)} classes; "
          f"surviving partitions: {[pname(l) for l in surv]}")
    if not (sum(r[1] for r in rows) == 41):
        raise RuntimeError("verification check failed")
if not ({name: {pname(lab) for lab in labels} for name, labels in SURV.items()} == { "I-col": {"AB|CDE", "AC|BDE"}, "I-row": set(), "II-path": {"AC|BE|D", "AE|BC|D"}, "II-star": set(), }):
    raise RuntimeError("verification check failed")

# 3. seam: full problem, both pegs coloured by surviving partitions
secrets4 = [(x, y, r, c) for x in range(K) for y in range(K) for r in range(R) for c in range(C)]
def bad_pairs4(P, l1, l2):
    d = {}
    for (x, y, r, c) in secrets4:
        a = tuple((l1[j] == x) + (l2[j] == y) + (P[j][0] == r) + (P[j][1] == c) for j in range(5))
        d.setdefault(a, []).append((x, y, r, c))
    out = []
    for g in d.values():
        for u, v in itertools.combinations(g, 2):
            sup = tuple(i + 1 for i in range(4) if u[i] != v[i]); out.append((sup, u, v))
    return out
def namings(lab):
    k = max(lab) + 1
    for perm in itertools.permutations(range(K), k):
        yield tuple(perm[x] for x in lab)
SEAM = []
for n in ("I-col", "II-path"):
    P = REP[n]
    for p1 in SURV[n]:
        for p2 in SURV[n]:
            res = set()
            for l1 in namings(p1):
                for l2 in namings(p2):
                    bp = bad_pairs4(P, l1, l2)
                    by = {}
                    for sup, u, v in bp: by[sup] = by.get(sup, 0) + 1
                    res.add(tuple(sorted(by.items())))
            SEAM.append((n, pname(p1), pname(p2), res))
            print("seam", n, pname(p1), pname(p2), res)
            for r in res:
                if not (any(len(s) <= 3 for s, _ in r)):
                    raise RuntimeError("verification check failed")
# Positive control for partial separation: five questions on K3 x K3 x K3 x K6.
partial_queries = [(0,0,0,0), (0,1,1,1), (1,0,1,2), (1,2,2,3), (2,1,2,4)]
partial_secrets = list(itertools.product(range(3), range(3), range(3), range(6)))
def partial_score(secret):
    return tuple(sum(a == b for a, b in zip(question, secret)) for question in partial_queries)

for left, right in itertools.combinations(partial_secrets, 2):
    if sum(a != b for a, b in zip(left, right)) <= 3:
        if not (partial_score(left) != partial_score(right)):
            raise RuntimeError("verification check failed")
print("(3,3,3,6): five-question 3-separating witness verified")
print("ALL CHECKS PASSED")

# 4. appendix tables (LaTeX): one witness pair per dead partition class
def witness(P, lab):
    bp = bad_pairs3(P, lab)
    u, v = min(bp, key=lambda p: (sum(a != b for a, b in zip(*p)), p))
    ans = "".join(str((lab[j] == u[0]) + (P[j][0] == u[1]) + (P[j][1] == u[2])) for j in range(5))
    ans2 = "".join(str((lab[j] == v[0]) + (P[j][0] == v[1]) + (P[j][1] == v[2])) for j in range(5))
    if not (ans == ans2 and u != v):
        raise RuntimeError("verification check failed")
    f = lambda t: "(%d,%d,%d)" % (t[0] + 1, t[1] + 1, t[2] + 1)
    return f(u), f(v), ans
if "--tex" in sys.argv:
    out = []
    for n in ("I-row", "II-star", "I-col", "II-path"):
        rows = TABLE[n]
        out.append("%% shape %s: %d classes of partitions, %d dead" % (n, len(rows), sum(1 for r in rows if r[2])))
        out.append("\\multicolumn{5}{@{}l}{\\emph{Shape %s}, points $%s$}\\\\" % (
            n, ",\\ ".join("%s=(%d,%d)" % ("ABCDE"[j], p[0] + 1, p[1] + 1) for j, p in enumerate(REP[n]))))
        for lab, osz, bp in rows:
            if not bp:
                out.append("$%s$ & %d & \\multicolumn{3}{l}{survives}\\\\" % (pname(lab).replace("|", "\\,|\\,"), osz)); continue
            u, v, ans = witness(REP[n], lab)
            out.append("$%s$ & %d & $%s$ & $%s$ & %s\\\\" % (pname(lab).replace("|", "\\,|\\,"), osz, u, v, ans))
        out.append("\\addlinespace")
    open("table_3345.tex", "w").write("\n".join(out) + "\n")
    print("wrote table_3345.tex,", sum(len(TABLE[n]) for n in TABLE), "rows")

"""registration re-check (2026-12-09), written independently of independent/independent code: semantics of an AF given as JSON {"n", "attacks"}.
Prints conflict-free/admissible/stable/semi-stable/stage/preferred counts by brute force over all 2^n subsets, compactness and Lean mask agreement."""
import json, sys
W = json.load(open(sys.argv[1])); n = W["n"]
att = [[False] * n for _ in range(n)]
for a, b in W["attacks"]:
    att[a][b] = True
out = [sum(1 << v for v in range(n) if att[u][v]) for u in range(n)]
inc = [sum(1 << u for u in range(n) if att[u][v]) for v in range(n)]
FULL = (1 << n) - 1
def plus(m):
    r = 0
    for u in range(n):
        if m >> u & 1: r |= out[u]
    return r
cf, adm = [], []
for m in range(1 << n):
    p = plus(m)
    if m & p: continue
    cf.append(m)
    if all(not (m >> u & 1) or (inc[u] & ~p) == 0 for u in range(n)):
        adm.append(m)
rng = lambda m: m | plus(m)
stb = [m for m in cf if rng(m) == FULL]
def maximal_range(cands):
    return [m for m in cands if not any(rng(m) & rng(x) == rng(m) and rng(x) != rng(m) for x in cands)]
sem = maximal_range(adm); stg = maximal_range(cf)
prf = [m for m in adm if not any(m & x == m and x != m for x in adm)]
cover = 0
for m in sem: cover |= m
fmt = lambda L: sorted(sorted(i for i in range(n) if m >> i & 1) for m in L)
print("n", n, "attacks", len(W["attacks"]), "self_attacks", sum(att[i][i] for i in range(n)), "unattacked", sum(inc[v] == 0 for v in range(n)))
print("cf", len(cf), "adm", len(adm), "stb", len(stb), "sem", len(sem), "stg", len(stg), "prf", len(prf))
print("sem_ext", fmt(sem))
print("stb_ext", fmt(stb))
print("stb_eq_sem", sorted(stb) == sorted(sem), "stg_eq_sem", sorted(stg) == sorted(sem))
print("sem_compact", cover == FULL, "sem_eq_prf", sorted(sem) == sorted(prf), "sem_eq_stg", sorted(sem) == sorted(stg))
if len(sys.argv) > 2:
    lean = [int(x) for x in sys.argv[2].split(",")]
    print("lean_attMask12_match", lean == out)

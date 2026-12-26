"""Exact full-memory optimum b(p,2) of black-peg Mastermind with 2 colours .
Secret and questions are binary strings of length p; the answer is the number of agreeing positions; the game ends
when the question equals the secret (that question counts). solvable(S,k): can the consistent set S be finished
within k more questions?  b(p,2) = min k with solvable(all, k).
Exactness:
  * every question q in {0,1}^p is tried (up to the symmetry rule below), nothing heuristic decides the answer;
  * bound: one question splits S into at most p+1 answer classes, and the class 'answer p' is {q} or empty, so
    |S| <= (p+1)^(k-1) is necessary;
  * memo on canonical forms of S under the hyperoctahedral group (position permutations and per-position
    bit flips), computed with nauty on a graph: secret vertices, literal vertices (i,0),(i,1), literal pairs joined;
  * two questions whose answer partitions have the same multiset of canonical child forms (with the 'win' class
    marked) are equivalent; only one is searched.
Usage: bfull.py p k   -> SOLVABLE / IMPOSSIBLE"""
import sys, time, itertools
from pynauty import Graph, certificate
p, K = int(sys.argv[1]), int(sys.argv[2])
N = 1 << p
pc = [bin(x).count("1") for x in range(N)]
def ans(q, s): return p - pc[q ^ s]
def canon(S):
    S = list(S); m = len(S)
    # vertices: 0..2p-1 literals (2i = bit i is 0, 2i+1 = bit i is 1), then secrets
    adj = {v: [] for v in range(2 * p + m)}
    for i in range(p): adj[2 * i].append(2 * i + 1)
    for j, s in enumerate(S):
        for i in range(p): adj[2 * p + j].append(2 * i + ((s >> i) & 1))
    col = [set(range(2 * p))] + ([set(range(2 * p, 2 * p + m))] if m else [])
    return certificate(Graph(2 * p + m, directed=False, adjacency_dict=adj, vertex_coloring=col))
memo = {}; stats = [0, 0]
def solvable(S, k):
    m = len(S)
    if m == 0: return True
    if m == 1: return k >= 1
    if k <= 1: return False
    if m > (p + 1) ** (k - 1): return False
    key = (canon(S), k)
    if key in memo: stats[1] += 1; return memo[key]
    stats[0] += 1
    seen = set(); ok = False
    cands = []
    for q in range(N):
        parts = {}
        for s in S: parts.setdefault(ans(q, s), []).append(s)
        if len(parts) == 1 and q not in parts.get(p, []): continue       # no information and not a guess
        if max(len(v) for a, v in parts.items() if a != p) > (p + 1) ** (k - 2) if any(a != p for a in parts) else False: continue
        cands.append((max((len(v) for a, v in parts.items() if a != p), default=0), q, parts))
    cands.sort(key=lambda x: x[0])
    for _, q, parts in cands:
        sig = tuple(sorted((a == p, canon(v)) for a, v in parts.items()))
        if sig in seen: continue
        seen.add(sig)
        if all(a == p or solvable(v, k - 1) for a, v in sorted(parts.items(), key=lambda kv: -len(kv[1]))):
            ok = True; break
    memo[key] = ok
    return ok
t0 = time.time()
r = solvable(list(range(N)), K)
print(f"p={p} k={K}: {'SOLVABLE' if r else 'IMPOSSIBLE'}  (states expanded {stats[0]}, memo hits {stats[1]}, {time.time()-t0:.1f}s)")

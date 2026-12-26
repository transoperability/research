"""Does size-one memory (PAIR: next = g(q,a)) attain the full-history EXPECTED optimum for
black-white Mastermind with 2 pegs and n colours?  Full optimum checked against Chen-Lin / Peczarski formula (1),
arXiv:1808.03849.  Adapted from check_646_647.py (uniform weights, P=2, C=n from argv)."""
import itertools, sys, functools, json
P, C = 2, int(sys.argv[1])
codes = list(itertools.product(range(C), repeat=P)); N = len(codes)
wt = [1] * N
def fb(q, s):
    x, y = codes[q], codes[s]
    b = sum(a == c for a, c in zip(x, y))
    m = sum(min(x.count(k), y.count(k)) for k in range(C))
    return (b, m - b)
FB = [[fb(q, s) for s in range(N)] for q in range(N)]
WIN = (P, 0)
def split(S, q):
    parts = {}
    for s in S: parts.setdefault(FB[q][s], []).append(s)
    return parts
@functools.lru_cache(None)
def opt(S):
    """S: frozenset of candidates, all of which still pay for the next question"""
    if len(S) == 1: return wt[next(iter(S))]
    best = None
    for q in range(N):
        parts = split(S, q)
        if len(parts) == 1 and q not in S: continue
        cost = sum(wt[s] for s in S) + sum(opt(frozenset(v)) for a, v in parts.items() if a != WIN)
        if best is None or cost < best: best = cost
    return best
def qcost(S, q):
    parts = split(S, q)
    if len(parts) == 1 and q not in S: return None
    return sum(wt[s] for s in S) + sum(opt(frozenset(v)) for a, v in parts.items() if a != WIN)
ALL = frozenset(range(N))
full = opt(ALL)
firsts = [q for q in range(N) if qcost(ALL, q) == full]
n=C; F=(8*n**3+51*n**2-74*n+48) if n%2==0 else (8*n**3+51*n**2-80*n+69)
print(f"n={n} formula total = {F/24} ; FULL optimum = {full}; match={F==24*full}; optimal first questions: {len(firsts)}: {[''.join(map(str, codes[q])) for q in firsts]}")

class Fail(Exception): pass
def search(model, slack0):
    """Is there a policy in `model` with total <= full + slack0? Returns the table or None."""
    sys.setrecursionlimit(100000)
    for first in range(N):
        if qcost(ALL, first) is None or qcost(ALL, first) > full + slack0: continue
        table = {}; slack = [slack0 - (qcost(ALL, first) - full)]
        # nodes are processed as a worklist (depth-first); each node = (S, t, q_prev, a_prev, z)
        def key(t, q, a, z):
            return {"CLOCK": (t, q, a), "PAIR": (q, a), "BIT": (z, q, a)}[model]
        def solve(stack):
            if not stack: return True
            S, t, qp, ap, z = stack[-1]; rest = stack[:-1]
            k = key(t, qp, ap, z)
            if k in table: choices = [table[k]]
            else:
                choices = sorted((c, q) for q in range(N) for c in [qcost(S, q)] if c is not None and c - opt(S) <= slack[0])
                choices = [q for c, q in choices]
            for q in choices:
                c = qcost(S, q)
                if c is None: continue
                extra = c - opt(S)
                if extra > slack[0]: continue
                new = k not in table
                if new: table[k] = q
                slack[0] -= extra
                kids = [(frozenset(v), t + 1, q, a, z) for a, v in split(S, q).items() if a != WIN]
                if solve(rest + kids): return True
                slack[0] += extra
                if new: del table[k]
            return False
        kids = []
        for a, v in split(ALL, first).items():
            if a == WIN: continue
            z = int(a == (0, 2))
            kids.append((frozenset(v), 1, first, a, z))
        if solve(kids): return first, dict(table)
    return None
def replay(model, first, table):
    tot = 0
    for s in range(N):
        q, t, z, a1 = first, 1, None, None
        while q != s:
            a = FB[q][s]
            if z is None: z = int(a == (0, 2))
            k = {"CLOCK": (t, q, a), "PAIR": (q, a), "BIT": (z, q, a)}[model]
            q = table[k]; t += 1
        tot += wt[s] * t
    return tot
import time
t0=time.time()
r0 = search("PAIR", 0)
if r0:
    print(f"PAIR: reaches {full} (first {''.join(map(str, codes[r0[0]]))}); replay total = {replay('PAIR', *r0)}; keys={len(r0[1])}; {time.time()-t0:.1f}s", flush=True)
    json.dump({"p":2,"n":C,"first":list(codes[r0[0]]),"total":full,"table":[[list(codes[k[0]]),list(k[1]),list(codes[v])] for k,v in sorted(r0[1].items())]},open(f"strategy_size1_avg_2_{C}.json","w"))
else:
    print(f"PAIR: NO policy reaches {full} (exhaustive over optimal choices); {time.time()-t0:.1f}s", flush=True)

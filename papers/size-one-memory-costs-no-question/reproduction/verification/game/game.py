"""independent game.py — exact full-memory minimax vs size-one-memory SAT for Mastermind-family games.
usage: game.py <rep|ab> <b|bw> p c     (rep = colours may repeat, ab = all colours distinct; questions = codes)"""
import itertools, sys, functools, time
from collections import Counter
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
fam, kind, p, c = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
codes = list(itertools.product(range(c), repeat=p)) if fam == 'rep' else list(itertools.permutations(range(c), p))
n = len(codes)
def fb(x, y):
    bl = sum(a == b for a, b in zip(x, y))
    if kind == 'b': return (bl,)
    cx, cy = Counter(x), Counter(y); return (bl, sum(min(cx[k], cy[k]) for k in cx) - bl)
F = [[fb(codes[i], codes[j]) for j in range(n)] for i in range(n)]
WIN = (p,) if kind == 'b' else (p, 0)
ans = sorted({F[i][j] for i in range(n) for j in range(n)} - {WIN}); aid = {a: i for i, a in enumerate(ans)}
@functools.lru_cache(maxsize=None)
def full(S):
    if len(S) == 1: return 1
    best = 99
    for q in range(n):
        parts = {}
        for s in S: parts.setdefault(F[q][s], []).append(s)
        if len(parts) == 1 and q not in S: continue
        w = 0
        for a, part in parts.items():
            if a == WIN: continue
            w = max(w, full(frozenset(part)))
            if 1 + w >= best: break
        best = min(best, 1 + w)
    return best
A = len(ans)
def cap(k): return 0 if k <= 0 else 1 + A * cap(k - 1)
@functools.lru_cache(maxsize=None)
def feas(S, k):  # can full memory finish every secret of S within k questions?
    if len(S) > cap(k): return False
    if len(S) == 1: return k >= 1
    cands = []
    for q in range(n):
        parts = {}
        for s in S: parts.setdefault(F[q][s], []).append(s)
        if len(parts) == 1 and q not in S: continue
        cands.append((max(len(v) for a, v in parts.items() if a != WIN) if any(a != WIN for a in parts) else 0, q, parts))
    cands.sort(key=lambda z: z[0])
    for _, q, parts in cands:
        if all(feas(frozenset(v), k - 1) for a, v in parts.items() if a != WIN): return True
    return False
SIM = None
t0 = time.time(); opt = 1
while not feas(frozenset(range(n)), opt): opt += 1
print("full", opt, f"{time.time()-t0:.1f}s", flush=True)
def one(k, first=0):
    v = [0]
    def new(): v[0] += 1; return v[0]
    G = [[[new() for _ in range(n)] for _ in ans] for _ in range(n)]
    cl = []
    for q in range(n):
        for ai in range(len(ans)):
            cl.append(G[q][ai])
            enc = CardEnc.atmost(lits=G[q][ai], bound=1, top_id=v[0], encoding=EncType.seqcounter); v[0] = max(v[0], enc.nv); cl.extend(enc.clauses)
    for s in range(n):
        Y = [[new() for _ in range(n)] for _ in range(k)]
        cl.append([Y[0][first]])
        for t in range(k - 1):
            for q in range(n):
                if q == s: continue
                g = G[q][aid[F[q][s]]]
                for q2 in range(n): cl.append([-Y[t][q], -g[q2], Y[t + 1][q2]])
        for t in range(k):  # at most one question per step (sequential counter)
            enc = CardEnc.atmost(lits=Y[t], bound=1, top_id=v[0], encoding=EncType.seqcounter); v[0] = max(v[0], enc.nv); cl.extend(enc.clauses)
        cl.append([Y[t][s] for t in range(k)])
    S = Cadical153(bootstrap_with=cl); r = S.solve()
    if r:  # independent check: read the table g and play every secret, recomputing feedback from scratch
        m = set(l for l in S.get_model() if l > 0)
        g = {(q, ai): [q2 for q2 in range(n) if G[q][ai][q2] in m][0] for q in range(n) for ai in range(len(ans))}
        worst = 0
        for s_ in range(n):
            q, steps = first, 1
            while q != s_ and steps <= k:
                q = g[(q, aid[fb(codes[q], codes[s_])])]; steps += 1
            worst = max(worst, steps if q == s_ else 99)
        global SIM; SIM = worst
    S.delete(); return r
lo = (one(opt - 1) if opt > 1 else False) if '--nolow' not in sys.argv else None
r = one(opt); gap = 0
while not r: gap += 1; r = one(opt + gap)
print(f'SIMULATED worst={SIM} | {fam} {kind} p={p} c={c} codes={n} answers={len(ans)} full={opt} size1={opt + gap} GAP={gap} size1@full-1={"skip" if lo is None else ("SAT" if lo else "UNSAT")} t={time.time()-t0:.1f}s', flush=True)

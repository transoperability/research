"""independent cegar — is S_k = sem(F) for some compact AF F on Args(S_k)?  SAT (pysat, CaDiCaL) + counterexample-guided clauses."""
import sys, time, itertools, numpy as np
from pysat.solvers import Cadical153
t0 = time.time()
import json as _j
if sys.argv[1] == 'file':  # positive-control mode: {"n":..,"S":[bitmasks]}
    _d = _j.load(open(sys.argv[2])); LIMIT = float(sys.argv[3]); k = 'file'
    names = [str(q) for q in range(_d['n'])]; n = _d['n']; S = sorted(set(_d['S']))
else:
  k = int(sys.argv[1]); LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 else 50
  names = [f'{c}{i}' for c in 'vwxyrst' for i in range(1, k + 1)]; ix = {s: q for q, s in enumerate(names)}; n = len(names)
  S = set()
  for i in range(1, k + 1):
      for j in range(1, k + 1):
          for e in ((f'v{i}', f'y{j}', f'r{i}', f's{j}'), (f'w{i}', f'x{j}', f't{i}', f's{j}'), (f'v{i}', f'w{j}', f'r{i}', f't{j}')):
              S.add(sum(1 << ix[a] for a in e))
  S = sorted(S)
co = {(a, b) for E in S for a in range(n) for b in range(n) if E >> a & 1 and E >> b & 1}
top = [0]
def new(): top[0] += 1; return top[0]
X = {(i, j): new() for i in range(n) for j in range(n) if i != j and (i, j) not in co}
cnf = []
Acache = {}
def A(Xs, y):  # var <-> Xs attacks y  (y not in Xs); returns None if constant false
    key = (Xs, y)
    if key in Acache: return Acache[key]
    lits = [X[(t, y)] for t in range(n) if Xs >> t & 1 and (t, y) in X]
    if not lits: Acache[key] = None; return None
    v = new(); cnf.append([-v] + lits); [cnf.append([v, -l]) for l in lits]; Acache[key] = v; return v
TRUE = new(); cnf.append([TRUE])
def rng(Xs, y):  # literal for y in range(Xs), or None = false
    if Xs >> y & 1: return TRUE
    return A(Xs, y)
# each E in S admissible: y attacks e in E -> E attacks y
for E in S:
    for y in range(n):
        if E >> y & 1: continue
        ay = A(E, y)
        for e in range(n):
            if E >> e & 1 and (y, e) in X: cnf.append([-X[(y, e)]] + ([ay] if ay else []))
def not_subset(R1, R2):  # aux literal implying range(R1) not subset of range(R2)
    w = new(); opts = []
    for y in range(n):
        r1, r2 = rng(R1, y), rng(R2, y)
        if r1 is None: continue
        if r2 is TRUE: continue
        u = new(); cnf.append([-u, r1]); 
        if r2: cnf.append([-u, -r2])
        opts.append(u)
    cnf.append([-w] + opts); return w
def subset(R1, R2):  # aux literal implying range(R1) subset of range(R2)
    s_ = new()
    for y in range(n):
        r1, r2 = rng(R1, y), rng(R2, y)
        if r1 is None or r2 is TRUE: continue
        cnf.append([-s_, -r1] + ([r2] if r2 else []))
    return s_
for E1, E2 in itertools.combinations(S, 2):  # forbid strict range inclusion only (equal ranges allowed)
    cnf.append([not_subset(E1, E2), subset(E2, E1)])
    cnf.append([not_subset(E2, E1), subset(E1, E2)])
def block(T):
    cl = [X[(a, b)] for a in range(n) for b in range(n) if T >> a & 1 and T >> b & 1 and (a, b) in X]  # T not conflict-free
    for y in range(n):
        if T >> y & 1: continue
        ay = A(T, y)
        for t in range(n):
            if T >> t & 1 and (y, t) in X:
                z = new(); cnf.append([-z, X[(y, t)]])
                if ay: cnf.append([-z, -ay])
                cl.append(z)
    for E in S:  # range(T) strictly inside range(E)
        s = new(); ok = True
        for y in range(n):
            rt, re_ = rng(T, y), rng(E, y)
            if rt is None or re_ is TRUE: continue
            if re_ is None: cnf.append([-s, -rt])
            else: cnf.append([-s, -rt, re_])
        cnf.append([-s, not_subset(E, T)]); cl.append(s)
    cnf.append(cl)
solver = Cadical153(); added = 0
def flush():
    global added
    for c in cnf[added:]: solver.add_clause(c)
    added = len(cnf)
Sset = set(S); it = 0; verdict = None
while time.time() - t0 < LIMIT:
    flush(); it += 1
    if not solver.solve():
        verdict = 'UNSAT'
        if '--dump' in sys.argv:
            with open(f'final_S{k}.cnf', 'w') as fh:
                fh.write(f'p cnf {top[0]} {len(cnf)}\n'); [fh.write(' '.join(map(str, c)) + ' 0\n') for c in cnf]
        break
    m = set(l for l in solver.get_model() if l > 0)
    out = [0] * n
    for (i, j), v in X.items():
        if v in m: out[i] |= 1 << j
    N = 1 << n; O = np.zeros(N, np.int64); I = np.zeros(N, np.int64)
    inn = [sum(1 << j for j in range(n) if out[j] >> i & 1) for i in range(n)]
    for i in range(n):
        h = 1 << i; O[h:2 * h] = O[:h] | out[i]; I[h:2 * h] = I[:h] | inn[i]
    idx = np.arange(N, dtype=np.int64)
    adm = ((O & idx) == 0) & ((I & ~O) == 0); Ad = idx[adm]; R = (idx | O)[adm]
    RE = np.array([int(E | (O[E])) for E in S], np.int64)
    inside = np.zeros(len(Ad), bool)
    for r in RE: inside |= ((R & r) == R) & (R != r)
    isS = np.isin(Ad, np.array(S, np.int64))
    viol = Ad[~inside & ~isS]
    if len(viol) == 0:
        verdict = 'SAT'; break
    order = np.argsort(-np.array([bin(int(v)).count('1') for v in viol]))[:40]
    for q in order: block(int(viol[q]))
    if '--show' in sys.argv: print('iter', it, 'blocked', ['{'+','.join(names[b] for b in range(n) if int(viol[q])>>b&1)+'}' for q in order][:8])
print(f'k={k} n={n} |S|={len(S)} vars={top[0]} clauses={len(cnf)} iters={it} verdict={verdict} t={time.time()-t0:.1f}s')
if verdict == 'SAT':
    # independent exact recheck: sem(F) == S and compact and stb
    def att(T): q = 0; [q := q | out[x] for x in range(n) if T >> x & 1]; return q
    full = (1 << n) - 1
    A_ = [T for T in Ad.tolist()]
    Rr = {T: T | att(T) for T in A_}; rs = set(Rr.values()); mx = {q for q in rs if not any(p != q and p & q == q for p in rs)}
    SEM = sorted(T for T in A_ if Rr[T] in mx); cv = 0
    for T in SEM: cv |= T
    stb = int(((O & idx) == 0)[(idx | O) == full].sum())
    print(f'RECHECK sem==S {SEM == S} compact {cv == full} stb_count {stb}')
    import json; json.dump({'k': k, 'args': names, 'attacks': [(names[i], names[j]) for i in range(n) for j in range(n) if out[i] >> j & 1]}, open(f'realization_S{k}.json', 'w'))

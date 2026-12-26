"""RMRA tools. check(S): robust minimum-redundancy condition from the definition.
cnf(N, L): CNF whose models are robust arrays with endpoints 0, L and at most N sensors."""
import sys, itertools
from pysat.card import CardEnc, EncType
from pysat.formula import CNF

def coarray_full(S, L):
    D = {abs(a - b) for a in S for b in S}
    return all(m in D for m in range(L + 1))

def check(S):
    S = sorted(set(S)); L = S[-1]
    if S[0] != 0: return False, 'min not 0'
    if not coarray_full(S, L): return False, 'hole'
    for n in S[1:-1]:
        T = [s for s in S if s != n]
        if not coarray_full(T, L):
            miss = [m for m in range(L + 1) if m not in {abs(a - b) for a in T for b in T}]
            return False, f'remove {n}: lags {miss} lost'
    return True, 'ok'

def cnf(N, L):
    x = lambda p: p + 1                      # positions 0..L -> vars 1..L+1
    top = L + 1; y = {}; f = CNF()
    for m in range(1, L + 1):
        for a in range(0, L - m + 1):
            top += 1; y[a, m] = top
            f.append([-top, x(a)]); f.append([-top, x(a + m)])
    f.append([x(0)]); f.append([x(L)])
    for m in range(1, L + 1):
        f.append([y[a, m] for a in range(0, L - m + 1)])               # hole-free
        for n in range(1, L):                                           # robust to removing interior n
            if m == L: continue                                         # lag L uses 0 and L only
            f.append([-x(n)] + [y[a, m] for a in range(0, L - m + 1) if a != n and a + m != n])
    card = CardEnc.atmost(lits=[x(p) for p in range(L + 1)], bound=N, top_id=top, encoding=EncType.seqcounter)
    f.extend(card.clauses)
    return f

if __name__ == '__main__':
    N, L, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    cnf(N, L).to_file(out)

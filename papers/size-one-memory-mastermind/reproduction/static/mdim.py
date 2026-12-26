# static black-peg Mastermind s(p,c) = metric dimension of Hamming graph H(p,c) + 1  (Jäger–Drewes convention)
# usage: mdim.py p c kmax   -> finds min k with a resolving set of size k (SAT, Cadical153)
import sys, itertools, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
p,c,kmax=map(int,sys.argv[1:4])
V=list(itertools.product(range(c),repeat=p)); n=len(V)
D=[[sum(a!=b for a,b in zip(u,v)) for v in V] for u in V]
clauses=[]
for i in range(n):
    for j in range(i+1,n):
        clauses.append([v+1 for v in range(n) if D[v][i]!=D[v][j]])
print(f"p={p} c={c} n={n} pair-clauses={len(clauses)}",flush=True)
lo=1
for k in range(1,kmax+1):
    t=time.time()
    card=CardEnc.atmost(lits=list(range(1,n+1)),bound=k,top_id=n,encoding=EncType.seqcounter)
    s=Cadical153(bootstrap_with=clauses+card.clauses)
    # symmetry: vertex 0 can be assumed in S (Hamming graph is vertex-transitive)
    r=s.solve(assumptions=[1])
    print(f"  k={k}: {'SAT' if r else 'UNSAT'} ({time.time()-t:.1f}s)",flush=True)
    if r:
        S=[V[v-1] for v in s.get_model() if 0<v<=n]
        # verify independently
        sig={tuple(sum(a!=b for a,b in zip(q,x)) for q in S) for x in V}
        assert len(sig)==n
        print(f"RESULT p={p} c={c} metric_dim={k} static_s={k+1} S={S}",flush=True); break

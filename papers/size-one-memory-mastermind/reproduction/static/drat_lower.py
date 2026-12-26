# Writes CNF "resolving set of size <= k exists in K_c^p, vertex 0 in S" and a DRAT refutation (CaDiCaL), then drat-trim checks.
# Vertex 0 in S is w.l.o.g.: the Hamming graph is vertex-transitive (translate any resolving set so it contains 0).
import os, sys, itertools, subprocess
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
p, c, k = map(int, sys.argv[1:4]); V = list(itertools.product(range(c), repeat=p)); n = len(V)
D = [[sum(a != b for a, b in zip(u, v)) for v in V] for u in V]
cls = [[v + 1 for v in range(n) if D[v][i] != D[v][j]] for i in range(n) for j in range(i + 1, n)]
card = CardEnc.atmost(lits=list(range(1, n + 1)), bound=k, top_id=n, encoding=EncType.seqcounter)
F = cls + card.clauses + [[1]]
nv = max(abs(l) for cl in F for l in cl)
base = f"static_{p}_{c}_k{k}"
with open(base + ".cnf", "w") as f:
    f.write(f"p cnf {nv} {len(F)}\n"); [f.write(" ".join(map(str, cl)) + " 0\n") for cl in F]
s = Cadical153(bootstrap_with=F, with_proof=True); r = s.solve()
assert r is False, "SAT: no lower bound at this k"
with open(base + ".drat", "w") as f: f.write("\n".join(s.get_proof()) + "\n")
out = subprocess.run([os.environ.get("DRAT_TRIM", "drat-trim"), base + ".cnf", base + ".drat"], capture_output=True, text=True).stdout
print(base, "drat-trim:", [l for l in out.splitlines() if "VERIFIED" in l or "s " in l][-1:])

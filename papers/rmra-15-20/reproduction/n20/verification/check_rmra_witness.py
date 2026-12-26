"""Check a robust minimum redundancy array from the definition (no solver)."""
import json, sys
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "witnesses/n19_L66.json"))
S, N, L = sorted(d["array"]), d["N"], d["L"]
full = lambda T: {abs(a - b) for a in T for b in T} >= set(range(L + 1))
ok = len(S) == N and S[0] == 0 and S[-1] == L and full(S) and all(full([s for s in S if s != n]) for n in S[1:-1])
print(f"RMRA_WITNESS_OK N={N} L={L}" if ok else "RMRA_WITNESS_FAIL")

"""Check the N=20 boundary-cube cover for apertures 73..82 (run from the intake folder).
For each L, the cube set is recomputed from inputs/cuts.py (boundary width h=8, mirror break a<=b,
boundary convolution, surplus budget, conditional Fourier); every surviving (a,b) must have a kissat
record with exit code 20 (UNSAT) in raw/*.jsonl, and no record may have exit code 10 (SAT).
Smoke test of soundness: the known RMRAs of apertures 70, 71, 72 (witnesses) survive the cuts at their own L
(after mirroring when a > b), so the cuts do not delete these real arrays."""
import json, glob, importlib.util, sys
sys.dont_write_bytecode = True
s = importlib.util.spec_from_file_location("cuts", "inputs/cuts.py"); cuts = importlib.util.module_from_spec(s); s.loader.exec_module(cuts)
s = importlib.util.spec_from_file_location("rmra", "inputs/rmra.py"); rmra = importlib.util.module_from_spec(s); s.loader.exec_module(rmra)
unsat, sat = {}, []
for f in sorted(glob.glob("raw/*.jsonl")):
    for l in open(f):
        try: d = json.loads(l)
        except Exception: continue
        if d.get("N") != 20 or "rc" not in d: continue
        if d["rc"] == 20: unsat.setdefault(d["L"], set()).add((d["a"], d["b"]))
        if d["rc"] == 10: sat.append((d["L"], d.get("array")))
assert not sat, sat
total = 0
for L in range(73, 83):
    want = set(cuts.survivors(20, L))
    miss = want - unsat.get(L, set())
    assert not miss, (L, len(miss))
    total += len(want)
for f in ["witnesses/n20_L70.json", "witnesses/n20_L71.json", "witnesses/n20_L72.json"]:
    w = json.load(open(f)); S, L = w["array"], w["L"]
    assert rmra.check(S)[0] and len(S) == 20 and S[-1] == L
    a, b = cuts.mask_of(S, L); a, b = min(a, b), max(a, b)
    assert (a, b) in set(cuts.survivors(20, L)), f
print(f"N20_COVER_OK L=73..82 cubes={total} all UNSAT, witnesses 70-72 survive the cuts")

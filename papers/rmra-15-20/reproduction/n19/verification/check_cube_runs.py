"""Check the cube runs: for each aperture, the 36 cubes are exactly the (x2,x3,x4,x_{L-2},x_{L-3},x_{L-4})
assignments with (x2,x3,x4) <=lex (x_{L-2},x_{L-3},x_{L-4}) (reflection maps a solution with the reverse order
onto one with this order, and the units x1 = x_{L-1} = 1 hold in every RMRA since lag L-1 needs both pairs
{0,L-1} and {1,L}); and every cube ended with kissat exit code 20 (UNSAT)."""
import itertools, re, sys, glob, os
want = {"".join(map(str, b)) for b in itertools.product((0, 1), repeat=6) if b[:3] <= b[3:]}
assert len(want) == 36
Ls = []
for f in sorted(glob.glob("raw/results_L*.txt")):
    L = int(re.search(r"L(\d+)", os.path.basename(f)).group(1))
    rows = [l.split() for l in open(f) if l.startswith("cube_") or "/cube_" in l]
    got = {re.search(r"cube_\d+_([01]{6})", r[0]).group(1): r[1] for r in rows}
    assert set(got) == want, (L, sorted(want - set(got)))
    assert all(v == "rc=20" for v in got.values()), (L, [k for k, v in got.items() if v != "rc=20"])
    Ls.append(L)
print(f"CUBE_RUNS_OK N=19 L={min(Ls)}..{max(Ls)} cubes={36*len(Ls)} all UNSAT" if Ls == list(range(min(Ls), max(Ls)+1)) else f"CUBE_RUNS_GAP {Ls}")

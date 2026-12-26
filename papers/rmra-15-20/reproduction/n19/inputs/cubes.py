"""N=19 pilot: base RMRA CNF + forced units x_1 = x_{L-1} = 1 + reflection symmetry break on
(x2,x3,x4) <=lex (x_{L-2},x_{L-3},x_{L-4}), split into cubes over those six positions."""
import sys, itertools
N, L, base, outdir = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
lines = open(base).read().splitlines()
h = [i for i, l in enumerate(lines) if l.startswith("p cnf")][0]
nv, nc = map(int, lines[h].split()[2:4])
body = [l for i, l in enumerate(lines) if i != h and not l.startswith("c")]
x = lambda p: p + 1
A, B = [2, 3, 4], [L - 2, L - 3, L - 4]
k = 0
for bits in itertools.product((0, 1), repeat=6):
    a, b = bits[:3], bits[3:]
    if a > b:          # keep only a <=lex b (the reflection of any solution satisfies this if it does not)
        continue
    units = [x(1), x(L - 1)] + [x(p) if v else -x(p) for p, v in zip(A + B, bits)]
    k += 1
    open(f"{outdir}/cube_{k:02d}_{''.join(map(str, bits))}.cnf", "w").write(
        f"p cnf {nv} {nc + len(units)}\n" + "\n".join(body) + "\n" + "\n".join(f"{u} 0" for u in units) + "\n")
print(k, "cubes")

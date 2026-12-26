"""Check the N=20 DRAT record (claim C6) from the files in this intake.

1. Regenerate every boundary cube CNF for L = 73..82 from inputs/rmra.py + inputs/cuts.py, exactly as
   verification/cert20.py writes it (rmra.cnf(20, L) + units fixing positions 0..8 and L-8..L to the
   idx-th mirror-broken survivor of cuts.survivors(20, L, 8)), and hash it.
2. raw/cert20_log.jsonl (production: kissat --unsat --no-binary DRAT, drat-trim -l core) must have, for every
   cube, rows with N=20, rc=20, verified=1, the survivor masks (a, b) and the regenerated CNF SHA-256.
3. certificates/N20_DRAT_MANIFEST.tsv must list exactly those cubes once, each core .xz SHA-256 taken from a
   logged row of that cube.
4. verification/n20_drat_checks.tar.xz must hold one drat-trim output per cube with the line 's VERIFIED'.

The reduced proofs themselves (*.core.xz) are not in this intake; the manifest pins them by SHA-256.
This script checks the record, not the proofs. Run with the venv python (pysat): python -I -B this_file.
"""
import hashlib, importlib.util, json, os, re, sys, tarfile
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
inp = os.path.join(root, "inputs")
def load(name):
    s = importlib.util.spec_from_file_location(name, os.path.join(inp, name + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
rmra, cuts = load("rmra"), load("cuts")
N, h = 20, 8
x = lambda p: p + 1

regen = {}
for L in range(73, 83):
    f = rmra.cnf(N, L)
    base = "\n".join(" ".join(map(str, c)) + " 0" for c in f.clauses)
    for idx, (a, b) in enumerate(cuts.survivors(N, L, h)):
        units = [x(i) if a >> i & 1 else -x(i) for i in range(h + 1)] + [x(L - j) if b >> j & 1 else -x(L - j) for j in range(h + 1)]
        txt = f"p cnf {f.nv} {len(f.clauses) + len(units)}\n{base}\n" + "\n".join(f"{u} 0" for u in units) + "\n"
        regen[(L, idx)] = (a, b, hashlib.sha256(txt.encode()).hexdigest())
per_L = {L: sum(1 for k in regen if k[0] == L) for L in range(73, 83)}

rows = {}
for line in open(os.path.join(root, "raw", "cert20_log.jsonl")):
    if not line.strip():
        continue
    r = json.loads(line)
    rows.setdefault((r["L"], r["cube"]), []).append(r)
assert set(rows) == set(regen), f"log cubes differ from regenerated set: {sorted(set(rows) ^ set(regen))[:5]}"
for k, rs in rows.items():
    a, b, sha = regen[k]
    for r in rs:
        assert (r["N"], r["rc"], r["verified"]) == (20, 20, 1), f"{k}: not N=20 rc=20 verified=1"
        assert (r["a"], r["b"], r["cnf_sha256"]) == (a, b, sha), f"{k}: masks or CNF hash differ from regenerated"
dups = sum(len(rs) - 1 for rs in rows.values())

man = {}
for line in open(os.path.join(root, "certificates", "N20_DRAT_MANIFEST.tsv")):
    if line.startswith("#") or not line.strip():
        continue
    L, c, cnf, core, size = line.rstrip("\n").split("\t")[:5]
    k = (int(L), int(c))
    assert k not in man, f"duplicate manifest row {k}"
    man[k] = (cnf, core, int(size))
assert set(man) == set(regen), "manifest cubes differ from regenerated set"
for k, (cnf, core, size) in man.items():
    assert cnf == regen[k][2], f"{k}: manifest CNF hash differs"
    assert (core, size) in {(r["core_xz_sha256"], r["core_xz_bytes"]) for r in rows[k]}, f"{k}: manifest core not a logged one"

seen = set()
with tarfile.open(os.path.join(here, "n20_drat_checks.tar.xz")) as tf:
    for mem in tf.getmembers():
        if not mem.isfile():
            continue
        m = re.match(r"L(\d+)/c(\d+)\.check$", mem.name)
        assert m, f"unexpected member {mem.name}"
        txt = tf.extractfile(mem).read().decode("latin-1").replace("\r", "\n")
        assert re.search(r"^s VERIFIED$", txt, re.M), f"{mem.name}: no 's VERIFIED'"
        seen.add((int(m.group(1)), int(m.group(2))))
assert seen == set(regen), "drat-trim outputs missing"

print(f"N20_DRAT_OK cubes={len(regen)} L=73..82 per_L={','.join(str(per_L[L]) for L in range(73, 83))} "
      f"regenerated={len(regen)} production_verified={len(rows)} duplicate_rows={dups} "
      f"core_bytes={sum(v[2] for v in man.values())}")

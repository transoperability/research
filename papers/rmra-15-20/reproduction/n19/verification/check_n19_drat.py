"""Check the N=19 DRAT record (claim C5) from the files in this intake.

1. Regenerate every cube CNF for L = 67..86 from inputs/rmra.py + inputs/cubes.py and hash it.
2. certificates/N19_DRAT_MANIFEST.tsv must list exactly those 720 cubes, with the same CNF SHA-256.
3. raw/cert19.log (production: kissat --no-binary DRAT, drat-trim -l) must show rc=20 verified=1 for every cube.
4. raw/replay19.log (replay of the stored reduced proof alone: CNF + core -> drat-trim) must show verified=1
   for every cube, with the CNF SHA-256 and the core .xz SHA-256 of the manifest.
5. verification/n19_drat_checks.tar.xz must hold one production and one replay drat-trim output per cube,
   each with the line 's VERIFIED'.

The 720 reduced proofs themselves (*.core.xz, 4.5 GB) are not in this intake; the manifest pins them by SHA-256.
This script checks the record, not the proofs. Run with the venv python (pysat): python -I -B this_file.
"""
import hashlib, itertools, os, re, subprocess, sys, tarfile, tempfile
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
inp = os.path.join(root, "inputs")
LS = range(67, 87)

names = {}
for L in LS:
    k = 0
    for bits in itertools.product((0, 1), repeat=6):
        if bits[:3] > bits[3:]:
            continue
        k += 1
        names[f"L{L}_cube_{k:02d}_{''.join(map(str, bits))}"] = L
assert len(names) == 720

regen = {}
with tempfile.TemporaryDirectory() as t:
    for L in LS:
        d = os.path.join(t, f"L{L}"); os.mkdir(d)
        b = os.path.join(d, "base.cnf")
        subprocess.run([sys.executable, "-I", "-B", os.path.join(inp, "rmra.py"), "19", str(L), b], check=True, capture_output=True)
        subprocess.run([sys.executable, "-I", "-B", os.path.join(inp, "cubes.py"), "19", str(L), b, d], check=True, capture_output=True)
        for f in os.listdir(d):
            if f.startswith("cube_"):
                regen[f"L{L}_{f[:-4]}"] = hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()
assert set(regen) == set(names), "regenerated cube set differs"

man = {}
for line in open(os.path.join(root, "certificates", "N19_DRAT_MANIFEST.tsv")):
    if line.startswith("#") or not line.strip():
        continue
    n, cnf, core, size = line.split("\t")[:4]
    assert n not in man, f"duplicate {n}"
    man[n] = (cnf, core, int(size))
assert set(man) == set(names), f"manifest names differ: {sorted(set(names) ^ set(man))[:5]}"
bad = [n for n in names if man[n][0] != regen[n]]
assert not bad, f"CNF hash differs from regenerated CNF: {bad[:5]}"

prod = {}
for line in open(os.path.join(root, "raw", "cert19.log")):
    m = re.match(r"(L\d+_cube_\d+_[01]{6}) rc=(\d+) verified=(\d+)", line)
    if m:
        prod.setdefault(m.group(1), []).append((m.group(2), m.group(3)))
assert set(prod) == set(names), "production log does not cover every cube"
assert all(v == [("20", "1")] for v in prod.values()), "production log: some cube not rc=20 verified=1 exactly once"

rep = {}
for line in open(os.path.join(root, "raw", "replay19.log")):
    m = re.match(r"(L\d+_cube_\d+_[01]{6}) verified=(\d+) ([0-9a-f]{64}) ([0-9a-f]{64})", line)
    if m:
        assert m.group(1) not in rep, f"replay twice: {m.group(1)}"
        rep[m.group(1)] = m.groups()[1:]
assert set(rep) == set(names), "replay log does not cover every cube"
bad = [n for n in names if rep[n] != ("1", man[n][0], man[n][1])]
assert not bad, f"replay row disagrees with manifest or not verified: {bad[:5]}"

seen = {"prod": set(), "replay": set()}
with tarfile.open(os.path.join(here, "n19_drat_checks.tar.xz")) as tf:
    for mem in tf.getmembers():
        if not mem.isfile():
            continue
        m = re.match(r"(prod|replay)/(L\d+_cube_\d+_[01]{6})\.check$", mem.name)
        assert m, f"unexpected member {mem.name}"
        txt = tf.extractfile(mem).read().decode("latin-1").replace("\r", "\n")
        assert re.search(r"^s VERIFIED$", txt, re.M), f"{mem.name}: no 's VERIFIED'"
        seen[m.group(1)].add(m.group(2))
assert seen["prod"] == set(names) and seen["replay"] == set(names), "drat-trim outputs missing"

print(f"N19_DRAT_OK cubes=720 L=67..86 regenerated=720 production_verified=720 replay_verified=720 "
      f"core_bytes={sum(v[2] for v in man.values())}")

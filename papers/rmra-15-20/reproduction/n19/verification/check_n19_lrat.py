"""Check the N=19 verified-checker record (claim C6) from the files in this intake.

1. Regenerate the 720 cube CNFs (L = 67..86) from inputs/rmra.py + inputs/cubes.py, as check_n19_drat.py does,
   and compare their SHA-256 with certificates/N19_DRAT_MANIFEST.tsv.
2. raw/cake19_log.jsonl must have exactly one row per cube with verified=1, cake_lpr = 's VERIFIED UNSAT',
   dratrim_L_ok=1, and the CNF and core .xz SHA-256 equal to the manifest.
3. verification/n19_cake_outputs.tar.xz must hold one cake_lpr output per cube ending in 's VERIFIED UNSAT'.

Production (verification/cake19.py): stored reduced DRAT core -> drat-trim -L (LRAT hints) -> cake_lpr, a
CakeML-verified LRAT checker. The proofs themselves are not in this intake (pinned by SHA-256 in the manifest).
This script checks the record, not the proofs. Run with the venv python: python -I -B this_file.
"""
import hashlib, itertools, json, os, re, subprocess, sys, tarfile, tempfile
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here); inp = os.path.join(root, "inputs")
names = [f"L{L}_cube_{k:02d}_{''.join(map(str, b))}" for L in range(67, 87)
         for k, b in enumerate((b for b in itertools.product((0, 1), repeat=6) if b[:3] <= b[3:]), 1)]
assert len(names) == 720
regen = {}
with tempfile.TemporaryDirectory() as t:
    for L in range(67, 87):
        d = os.path.join(t, f"L{L}"); os.mkdir(d); b = os.path.join(d, "base.cnf")
        subprocess.run([sys.executable, "-I", "-B", os.path.join(inp, "rmra.py"), "19", str(L), b], check=True, capture_output=True)
        subprocess.run([sys.executable, "-I", "-B", os.path.join(inp, "cubes.py"), "19", str(L), b, d], check=True, capture_output=True)
        for f in os.listdir(d):
            if f.startswith("cube_"):
                regen[f"L{L}_{f[:-4]}"] = hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()
assert set(regen) == set(names), "regenerated cube set differs"
man = {}
for line in open(os.path.join(root, "certificates", "N19_DRAT_MANIFEST.tsv")):
    if line.startswith("#") or not line.strip(): continue
    n, cnf, core = line.split("\t")[:3]; man[n] = (cnf, core)
assert set(man) == set(names) and all(man[n][0] == regen[n] for n in names), "manifest CNF hashes differ from regenerated"
rows = {}
for line in open(os.path.join(root, "raw", "cake19_log.jsonl")):
    if not line.strip(): continue
    r = json.loads(line); assert r["name"] not in rows, f"duplicate row {r['name']}"; rows[r["name"]] = r
assert set(rows) == set(names), f"log cubes differ: {sorted(set(rows) ^ set(names))[:5]}"
for n, r in rows.items():
    assert (r["verified"], r["dratrim_L_ok"], r["cake_lpr"]) == (1, 1, "s VERIFIED UNSAT"), f"{n}: not verified"
    assert (r["cnf_sha256"], r["core_xz_sha256"]) == man[n], f"{n}: hashes differ from manifest"
seen = set()
with tarfile.open(os.path.join(here, "n19_cake_outputs.tar.xz")) as tf:
    for m in tf.getmembers():
        if not m.isfile(): continue
        g = re.match(r"(?:out/)?(L\d+_cube_\d+_[01]{6})\.cake$", m.name); assert g, f"unexpected member {m.name}"
        txt = tf.extractfile(m).read().decode("latin-1").strip().splitlines()
        assert txt and txt[-1] == "s VERIFIED UNSAT", f"{m.name}: cake_lpr did not accept"
        seen.add(g.group(1))
assert seen == set(names), "cake_lpr outputs missing"
print(f"N19_CAKE_LPR_OK cubes=720 L=67..86 regenerated=720 verified=720 lrat_bytes={sum(r['lrat_bytes'] for r in rows.values())}")

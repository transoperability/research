"""Check the RTD_VCD2_SMALL_DOMAINS record from the files in this intake (, 11-28).

1. Regenerate every CNF with inputs/rtd_vcd2_encode.py (encode_rtd_vcd2(n, rtd_min, proj_max)) and compare its SHA-256
   with the CNFs in inputs/: the (3,6)-class TDmin>=3 instances for n=4..7 and the target (VCdim<=2, TDmin>=4, n=8).
2. Replay the DRAT proofs kept in certificates/ (n=4..6) with drat-trim (path from DRAT_TRIM or drat-trim):
   each must print 's VERIFIED'.
3. Read the production logs in raw/: n=7 drat-trim 's VERIFIED'; (2,4,8) drat-trim 's VERIFIED' and cake_lpr
   's VERIFIED UNSAT' on the LRAT derived from the trimmed core.
The n=7 and (2,4,8) proofs are outside this intake (pinned by hash in raw/PROOFS.tsv). Run: python -I -B this_file.
"""
import hashlib, importlib.util, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
s = importlib.util.spec_from_file_location("enc", os.path.join(root, "inputs", "rtd_vcd2_encode.py"))
enc = importlib.util.module_from_spec(s); s.loader.exec_module(enc)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
cases = [(n, 3, 6, f"c36_n{n}.cnf") for n in range(4, 8)] + [(8, 4, 7, "rtd_vcd2_n8_rtd4.cnf")]
with tempfile.TemporaryDirectory() as t:
    for n, r, pm, name in cases:
        cls, nv, st = enc.encode_rtd_vcd2(n, r, pm)
        out = os.path.join(t, name); enc.write_dimacs(cls, nv, out)
        assert sha(out) == sha(os.path.join(root, "inputs", name)), f"{name}: regenerated CNF differs"
dt = os.environ.get("DRAT_TRIM", os.path.expanduser("drat-trim"))
for n in (4, 5, 6):
    r = subprocess.run([dt, os.path.join(root, "inputs", f"c36_n{n}.cnf"), os.path.join(root, "certificates", f"p36_n{n}.drat"), "-t", "600"],
                       capture_output=True, text=True)
    assert re.search(r"^s VERIFIED", (r.stdout + r.stderr).replace("\r", "\n"), re.M), f"n={n}: drat-trim did not verify"
v7 = open(os.path.join(root, "raw", "run36_n4_7_verify.txt")).read()
assert re.search(r"^n=7 s VERIFIED$", v7, re.M), "n=7 production check missing"
v8 = open(os.path.join(root, "raw", "verify_248_log.txt")).read()
assert re.search(r"^s VERIFIED$", v8, re.M) and re.search(r"^s VERIFIED UNSAT$", v8, re.M), "(2,4,8) drat-trim/cake_lpr lines missing"
print("RTD_SMALL_OK regenerated=5 replayed=n4,n5,n6 logged=n7 drat;248 drat+cake_lpr")

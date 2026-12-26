"""Replay the robust minimum redundancy array base results.

  For all 59 base proofs and all 13,156 boundary-cube proofs after extracting
  the two datasets, run verification/replay_lrat.py from the parent archive.
  Extract the 15–19 sensor dataset archives at the repository root first.

  python3 replay.py quick            arrays checked from the definition; brute force N=4..10
  python3 replay.py encoding         rebuild every certificate CNF from the definition and compare clause multisets
                                     (the two *_uniq.cnf files add one blocking clause per optimal array and reflection)
  python3 replay.py drat --case N15_L43 [--checker drat-trim]
                                     check one base refutation
  python3 replay.py drat --all [--checker drat-trim]
                                     check all 59 base refutations
  python3 replay.py drat --companion DIR [--checker drat-trim]
                                     check the N=17 and N=18 subset from DIR
"""
import argparse, hashlib, itertools, json, lzma, shutil, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CERT = ROOT / "certificates"

# The apertures the paper excludes (every L above the optimum up to the pair bound), and where each proof lives.
EXCLUDED = {15: (43, 53), 16: (48, 60), 17: (54, 68), 18: (60, 77)}
ARCHIVE_CASES = [f"N{n}_L{L}" for n in (15, 16) for L in range(EXCLUDED[n][0], EXCLUDED[n][1] + 1)] + ["N15_L42_uniq", "N16_L47_uniq"]
COMPANION_CASES = [f"N{n}_L{L}" for n in (17, 18) for L in range(EXCLUDED[n][0], EXCLUDED[n][1] + 1)]
BASE_CASES = ARCHIVE_CASES + COMPANION_CASES
COMPANION_LABEL = "N17 L54-68, N18 L60-77"


def check_hashes():
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        sha, name = line.split(maxsplit=1)
        h = hashlib.sha256()
        with (ROOT / name).open("rb") as f:
            for block in iter(lambda: f.read(1 << 20), b""):
                h.update(block)
        if h.hexdigest() != sha:
            raise SystemExit(f"SHA-256 mismatch: {name}")
    print("Manifest verified.", flush=True)


def robust(S):
    """The definition: hole-free coarray, and hole-free after removing any interior sensor."""
    S = sorted(S); L = S[-1]
    if S[0] != 0:
        return False
    def full(T):
        return {abs(a - b) for a in T for b in T} >= set(range(L + 1))
    return full(S) and all(full([s for s in S if s != n]) for n in S[1:-1])


def quick():
    data = json.loads((ROOT / "data" / "arrays.json").read_text())
    n = 0
    for N, arrays in data["optimal"].items():
        for S in arrays:
            assert len(S) == int(N) and robust(S), (N, S); n += 1
    for N, S in data["best_known_here"].items():
        assert len(S) == int(N) and robust(S), (N, S); n += 1
    print(f"{n} arrays of this paper are robust (checked from the definition)")
    for N, S in data["pattern_KP_Fig2"].items():
        assert len(S) == int(N) and robust(S), (N, S)
    print("the two pattern arrays of Kunchala-Patwari Fig. 2 (N=17: 52, N=19: 62) are robust")
    # brute force without a solver for small N, against Liu-Vaidyanathan Table I
    for N, want in data["Lmax_small_LV2018_TableI"].items():
        N = int(N); bound = (N * (N - 1) // 2 + 1) // 2
        got = next(L for L in range(bound, N - 2, -1)
                   if any(robust([0, *m, L]) for m in itertools.combinations(range(1, L), N - 2)))
        assert got == want, (N, got, want)
    print("brute force N=4..10 equals Liu-Vaidyanathan Table I")
    print("PASS")


def clauses_from_definition(N, L):
    """Independent rebuild of the CNF rows (same variable numbering as code/rmra.py)."""
    from pysat.card import CardEnc, EncType
    x = lambda p: p + 1
    top, y, rows = L + 1, {}, []
    for m in range(1, L + 1):
        for a in range(L - m + 1):
            top += 1; y[a, m] = top
            rows += [[-top, x(a)], [-top, x(a + m)]]
    rows += [[x(0)], [x(L)]]
    for m in range(1, L + 1):
        rows.append([y[a, m] for a in range(L - m + 1)])
        if m < L:
            for n in range(1, L):
                rows.append([-x(n)] + [y[a, m] for a in range(L - m + 1) if n not in (a, a + m)])
    rows += CardEnc.atmost(lits=[x(p) for p in range(L + 1)], bound=N, top_id=top,
                           encoding=EncType.seqcounter).clauses
    return rows


def blocking_rows(N, L):
    """One clause per optimal array listed in data/arrays.json and per reflection: the interior
    positions differ from that array. Used only by the uniqueness formulas *_uniq.cnf."""
    data = json.loads((ROOT / "data" / "arrays.json").read_text())
    arrays = {tuple(sorted(B)) for A in data["optimal"][str(N)] for B in (A, [L - a for a in A])}
    return [[-(p + 1) if p in B else p + 1 for p in range(1, L)] for B in arrays]


def encoding():
    from pysat.formula import CNF
    expected = {f"rmra_{c}.cnf" for c in ARCHIVE_CASES + COMPANION_CASES}
    present = {f.name for f in CERT.glob("rmra_N*_L*.cnf")}
    if expected - present:
        raise SystemExit("FAIL: missing " + ", ".join(sorted(expected - present)))
    if present - expected:
        raise SystemExit("FAIL: unexpected " + ", ".join(sorted(present - expected)))
    k = 0
    for f in sorted(CERT.glob("rmra_N*_L*.cnf")):
        N, L = (int(t[1:]) for t in f.stem.split("_")[1:3])
        rows = clauses_from_definition(N, L) + (blocking_rows(N, L) if f.stem.endswith("_uniq") else [])
        want = Counter(tuple(sorted(r)) for r in rows)
        got = Counter(tuple(sorted(r)) for r in CNF(from_file=str(f)).clauses)
        if want != got:
            raise SystemExit(f"row mismatch in {f.name}")
        k += 1
    print(f"{k} CNF files rebuilt from the definition, rows match")


def companion_hashes():
    f = CERT / "COMPANION.sha256"
    return dict(reversed(l.split(maxsplit=1)) for l in f.read_text().splitlines()) if f.exists() else {}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def find_proof(case, companion):
    name = f"rmra_{case}.core.drat.xz"
    if companion is not None:
        return Path(companion) / name
    return CERT / name


def drat(case, checker, proof=None, companion=None):
    cnf = CERT / f"rmra_{case}.cnf"
    proof = Path(proof) if proof else find_proof(case, companion)
    ledger = ROOT.parent / "verification" / "LRAT_RECORDS.tsv"
    with ledger.open() as records:
        next(records)
        for row in records:
            identifier, cnf_hash, proof_hash = row.strip().split("\t")
            if identifier == f"rmra_{case}":
                break
        else:
            raise SystemExit(f"FAIL: no ledger entry for {case}")
    if not proof.is_file():
        raise SystemExit(f"FAIL: missing {proof}; extract the 15–19 sensor dataset")
    if sha256(proof) != proof_hash or sha256(cnf) != cnf_hash:
        raise SystemExit(f"FAIL: digest mismatch for {case}")
    with tempfile.TemporaryDirectory() as d:
        raw = Path(d) / "p.drat"
        with lzma.open(proof, "rb") as s, raw.open("wb") as t:
            shutil.copyfileobj(s, t)
        r = subprocess.run([checker, str(cnf), str(raw)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    ok = "s VERIFIED" in {l.strip() for l in r.stdout.splitlines()}
    print(case, "s VERIFIED" if ok else "NOT VERIFIED", flush=True)
    if not ok:
        raise SystemExit(1)
    return True


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("quick", "encoding", "drat"))
    p.add_argument("--case"); p.add_argument("--all", action="store_true")
    p.add_argument("--checker", default="drat-trim"); p.add_argument("--proof"); p.add_argument("--companion")
    a = p.parse_args()
    check_hashes()
    if a.mode == "quick":
        quick()
    elif a.mode == "encoding":
        encoding()
    elif a.all and a.companion:
        raise SystemExit("use --all and --companion in separate runs")
    elif a.all:
        for c in BASE_CASES:
            drat(c, a.checker)
        print(f"PASS: drat {len(BASE_CASES)}/{len(BASE_CASES)}")
    elif a.companion and not a.case:
        listed = companion_hashes()
        missing = [c for c in COMPANION_CASES if f"rmra_{c}.core.drat.xz" not in listed]
        missing += [c for c in COMPANION_CASES if not (Path(a.companion) / f"rmra_{c}.core.drat.xz").exists()]
        if missing:
            raise SystemExit("FAIL: missing " + ", ".join(sorted(set(missing))))
        for c in COMPANION_CASES:
            drat(c, a.checker, companion=a.companion)
        print(f"PASS: companion drat {len(COMPANION_CASES)}/{len(COMPANION_CASES)} ({COMPANION_LABEL})")
    else:
        drat(a.case, a.checker, a.proof, a.companion)


if __name__ == "__main__":
    main()

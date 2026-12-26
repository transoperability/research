#!/usr/bin/env python3
"""Empty-folder replay check for the K(10,1) >= 108 companion (draft, 2026-11-28).

Layout of a companion root:
  release/  the release ZIP extracted (SHA256SUMS, evidence/, lean/, paper/ ...)
  staged/   the 75 archives listed in release/evidence/DETACHED_ARCHIVE_INVENTORY.tsv
  added/    files the map lists under added/ (closure records, receipts, ledgers ...)

Checks, in order:
  1. release/SHA256SUMS
  2. staged/ against the sealed detached inventory (local-only check with --skip-staged)
  3. every file named in REPLAY_MAP_154.tsv exists with the stated SHA-256
     (members inside staged ZIPs are checked by name only unless --members)
  4. optional --run-parity: the 50+57 replay from evidence/parity-50-57/README.md
  5. --strict requires the map sealed in release/SHA256SUMS under
     evidence/REPLAY_MAP_154.tsv, and public evidence on every closed row.

Usage: python3 -I check_full.py ROOT MAP_TSV [--skip-staged] [--run-parity] [--strict]
       [--added-root DIR]   (use internal paths instead of ROOT/added, for drafting)
"""
import csv, hashlib, json, subprocess, sys, tempfile, zipfile
from collections import Counter
from pathlib import Path


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main(argv):
    root, map_tsv = Path(argv[0]), Path(argv[1])
    flags = set(a for a in argv[2:] if a.startswith("--") and "=" not in a)
    if "--strict" in flags and "--skip-staged" in flags:
        print("RESULT: NOT COMPLETE (strict restore requires the detached archives)")
        return 1
    added = root / "added"
    if "--added-root" in argv:
        added = Path(argv[argv.index("--added-root") + 1])
    rel, staged = root / "release", root / "staged"
    fails = []
    # 1
    n = 0
    sealed_map_hashes = []
    for line in open(rel / "SHA256SUMS"):
        h, name = line.split(maxsplit=1)
        name = name.strip().lstrip("*")
        n += 1
        if name == "evidence/REPLAY_MAP_154.tsv":
            sealed_map_hashes.append(h)
        if not (rel / name).is_file() or sha(rel / name) != h:
            fails.append(f"release hash: {name}")
    print(f"[1] release SHA256SUMS: {n - sum(f.startswith('release hash') for f in fails)}/{n}")
    if "--strict" in flags and sealed_map_hashes != [sha(map_tsv)]:
        fails.append("strict replay requires the map sealed in release/SHA256SUMS")
        print("FAIL", fails[-1])
        return 1
    # 2
    with (rel / "evidence/DETACHED_ARCHIVE_INVENTORY.tsv").open(newline="") as stream:
        inventory = list(csv.DictReader(stream, delimiter="\t"))
    parts = {p["file"]: (int(p["bytes"]), p["sha256"]) for p in inventory}
    original = json.loads((rel / "evidence/ARCHIVE_PARTS.json").read_bytes())["archives"]
    if (len(parts) != len(inventory) or len(parts) != len(original) + 3
            or any(parts.get(p["file"]) != (p["size"], p["sha256"]) for p in original)
            or any(Path(name).name != name for name in parts)):
        print("RESULT: NOT COMPLETE (detached inventory does not match original archive index)")
        return 1
    if "--skip-staged" in flags:
        print(f"[2] staged: skipped ({len(parts)} files listed)")
    else:
        bad = []
        for name, (size, expected) in parts.items():
            path = staged / name
            if not path.is_file() or path.stat().st_size != size or sha(path) != expected:
                bad.append(name)
        if bad:
            print("RESULT: NOT COMPLETE (detached archive verification failed)")
            for name in bad[:20]:
                print("FAIL", name)
            return 1
        print(f"[2] staged archive digests: {len(parts)}/{len(parts)}")
    # 3
    rows = list(csv.DictReader(open(map_tsv), delimiter="\t"))
    # 3a (Rho 11-28 repro): the map must cover exactly the required cells, once each
    need = [f"c{r['c']}_u{r['u']}" for r in csv.DictReader(open(rel / "evidence/cells.tsv"), delimiter="\t")]
    have = Counter(r["cell"] for r in rows)
    miss = sorted(set(need) - set(have))
    extra = sorted(set(have) - set(need))
    dup = sorted(c for c, k in have.items() if k > 1)
    if not rows or miss or extra or dup:
        fails.append(f"map cells: {len(rows)} rows, missing {len(miss)}, extra {len(extra)}, duplicate {len(dup)}")
    print(f"[3a] map covers {len(set(have) & set(need))}/{len(need)} required cells "
          f"(missing {len(miss)}, extra {len(extra)}, duplicate {len(dup)})")
    closed_statuses = {"IN_RELEASE", "HAND_PROOF_VERIFIED", "IN_COMPANION"}
    checked = Counter()
    zcache = {}
    member_ok = {}
    for r in rows:
        paths = [x for x in r["files"].split(";") if x]
        hashes = [x for x in r["sha256"].split(";") if x]
        if len(paths) != len(hashes):  # Rho 11-28 repro: zip() silently dropped unhashed files
            fails.append(f"{r['cell']}: {len(paths)} files but {len(hashes)} hashes")
            checked["bad"] += 1
            continue
        if r["status"] in closed_statuses and not paths:
            fails.append(f"{r['cell']}: closed row has no evidence")
            checked["bad"] += 1
            continue
        for p, h in zip(paths, hashes):
            if p.startswith("release/"):
                q = rel / p[len("release/"):]
                ok = q.is_file() and sha(q) == h
            elif p.startswith("added/"):
                q = added / p[len("added/"):]
                ok = q.is_file() and sha(q) == h
            elif p.startswith("staged/"):
                arc, _, member = p[len("staged/"):].partition("!")
                if arc not in parts or not member:
                    ok = False
                elif "--skip-staged" in flags:
                    checked["staged skipped"] += 1
                    continue
                else:
                    if arc not in zcache:
                        zcache[arc] = zipfile.ZipFile(staged / arc)
                    z = zcache[arc]
                    ok = member in z.NameToInfo
                    if ok and "--members" in flags:
                        key = (arc, member, h)
                        if key not in member_ok:
                            with z.open(member) as stream:
                                member_ok[key] = hashlib.file_digest(stream, "sha256").hexdigest() == h
                        ok = member_ok[key]
            else:
                ok = False
            checked["ok" if ok else "bad"] += 1
            if not ok:
                fails.append(f"{r['cell']}: {p}")
    for archive in zcache.values():
        archive.close()
    print(f"[3] map files: {checked['ok']} ok, {checked['bad']} bad, {checked['staged skipped']} staged references skipped")
    # 4
    if "--run-parity" in flags:
        d = rel / "evidence/parity-50-57"
        with tempfile.TemporaryDirectory() as work:
            out = ""
            for cmd in (["build_refined_zero.py", work], ["audit_opb_v01.py", "base.opb", work],
                        ["check_certs_v02.py", work, "."]):
                res = subprocess.run([sys.executable, "-B", *cmd], cwd=d, capture_output=True, text=True)
                out = (res.stdout or res.stderr).strip()
                if res.returncode:
                    fails.append(f"parity5057: {cmd[0]} exit {res.returncode}")
                    break
        last = out.splitlines()[-1] if out else ""
        print(f"[4] parity 50+57: {last}")
        if last != "REFINED1_EXACT_COMPLETE":
            fails.append("parity5057: final line")
    # 5
    st = Counter(r["status"] for r in rows)
    print(f"[5] cells {len(rows)}: " + ", ".join(f"{k} {v}" for k, v in sorted(st.items())))
    open_rows = sum(v for k, v in st.items() if k not in closed_statuses)
    for f in fails[:20]:
        print("FAIL", f)
    if fails or ("--strict" in flags and open_rows):
        print(f"RESULT: NOT COMPLETE ({len(fails)} failures, {open_rows} cells without a public evidence chain)")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

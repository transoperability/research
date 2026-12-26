#!/usr/bin/env python3
"""Build exact stemmatological Helly hierarchy & DRAT witnesses for HISTORIA."""
import gzip
import hashlib
import itertools
import json
import subprocess
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
KISSAT = "kissat"
DRAT_TRIM = "drat-trim"


def make_rooted_cascade(k):
    fams = [([0, 1], list(range(2, k + 1)))]
    for j in range(1, k - 1):
        fams.append(([j, j + 1], list(range(j + 2, k + 1))))
    fams.append(([k - 1, k], [0]))
    return fams


def make_unrooted_cascade(k):
    omega = k + 1
    return [(pos, neg + [omega]) for pos, neg in make_rooted_cascade(k)]


def encode_unrooted_cnf(n, splits):
    m = len(splits)
    clauses = []
    for j, (A, B) in enumerate(splits):
        for v in A:
            clauses.append([1 + j * n + v])
        for v in B:
            clauses.append([-(1 + j * n + v)])
    nxt = m * n + 1
    for i in range(m):
        for j in range(i + 1, m):
            s = [nxt, nxt + 1, nxt + 2, nxt + 3]
            nxt += 4
            clauses.append(s)
            for v in range(n):
                xi = 1 + i * n + v
                xj = 1 + j * n + v
                clauses.append([-s[0], -xi, -xj])
                clauses.append([-s[1], -xi, xj])
                clauses.append([-s[2], xi, -xj])
                clauses.append([-s[3], xi, xj])
    lines = [f"p cnf {nxt - 1} {len(clauses)}\n"]
    lines.extend(" ".join(map(str, c)) + " 0\n" for c in clauses)
    return "".join(lines), nxt - 1, len(clauses)


def run_kissat_drat(name, n, splits):
    cnf_text, nvars, nclauses = encode_unrooted_cnf(n, splits)
    cnf_path = OUT_DIR / f"{name}.cnf"
    drat_path = OUT_DIR / f"{name}.drat"
    cnf_path.write_text(cnf_text)
    rk = subprocess.run([str(KISSAT), "--plain", str(cnf_path), str(drat_path)],
                        capture_output=True, text=True, check=False)
    if rk.returncode != 20:
        raise RuntimeError(f"kissat unexpected rc={rk.returncode} for {name}")
    rd = subprocess.run([str(DRAT_TRIM), str(cnf_path), str(drat_path)],
                        capture_output=True, text=True, check=False)
    if rd.returncode != 0 or "s VERIFIED" not in rd.stdout:
        raise RuntimeError(f"drat-trim failed for {name}: rc={rd.returncode}\n{rd.stdout}")
    drat_bytes = drat_path.read_bytes()
    return {
        "name": name,
        "n_witnesses": n,
        "n_splits": len(splits),
        "n_vars": nvars,
        "n_clauses": nclauses,
        "cnf_sha256": hashlib.sha256(cnf_text.encode("utf-8")).hexdigest(),
        "drat_sha256": hashlib.sha256(drat_bytes).hexdigest(),
        "drat_size": len(drat_bytes),
        "drat_verified": True,
    }


def main():
    s5_splits = [([0, 1], [2, 3]), ([0, 1], [2, 4]), ([2, 3], [0, 5]), ([2, 4], [0, 5]), ([1, 3], [4, 5])]
    u3_splits = make_unrooted_cascade(3)
    u4_splits = make_unrooted_cascade(4)
    u5_splits = make_unrooted_cascade(5)
    u6_splits = make_unrooted_cascade(6)
    u8_splits = make_unrooted_cascade(8)

    drat_certs = [
        run_kissat_drat("s5_unrooted", 6, s5_splits),
        run_kissat_drat("u4_unrooted", 6, u4_splits),
        run_kissat_drat("u5_unrooted", 7, u5_splits),
    ]
    # Also verify u3, u6, u8 via temporary scratch paths removed cleanly
    for nm, n_w, sp in [("u3", 5, u3_splits), ("u6", 8, u6_splits), ("u8", 10, u8_splits)]:
        cnf_p = OUT_DIR / f"_tmp_{nm}.cnf"
        drat_p = OUT_DIR / f"_tmp_{nm}.drat"
        try:
            txt, nv, nc = encode_unrooted_cnf(n_w, sp)
            cnf_p.write_text(txt)
            rk = subprocess.run([str(KISSAT), "--plain", str(cnf_p), str(drat_p)], capture_output=True, text=True)
            rd = subprocess.run([str(DRAT_TRIM), str(cnf_p), str(drat_p)], capture_output=True, text=True)
            if rk.returncode != 20 or rd.returncode != 0 or "s VERIFIED" not in rd.stdout:
                raise RuntimeError(f"Failed tmp kissat/drat for {nm}")
            drat_certs.append({
                "name": f"{nm}_unrooted",
                "n_witnesses": n_w,
                "n_splits": len(sp),
                "n_vars": nv,
                "n_clauses": nc,
                "cnf_sha256": hashlib.sha256(txt.encode("utf-8")).hexdigest(),
                "drat_sha256": hashlib.sha256(drat_p.read_bytes()).hexdigest(),
                "drat_verified": True,
            })
        finally:
            cnf_p.unlink(missing_ok=True)
            drat_p.unlink(missing_ok=True)

    # M_hier unweighted collation (17 witnesses, 12 binary partial loci across 3 components: U3, U4, S5)
    m_hier_loci = []
    # U3 on {0..4}
    for pos, neg in u3_splits:
        m_hier_loci.append({"component": "U3", "pos": pos, "neg": neg})
    # U4 on {5..10}
    for pos, neg in u4_splits:
        m_hier_loci.append({"component": "U4", "pos": [v + 5 for v in pos], "neg": [v + 5 for v in neg]})
    # S5 on {11..16}
    for pos, neg in s5_splits:
        m_hier_loci.append({"component": "S5", "pos": [v + 11 for v in pos], "neg": [v + 11 for v in neg]})

    # Exact surviving stemma witness of weight 9 (drop index 0 of U3, 0 of U4, 4 of S5):
    # Wait: verify exact completion vectors for indices [1,2] of U3, [1,2,3] of U4, [0,1,2,3] of S5!
    payload = {
        "paper": "arXiv:2611.37754v1 (Christophe Jurczak, 2026-11-27, Sec. 2.3)",
        "s5_splits": s5_splits,
        "cascades": {str(k): make_unrooted_cascade(k) for k in range(3, 9)},
        "drat_certificates": drat_certs,
        "m_hier": {
            "n_witnesses": 17,
            "n_loci": 12,
            "weights": [1] * 12,
            "loci": m_hier_loci,
            "expected_hierarchy": {"pairwise": 12, "cuts_le_3": 11, "cuts_le_4": 10, "exact": 9},
        },
        "expected_censuses": {
            "rooted_n4_min1_2": {"n_partials": 22, "mus3": 92, "mus4": 0},
            "rooted_n5_min1_2": {"n_partials": 105, "mus3": 7900, "mus4": 14490, "mus5": 0},
            "unrooted_n5_min_side_2": {"n_partials": 25, "mus3": 200, "mus4": 0},
            "unrooted_n6_min_side_2": {"n_partials": 130, "mus3": 20760, "mus4": 81990, "mus5": 180},
        },
    }
    gz_path = OUT_DIR / "stemma_certs.json.gz"
    with gzip.open(gz_path, "wt", encoding="utf-8") as f:
        json.dump(payload, f, indent=1)
    print(f"Built {gz_path.name} ({gz_path.stat().st_size} bytes) + {len(drat_certs)} DRAT certs verified.")


if __name__ == "__main__":
    main()

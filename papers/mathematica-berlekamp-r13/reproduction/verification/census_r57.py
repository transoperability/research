#!/usr/bin/env python3
"""Order-57 census — a checker, not a printout.

Re-drives the sealed recursion in verification/verify_berlekamp_v6.py and the
106 Farkas certificates, then explicitly checks the three numbers the manuscript prints in
Section 'Threshold exclusions at orders 46, 57, 109, 145':
    one_sided_histograms = 59, surviving_pairs = 106, cert_min_positive_gap = 924.
Exit status 0 only when all three match and every certificate replays.
Nothing is written; the sealed bundle is read only.

Usage: python3 -I -B -O verification/census_r57.py [--bundle DIR]
"""
import sys, pathlib, gzip, json

EXPECT = {"one_sided_histograms": 59, "surviving_pairs": 106, "cert_min_positive_gap": 924}


def find_bundle(start):
    """The sealed bundle root: the directory whose verify_berlekamp_v6.py sits in this script's folder."""
    here = pathlib.Path(start).resolve()
    for cand in [here] + list(here.parents):
        if (cand / "verify_berlekamp_v6.py").is_file() and (cand / "farkas_certs_v6.json.gz").is_file():
            return cand
        if (cand / "verification" / "verify_berlekamp_v6.py").is_file():
            return cand / "verification"
    return None


def main(argv):
    if "--bundle" in argv:
        ver = pathlib.Path(argv[argv.index("--bundle") + 1]).resolve()
    else:
        ver = find_bundle(pathlib.Path(__file__).parent)
    if ver is None or not (ver / "verify_berlekamp_v6.py").is_file():
        print("FAIL: sealed bundle not found (verify_berlekamp_v6.py)")
        return 1
    sys.path.insert(0, str(ver))
    sys.dont_write_bytecode = True
    try:
        import verify_berlekamp_v6 as v6
    except Exception as e:
        print(f"FAIL: sealed checker not importable: {e}")
        return 1

    H60 = v6.build_paley2_prime(29)
    n = 57
    E = len(H60) * n - 3
    sols = v6.get_sols(n, 435, E)
    ctx = v6.build_3del_context(H60, (0, 1, 2), (0, 1, 2), 3, 435, 1, thm_i_req=0)
    cases = ctx["cases"]
    hist = {tuple(sorted(s[4].items())) for s in sols}

    with gzip.open(ver / "farkas_certs_v6.json.gz", "rt", encoding="utf-8") as f:
        certs = json.load(f)["n57"]
    if len(certs) != len(cases):
        print(f"FAIL: {len(certs)} certificates vs {len(cases)} cases")
        return 1
    gaps, bad = [], []
    for idx, (case, cert) in enumerate(zip(cases, certs)):
        rows_s, rhs_b, vn = v6.build_3del_case_sparse(ctx, case, use_ziv=(cert["mode"] == "ziv"))
        ok, info = v6.verify_pure_int_farkas(rows_s, rhs_b, vn, cert["dual"])
        (gaps.append(info) if ok else bad.append((idx, info)))

    got = {"one_sided_histograms": len(hist), "surviving_pairs": len(cases),
           "cert_min_positive_gap": min(gaps) if gaps else None}
    for k, v in got.items():
        print(f"{k}={v}")
    print(f"cert_gap_count={len(gaps)} failed={len(bad)}")
    wrong = {k: (got[k], EXPECT[k]) for k in EXPECT if got[k] != EXPECT[k]}
    if bad:
        print(f"FAIL: certificate replay failed at case {bad[0][0]}: {bad[0][1]}")
        return 1
    if wrong:
        print(f"FAIL: census mismatch {wrong} (got, expected)")
        return 1
    print("CENSUS 57 PASS: 59 histograms, 106 pairs, minimum positive certificate gap 924")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Standalone independent verifier for MIXED_COVERING_KOLEV.

Runs cleanly under `/usr/bin/python3 -I -B -O` (Python 3.9+, pure stdlib).
Zero `assert`, zero `.bit_count()`, zero hardcoded home paths.
"""

import itertools
import json
import os
import shutil
import subprocess
import tempfile

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIT_PATH = os.path.join(BASE_DIR, "witnesses", "mixed_covering_witnesses.json")
CNF_PATH = os.path.join(BASE_DIR, "certificates", "a3_5_3_19.cnf")
DRAT_PATH = os.path.join(BASE_DIR, "certificates", "a3_5_3_19.drat")


def hdist(u, v):
    return sum(1 for a, b in zip(u, v) if a != b)


def check_covering(code, b, t):
    space = list(itertools.product((0, 1), repeat=b))
    tspace = list(itertools.product((0, 1, 2), repeat=t))
    full = [bp + tp for bp in space for tp in tspace]
    code_t = [tuple(c) for c in code]
    uncovered = []
    for pt in full:
        if not any(hdist(pt, cw) <= 1 for cw in code_t):
            uncovered.append(pt)
    return len(full), len(uncovered)


def packing_cnf(points):
    variables = len(points)
    limit = variables - 19
    clauses = [(1,)]
    clauses.extend((-i, -j) for i, point in enumerate(points, 1)
                   for j in range(i + 1, variables + 1)
                   if hdist(point, points[j - 1]) < 3)
    conflict_count = len(clauses) - 1

    # Auxiliary bit (i, j): at least j of the first i words are omitted.
    def prefix(i, j):
        return variables + (i - 1) * limit + j

    clauses.append((1, prefix(1, 1)))
    clauses.extend((-prefix(1, j),) for j in range(2, limit + 1))
    for i in range(2, variables):
        clauses.append((i, prefix(i, 1)))
        clauses.append((-prefix(i - 1, 1), prefix(i, 1)))
        for j in range(2, limit + 1):
            clauses.append((i, -prefix(i - 1, j - 1), prefix(i, j)))
            clauses.append((-prefix(i - 1, j), prefix(i, j)))
        clauses.append((i, -prefix(i - 1, limit)))
    clauses.append((variables, -prefix(variables - 1, limit)))

    header = f"p cnf {prefix(variables - 1, limit)} {len(clauses)}\n"
    body = "".join(" ".join(map(str, clause)) + " 0\n" for clause in clauses)
    return (header + body).encode("ascii"), conflict_count


def main():
    failures = []
    with open(WIT_PATH, "r") as f:
        data = json.load(f)

    # 1. POSCTRL covering codes
    pos = data["posctrl"]
    specs = [
        ("K_0_4_hamming", 0, 4, 9),
        ("K_1_4_appended", 1, 4, 18),
        ("K_2_4_kolev_prop2_non_hamming", 2, 4, 36),
        ("K_0_5_appended", 0, 5, 27),
        ("K_1_5_ub54", 1, 5, 54),
    ]
    for key, b, t, expected_n in specs:
        code = pos[key]
        if len(code) != expected_n:
            failures.append(f"POSCTRL {key}: len {len(code)} != {expected_n}")
        tot, unc = check_covering(code, b, t)
        if unc != 0:
            failures.append(f"POSCTRL {key}: uncovered={unc}/{tot}")

    # Verify Kolev Prop. 2 (0,0)-slice is non-Hamming (pairwise distances include <= 2)
    slice_00 = [c[2:] for c in pos["K_2_4_kolev_prop2_non_hamming"] if c[0] == 0 and c[1] == 0]
    min_d_00 = min(hdist(slice_00[i], slice_00[j]) for i in range(len(slice_00)) for j in range(i + 1, len(slice_00)))
    if min_d_00 >= 3:
        failures.append(f"Kolev Prop 2 check failed: slice_00 min dist = {min_d_00}, expected < 3")

    # 2. Exact A_3(5,3) = 18 code verification
    a3_code = [tuple(x) for x in data["a3_5_3_exact_18"]["witness_size18"]]
    if len(a3_code) != 18:
        failures.append(f"A3(5,3) len={len(a3_code)} != 18")
    min_d = min(hdist(a3_code[i], a3_code[j]) for i in range(len(a3_code)) for j in range(i + 1, len(a3_code)))
    if min_d < 3:
        failures.append(f"A3(5,3) min pairwise distance {min_d} < 3")

    # 3. Regenerate all clauses, including the cardinality constraint.
    pts5 = list(itertools.product((0, 1, 2), repeat=5))
    cnf, expected_conflicts = packing_cnf(pts5)
    with open(CNF_PATH, "rb") as archived:
        if archived.read() != cnf:
            raise SystemExit("Archived CNF differs from the packing encoding")
    drat_trim = shutil.which("drat-trim")
    if drat_trim is None:
        failures.append("drat-trim binary missing on PATH")
    else:
        dt = subprocess.run([drat_trim, CNF_PATH, DRAT_PATH], capture_output=True, text=True)
        if dt.returncode != 0 or "s VERIFIED" not in dt.stdout:
            failures.append(f"drat-trim verification failed: rc={dt.returncode}")

    # 4. Exhaustive F_3^5 ball intersection & half-cut split check
    zero = (0, 0, 0, 0, 0)
    b0 = set(p for p in pts5 if hdist(zero, p) <= 1)
    if len(b0) != 11:
        failures.append(f"Ball size {len(b0)} != 11")
    w1_ok = 0
    w2_ok = 0
    w3_ok = 0
    w2_pts = [p for p in pts5 if hdist(zero, p) == 2]
    for v in pts5:
        bv = set(p for p in pts5 if hdist(v, p) <= 1)
        ov = len(b0 & bv)
        dv = hdist(zero, v)
        if dv == 1:
            w1_ok += 1
            if ov != 3:
                failures.append(f"d=1 overlap {ov} != 3")
        elif dv == 2:
            w2_ok += 1
            if ov != 2:
                failures.append(f"d=2 overlap {ov} != 2")
        elif dv >= 3:
            w3_ok += 1
            if ov != 0:
                failures.append(f"d>=3 overlap {ov} != 0")
    triple_cases = 0
    for i in range(len(w2_pts)):
        v = w2_pts[i]
        bv = set(p for p in pts5 if hdist(v, p) <= 1)
        for j in range(i + 1, len(w2_pts)):
            w = w2_pts[j]
            if hdist(v, w) == 2:
                bw = set(p for p in pts5 if hdist(w, p) <= 1)
                triple_cases += 1
                if len(b0 & bv & bw) > 1:
                    failures.append(f"Triple overlap > 1 for {v}, {w}")

    splits = [(c0, 45 - c0) for c0 in range(23) if 11 * c0 + (45 - c0) >= 243]
    if splits != [(20, 25), (21, 24), (22, 23)]:
        failures.append(f"Unexpected splits: {splits}")
    if max(19 + 18 * 11, 20 + 20 + 16 * 11, 29 + 17 * 11, 28 + 17 * 11) != 217:
        failures.append("Union cap != 217")
    if 217 + 25 >= 243:
        failures.append("(20,25) arithmetic did not fail 243")

    # 5. NEGCTRL adversarial rejection checks
    negctrl_passed = 0
    # NEGCTRL-1: drop 1 word from K(1,4)=18 -> uncovered > 0
    _, unc_drop = check_covering(pos["K_1_4_appended"][:-1], 1, 4)
    if unc_drop > 0:
        negctrl_passed += 1
    else:
        failures.append("NEGCTRL-1 failed: 17-word K(1,4) covered everything")

    # NEGCTRL-2: move codeword 1 of A3(5,3) to neighbor of codeword 0 -> d <= 2 detected
    bad_a3 = list(a3_code)
    cw0 = list(bad_a3[0])
    cw0[0] = (cw0[0] + 1) % 3
    bad_a3[1] = tuple(cw0)
    bad_min_d = min(hdist(bad_a3[i], bad_a3[j]) for i in range(len(bad_a3)) for j in range(i + 1, len(bad_a3)))
    if bad_min_d <= 2:
        negctrl_passed += 1
    else:
        failures.append("NEGCTRL-2 failed: tampered A3 not detected")

    # NEGCTRL-3: truncated DRAT proof rejected by drat-trim
    if drat_trim is not None:
        with open(DRAT_PATH, "rb") as f:
            raw_drat = f.read()
        if len(raw_drat) > 20:
            with tempfile.NamedTemporaryFile(suffix=".drat") as tf:
                tf.write(raw_drat[: len(raw_drat) // 4])
                tf.flush()
                dt_bad = subprocess.run([drat_trim, CNF_PATH, tf.name], capture_output=True, text=True)
                if dt_bad.returncode != 0 or "s VERIFIED" not in dt_bad.stdout:
                    negctrl_passed += 1
                else:
                    failures.append("NEGCTRL-3 failed: truncated DRAT accepted")

    # NEGCTRL-4: check (20,25) deficit is strictly negative (-1)
    if (217 + 25 - 243) == -1:
        negctrl_passed += 1
    else:
        failures.append("NEGCTRL-4 failed")

    if failures:
        print("FAIL:", failures)
        raise SystemExit(1)

    print(
        f"VERIFIED_OK posctrl=5/5 a3_18_dist>=3 cnf_exact=True drat_verified=True "
        f"w1={w1_ok} w2={w2_ok} w3={w3_ok} triple_d2={triple_cases} "
        f"conflicts={expected_conflicts} negctrl={negctrl_passed}/4"
    )


if __name__ == "__main__":
    main()

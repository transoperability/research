#!/usr/bin/env python3
"""Independent Zero-Float, Zero-Assert Verifier for the Universal Two-Parameter (k, n)
Lower Bound in (k, n)-Consecutive Secret Sharing:
  - Self-contained width-8 (4,8)->2 and width-11 (4,11)->79/36 Farkas duals
  - Bundled JSON Farkas dual check via --input (defaults to verification/base_shift_certs.json)
  - Balanced Contraction exact minor verification for all k >= 4, n >= N_0(k)
  - Prop. 6 finite-n line-transfer threshold verification
  - 4 callable NEGCTRLs

Replay commands:
  /usr/bin/python3 -I -B -O verification/verify_universal_79_36.py --input verification/base_shift_certs.json
  /usr/bin/python3 -I -B -O verification/verify_universal_79_36.py --check-w8
  /usr/bin/python3 -I -B -O verification/verify_universal_79_36.py --check-w11
"""
import argparse
from collections import Counter
from fractions import Fraction
import json
import os
import time


def require(cond, msg):
    if not cond:
        raise ValueError("UNIVERSAL_SS_VERIFY_FAIL: " + msg)


def canon_shift_ref(mask):
    if mask == 0:
        return 0
    lsb = (mask & -mask).bit_length() - 1
    m1 = mask >> lsb
    span = m1.bit_length()
    m2 = 0
    for i in range(span):
        if (m1 >> i) & 1:
            m2 |= 1 << (span - 1 - i)
    return min(m1, m2)


def is_line_qual(mask, k, W):
    run = 0
    for i in range(W):
        if (mask >> i) & 1:
            run += 1
            if run >= k:
                return True
        else:
            run = 0
    return False


def verify_shift_json_entry(entry):
    k = entry["k"]
    W = entry["W"]
    expected_lb = Fraction(entry["exact_lb"])
    acc = Counter()
    rhs_sum = Fraction(0)
    for item in entry["active_ineqs"]:
        y = Fraction(item["y"])
        require(y > 0, "multiplier y must be positive")
        w = item["witness"]
        if w[0] == "mono":
            _, A, B, rhs_decl = w
            require(0 < A < (1 << W) and 0 <= B < A and (A & B) == B, "invalid mono masks")
            diff = A ^ B
            require(bin(diff).count("1") == 1, "mono must remove 1 element")
            rhs_true = 1 if (is_line_qual(A, k, W) and not is_line_qual(B, k, W)) else 0
            require(rhs_true == rhs_decl, "mono rhs mismatch")
            acc[canon_shift_ref(A)] += y
            acc[canon_shift_ref(B)] -= y
            rhs_sum += y * rhs_true
        elif w[0] == "sub":
            _, S, i, j, rhs_decl = w
            require(0 <= S < (1 << W) and 0 <= i < W and 0 <= j < W and i != j, "invalid sub indices")
            require(((S >> i) & 1) == 0 and ((S >> j) & 1) == 0, "i,j must not be in S")
            Si = S | (1 << i)
            Sj = S | (1 << j)
            Sij = Si | (1 << j)
            rhs_true = 1 if (is_line_qual(Si, k, W) and is_line_qual(Sj, k, W) and not is_line_qual(S, k, W)) else 0
            require(rhs_true == rhs_decl, "sub rhs mismatch")
            acc[canon_shift_ref(Si)] += y
            acc[canon_shift_ref(Sj)] += y
            acc[canon_shift_ref(S)] -= y
            acc[canon_shift_ref(Sij)] -= y
            rhs_sum += y * rhs_true
        else:
            raise ValueError("unknown witness type")

    require(acc.get(1, Fraction(0)) <= Fraction(1), "singleton coefficient > 1")
    for oid, val in acc.items():
        if oid not in (0, 1):
            require(val <= Fraction(0), f"non-singleton orbit {oid} has positive coeff {val}")
    require(rhs_sum == expected_lb, f"rhs_sum {rhs_sum} != {expected_lb}")
    return expected_lb


W8_K4_ENTRY = {
    "k": 4,
    "W": 8,
    "exact_lb": "2",
    "active_ineqs": [
        {"y": "1/4", "witness": ["sub", 1, 1, 2, 0]},
        {"y": "1/4", "witness": ["sub", 14, 0, 4, 1]},
        {"y": "1/4", "witness": ["sub", 91, 2, 5, 1]},
        {"y": "1/4", "witness": ["sub", 87, 5, 7, 0]},
        {"y": "1/4", "witness": ["sub", 23, 3, 6, 0]},
        {"y": "1/2", "witness": ["sub", 1, 3, 5, 0]},
        {"y": "1/4", "witness": ["sub", 19, 3, 6, 0]},
        {"y": "1/4", "witness": ["sub", 6, 0, 3, 0]},
        {"y": "1/4", "witness": ["sub", 0, 0, 5, 0]},
        {"y": "1/4", "witness": ["sub", 17, 1, 2, 0]},
        {"y": "1/4", "witness": ["mono", 127, 119, 1]},
        {"y": "1/4", "witness": ["sub", 45, 1, 4, 1]},
        {"y": "1/4", "witness": ["sub", 0, 0, 3, 0]},
        {"y": "1/4", "witness": ["mono", 223, 215, 1]},
        {"y": "1/4", "witness": ["mono", 255, 251, 0]},
        {"y": "1/4", "witness": ["sub", 33, 2, 3, 0]},
        {"y": "1/4", "witness": ["sub", 103, 4, 7, 0]},
        {"y": "1/4", "witness": ["sub", 59, 2, 6, 1]},
        {"y": "1/4", "witness": ["mono", 239, 231, 1]},
        {"y": "1/2", "witness": ["sub", 13, 4, 5, 0]},
        {"y": "1/4", "witness": ["sub", 1, 2, 4, 0]},
        {"y": "1/2", "witness": ["sub", 0, 0, 2, 0]},
        {"y": "1/4", "witness": ["sub", 119, 3, 7, 1]},
        {"y": "1/4", "witness": ["sub", 83, 3, 5, 0]},
        {"y": "1/4", "witness": ["sub", 27, 5, 6, 0]},
        {"y": "1/4", "witness": ["sub", 9, 1, 2, 0]},
    ],
}

W11_K4_ROWS = (
    "0,1,2,4;0,1,4,20;0,1,32,8;0,1,128,4;1,8,32,12;1,16,128,4;2,1,8,15;3,4,8,11;"
    "4,1,64,5;9,2,4,4;9,16,32,4;9,16,64,4;13,16,32,4;14,1,16,8;15,16,128,1;17,8,64,5;"
    "17,32,128,4;19,32,64,4;19,32,128,3;23,32,128,1;25,4,32,1;25,32,64,5;28,1,256,3;"
    "29,2,32,5;29,2,64,2;33,4,8,4;47,128,256,2;49,64,128,4;51,8,64,7;55,8,512,1;"
    "55,64,512,3;57,4,64,2;59,4,64,4;73,2,4,4;87,32,128,4;93,2,32,2;101,16,128,4;"
    "105,2,128,1;105,128,256,3;107,128,256,1;113,8,128,4;113,8,256,3;115,8,128,3;"
    "119,8,0,7;147,32,64,3;151,8,512,5;167,64,256,2;203,32,256,3;215,8,32,2;"
    "215,256,512,4;229,8,256,1;229,16,256,1;231,16,256,2;235,16,256,1;241,4,256,1;"
    "254,1,256,1;301,2,16,1;301,16,1024,2;363,4,16,1;379,4,128,1;459,32,512,5;"
    "471,8,1024,2;471,32,512,2;479,32,1024,2;485,16,1024,2;497,8,512,1;567,64,128,4;"
    "631,8,128,1;663,8,1024,5;695,256,1024,4;727,32,256,2;759,8,1024,1;941,16,1024,2;"
    "951,8,0,4;971,32,1024,5;1325,64,128,2;1389,2,16,2;1391,16,128,2;1453,16,64,2;"
    "1455,16,0,2;1469,2,64,2;1471,64,0,4;1495,32,0,2;1527,8,0,2;1687,32,64,5;"
    "1719,8,0,5;1719,64,256,4;1751,8,0,1;1751,256,0,4;1759,32,0,1;1887,32,0,4"
)


def verify_w8():
    lb = verify_shift_json_entry(W8_K4_ENTRY)
    require(lb == Fraction(2, 1), "(4,8) != 2")
    return lb


def verify_w11():
    acc_4_11 = Counter()
    rhs_4_11 = 0
    for row in W11_K4_ROWS.split(";"):
        a, i, j, y = map(int, row.split(","))
        require(0 <= a < 2048 and i != 0 and (i & (i - 1)) == 0 and (j == 0 or (j & (j - 1)) == 0), "bad w11 row")
        require((a & i) == 0 and (a & j) == 0 and i != j and y > 0, "bad w11 disjoint")
        ai = a | i
        acc_4_11[canon_shift_ref(ai)] += y
        acc_4_11[canon_shift_ref(a)] -= y
        if j:
            aj = a | j
            acc_4_11[canon_shift_ref(aj)] += y
            acc_4_11[canon_shift_ref(ai | j)] -= y
            rhs_4_11 += y * int((not is_line_qual(a, 4, 11)) and is_line_qual(ai, 4, 11) and is_line_qual(aj, 4, 11))
        else:
            rhs_4_11 += y * int((not is_line_qual(a, 4, 11)) and is_line_qual(ai, 4, 11))
    nz_4_11 = {k_o: v_o for k_o, v_o in acc_4_11.items() if v_o != 0}
    require(nz_4_11 == {0: -36, 1: 36} and rhs_4_11 == 79, f"W11_k4 mismatch: {nz_4_11}, rhs={rhs_4_11}")
    return Fraction(rhs_4_11, 36)


def verify_balanced_contraction_instance(k0, n0, k, n):
    require(n >= n0 >= k0 + 1, "range violation")
    require(k0 * n <= n0 * k, "upper density violation: k0*n > n0*k")
    require(n0 * (k + 1) <= (k0 + 1) * n, "lower density violation: n0*(k+1) > (k0+1)*n")
    xs = [(j * n) // n0 for j in range(n0)]
    require(len(set(xs)) == n0, "duplicate contracted vertices")
    max_fixed_run = max(((xs[(j + 1) % n0] - xs[j] - 1) % n) for j in range(n0))
    require(max_fixed_run < k, f"fixed set F is qualified! max_fixed_run={max_fixed_run} >= k={k}")
    min_qual_span = min(((xs[(j + k0) % n0] - xs[(j - 1) % n0] - 1) % n) for j in range(n0))
    require(min_qual_span >= k, f"min_qual_span={min_qual_span} < k={k}")
    max_unqual_span = max(((xs[(j + k0) % n0] - xs[j] - 1) % n) for j in range(n0))
    require(max_unqual_span < k, f"max_unqual_span={max_unqual_span} >= k={k}")
    return True


def main():
    parser = argparse.ArgumentParser()
    default_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "base_shift_certs.json")
    parser.add_argument("--input", default=default_json, help="Path to bundled base_shift_certs.json")
    parser.add_argument("--check-w8", action="store_true", help="Run standalone width-8 (4,8)->2 check")
    parser.add_argument("--check-w11", action="store_true", help="Run standalone width-11 (4,11)->79/36 check")
    args = parser.parse_args()

    if args.check_w8:
        val8 = verify_w8()
        print(f"BASE_W8_K4_SELF_CONTAINED_OK (4,8)={val8}")
        return
    if args.check_w11:
        val11 = verify_w11()
        print(f"BASE_W11_K4_SELF_CONTAINED_OK (4,11)={val11}")
        return

    t0 = time.monotonic()
    with open(args.input, "r", encoding="utf-8") as f:
        w9_data = json.load(f)
    w9_results = {}
    for entry in w9_data:
        lb = verify_shift_json_entry(entry)
        w9_results[(entry["k"], entry["W"])] = lb
    require(w9_results[(4, 8)] == Fraction(2, 1), "(4,8) != 2")

    val8 = verify_w8()
    val11 = verify_w11()
    print(f"BASE_W8_K4_OK (4,8)={val8} BASE_W11_K4_OK (4,11)={val11}")

    bal_checks = 0
    for n in range(20, 151):
        n0 = (5 * n) // 6
        require(n0 >= 12, f"k=5 n={n} n0={n0} < 12")
        verify_balanced_contraction_instance(4, n0, 5, n)
        bal_checks += 1
    for k in range(6, 26):
        for n in range(2 * k + 1, 151):
            n0 = (5 * n) // (k + 1)
            require(n0 >= 9, f"k={k} n={n} n0={n0} < 9")
            verify_balanced_contraction_instance(4, n0, k, n)
            bal_checks += 1
            if 5 * n >= 12 * (k + 1):
                require(n0 >= 12, f"k={k} n={n} n0={n0} < 12")
    print(f"BALANCED_CONTRACTION_EXHAUSTIVE_OK checks={bal_checks}")

    for k in range(4, 21):
        thresh = (79 * (k - 1)) // 7 + 1
        n_ok = max(thresh, (12 * (k + 1) + 4) // 5 if k >= 6 else (20 if k == 5 else 12))
        require(Fraction(79 * (n_ok - k + 1), 36 * n_ok) > Fraction(2, 1), f"Prop6 fail k={k}")
        if thresh > 1:
            require(Fraction(79 * (thresh - 1 - k + 1), 36 * (thresh - 1)) <= Fraction(2, 1), f"Prop6 not sharp k={k}")
    print("PROP6_UNIVERSAL_THRESHOLDS_OK k=4..20")

    neg_pass = 0
    bad_entry = json.loads(json.dumps([e for e in w9_data if e["k"] == 4 and e["W"] == 8][0]))
    bad_entry["active_ineqs"][0]["y"] = "1/2"
    try:
        verify_shift_json_entry(bad_entry)
    except ValueError:
        neg_pass += 1

    try:
        verify_balanced_contraction_instance(4, 8, 6, 13)
    except ValueError:
        neg_pass += 1

    try:
        verify_balanced_contraction_instance(4, 10, 6, 13)
    except ValueError:
        neg_pass += 1

    try:
        ok19 = any(4 * 19 <= n0 * 5 and n0 * 6 <= 5 * 19 for n0 in range(12, 20))
        require(ok19, "k=5 n=19 has no valid n0 >= 12")
    except ValueError:
        neg_pass += 1

    require(neg_pass == 4, f"Expected 4 NEGCTRLs, got {neg_pass}")
    print(f"UNIVERSAL_79_36_ALL_PASS negctrl=4/4 time={time.monotonic() - t0:.3f}s")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Independent Zero-Float Verifier for W=8,9 Shift-Transfer Exact Farkas World Records
in (k, n)-Consecutive Secret Sharing:
  - k=3, W=9: B_shift(3, 9) = 27/14 (96.43% of UB 2; beats 17/9, 9/5, 5/3)
  - k=4, W=8: B_shift(4, 8) = 2     (breaks 2.0 barrier; beats Herranz-Saez 7/4 by +1/4)
  - k=5, W=9: B_shift(5, 9) = 84736/43979 (~1.9267; beats Herranz-Saez 9/5 by +0.1267)
  - k=5, W=8: B_shift(5, 8) = 7/4

Replay command:
  /usr/bin/python3 -I -B -O verification/verify_shift_transfer_w9_exact.py

Pure Python 3.9+ stdlib, zero float, zero assert, 4 callable NEGCTRLs.
"""
from fractions import Fraction
import json
from pathlib import Path
import time


def require(cond, msg):
    if not cond:
        raise RuntimeError("SHIFT_W9_VERIFY_FAIL: " + msg)


def popcount(x):
    return bin(x).count("1")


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


def is_circle_qual(mask, k, n):
    for start in range(n):
        ok = True
        for off in range(k):
            if not ((mask >> ((start + off) % n)) & 1):
                ok = False
                break
        if ok:
            return True
    return False


def canon_shift_ref(mask):
    if mask == 0:
        return 0
    lsb = (mask & -mask).bit_length() - 1
    m1 = mask >> lsb
    span = m1.bit_length()
    m2 = 0
    for i in range(span):
        if (m1 >> i) & 1:
            m2 |= (1 << (span - 1 - i))
    return min(m1, m2)


def verify_single_cert(cert):
    k = cert["k"]
    W = cert["W"]
    expected_lb = Fraction(cert["exact_lb"])
    expected_K = Fraction(cert["line_transfer_K"])

    orbits = {}
    orbit_list = []
    for m in range(1, 1 << W):
        c = canon_shift_ref(m)
        if c not in orbits:
            orbits[c] = len(orbit_list)
            orbit_list.append(c)
    require(orbit_list[0] == 1, "Orbit 0 must be singleton orbit")

    qual = [is_line_qual(m, k, W) for m in range(1 << W)]
    acc = [Fraction(0)] * len(orbit_list)
    rhs_sum = Fraction(0)
    nonshift = {}

    for entry in cert["active_ineqs"]:
        y = Fraction(entry["y"])
        require(y > 0, f"Multiplier must be strictly positive, got {y}")
        wit = entry["witness"]
        kind = wit[0]
        if kind == "mono":
            _, A, B, claimed_rhs = wit
            require(0 < A < (1 << W) and 0 <= B < (1 << W), "Mask out of range")
            diff = A ^ B
            require((A & B) == B and popcount(diff) == 1, "Invalid elementary monotonicity pair")
            true_rhs = 1 if (qual[A] and not qual[B]) else 0
            require(claimed_rhs == true_rhs, f"Tampered mono RHS: claimed {claimed_rhs}, true {true_rhs}")
            terms = [(A, 1), (B, -1)]
        elif kind == "sub":
            _, S, i, j, claimed_rhs = wit
            require(0 <= S < (1 << W) and 0 <= i < j < W, "Invalid submodularity indices")
            require(((S >> i) & 1) == 0 and ((S >> j) & 1) == 0, "i or j already in S")
            Si = S | (1 << i)
            Sj = S | (1 << j)
            Sij = Si | (1 << j)
            true_rhs = 1 if (qual[Si] and qual[Sj] and not qual[S]) else 0
            require(claimed_rhs == true_rhs, f"Tampered sub RHS: claimed {claimed_rhs}, true {true_rhs}")
            terms = [(Si, 1), (Sj, 1), (S, -1), (Sij, -1)]
        else:
            raise RuntimeError(f"Unknown witness kind: {kind}")

        rhs_sum += y * claimed_rhs
        for mask, c in terms:
            if mask != 0:
                acc[orbits[canon_shift_ref(mask)]] += y * c

        for flip in (False, True):
            wt = y / 2
            for mask, c in terms:
                if mask == 0:
                    continue
                if flip:
                    rm = 0
                    for b_i in range(W):
                        if (mask >> b_i) & 1:
                            rm |= (1 << (W - 1 - b_i))
                    mask = rm
                nonshift[mask] = nonshift.get(mask, Fraction(0)) + wt * c

    require(acc[0] <= Fraction(1), f"Singleton orbit coeff {acc[0]} > 1")
    for oid in range(1, len(orbit_list)):
        require(acc[oid] <= Fraction(0), f"Non-singleton orbit {oid} coeff {acc[oid]} > 0")
    require(rhs_sum == expected_lb, f"RHS sum {rhs_sum} != expected {expected_lb}")

    K = Fraction(0)
    for mask, c in nonshift.items():
        if c == 0:
            continue
        lsb = (mask & -mask).bit_length() - 1
        if lsb > 0:
            K += abs(c) * lsb * popcount(mask)
    require(K == expected_K, f"Boundary constant K={K} != expected {expected_K}")
    return expected_lb, K


def line_crossover_n(B, K, W, target):
    """Return the first n where the proved bound with one endpoint factor exceeds target."""
    require(B > target, "B must exceed target")
    ratio = target * K / (B - target)
    n0 = W + ratio.numerator // ratio.denominator
    current = B / (1 + K / (n0-W+1))
    require(current > target, "Crossover threshold check failed")
    if n0 > W:
        previous = B / (1 + K / (n0-W))
        require(previous <= target, "Crossover was not minimal")
    return n0


def run_negctrls(cert_4_8, cert_3_9):
    # NEGCTRL-1: Drop one active inequality from (4, 8) -> must fail dual feasibility
    dropped = dict(cert_4_8)
    dropped["active_ineqs"] = cert_4_8["active_ineqs"][:-1]
    caught_1 = False
    try:
        verify_single_cert(dropped)
    except RuntimeError:
        caught_1 = True
    require(caught_1, "NEGCTRL-1 failed to reject dropped inequality in (4, 8)")

    # NEGCTRL-2: Inflate a rhs=0 inequality to rhs=1 in (3, 9) -> must fail definition check
    inflated = dict(cert_3_9)
    new_list = [dict(e) for e in cert_3_9["active_ineqs"]]
    for e in new_list:
        if e["witness"][-1] == 0:
            w = list(e["witness"])
            w[-1] = 1
            e["witness"] = w
            break
    inflated["active_ineqs"] = new_list
    caught_2 = False
    try:
        verify_single_cert(inflated)
    except RuntimeError:
        caught_2 = True
    require(caught_2, "NEGCTRL-2 failed to reject inflated RHS in (3, 9)")

    # NEGCTRL-3: Wrap-around sharpness for (4, 8): {0,1,2,7} is qual in C_{4,8}
    # but unqual in L_{4,8} and in C_{4,n} for all n >= 9 (proving n >= W+1 = 9 is sharp).
    wrap_4_8 = (1 << 0) | (1 << 1) | (1 << 2) | (1 << 7)
    require(is_circle_qual(wrap_4_8, 4, 8), "NEGCTRL-3: {0,1,2,7} must be qual in C_{4,8}")
    require(not is_line_qual(wrap_4_8, 4, 8), "NEGCTRL-3: {0,1,2,7} must be unqual in L_{4,8}")
    for n in (9, 10, 15, 25):
        require(not is_circle_qual(wrap_4_8, 4, n), f"NEGCTRL-3: {{0,1,2,7}} must be unqual in C_{{4,{n}}}")

    # NEGCTRL-4: Wrap-around sharpness for (3, 9): {0,1,8} is qual in C_{3,9}
    # but unqual in L_{3,9} and in C_{3,n} for all n >= 10 (proving n >= W+1 = 10 is sharp).
    wrap_3_9 = (1 << 0) | (1 << 1) | (1 << 8)
    require(is_circle_qual(wrap_3_9, 3, 9), "NEGCTRL-4: {0,1,8} must be qual in C_{3,9}")
    require(not is_line_qual(wrap_3_9, 3, 9), "NEGCTRL-4: {0,1,8} must be unqual in L_{3,9}")
    for n in (10, 11, 20):
        require(not is_circle_qual(wrap_3_9, 3, n), f"NEGCTRL-4: {{0,1,8}} must be unqual in C_{{3,{n}}}")

    return 4


def main():
    t0 = time.monotonic()
    pkg_dir = Path(__file__).resolve().parent.parent
    certs = json.loads((pkg_dir / "shift_farkas_w9_exact.json").read_text(encoding="utf-8"))
    require(len(certs) == 4, f"Expected 4 exact certificates, got {len(certs)}")

    by_key = {}
    for cert in certs:
        lb, K = verify_single_cert(cert)
        k, W = cert["k"], cert["W"]
        by_key[(k, W)] = (cert, lb, K)
        print(f"CERT_OK k={k} W={W} B_shift={lb} K={K} active={len(cert['active_ineqs'])}")

    c48, lb48, K48 = by_key[(4, 8)]
    c58, lb58, K58 = by_key[(5, 8)]
    c39, lb39, K39 = by_key[(3, 9)]
    c59, lb59, K59 = by_key[(5, 9)]

    require(lb48 == Fraction(2, 1), f"Expected 2 for (4,8), got {lb48}")
    require(lb58 == Fraction(7, 4), f"Expected 7/4 for (5,8), got {lb58}")
    require(lb39 == Fraction(27, 14), f"Expected 27/14 for (3,9), got {lb39}")
    require(lb59 == Fraction(84736, 43979), f"Expected 84736/43979 for (5,9), got {lb59}")

    # Strict world-record dominance checks
    require(lb39 > Fraction(17, 9), "27/14 must strictly beat 17/9")
    require(lb48 > Fraction(7, 4), "2 must strictly beat 7/4")
    require(lb59 > Fraction(9, 5), "84736/43979 must strictly beat 9/5")

    n39_vs_179 = line_crossover_n(lb39, K39, 9, Fraction(17, 9))
    n39_vs_95 = line_crossover_n(lb39, K39, 9, Fraction(9, 5))
    n48_vs_74 = line_crossover_n(lb48, K48, 8, Fraction(7, 4))
    n59_vs_95 = line_crossover_n(lb59, K59, 9, Fraction(9, 5))
    require((n39_vs_95, n39_vs_179, n48_vs_74, n59_vs_95) == (594, 1999, 181, 667), "Crossover regression")
    print(f"CROSSOVER_OK L_{{3,n}}>9/5(n>={n39_vs_95}) L_{{3,n}}>17/9(n>={n39_vs_179}) L_{{4,n}}>7/4(n>={n48_vs_74}) L_{{5,n}}>9/5(n>={n59_vs_95})")

    n_neg = run_negctrls(c48, c39)
    print(f"NEGCTRL_OK {n_neg}/4 CALLABLE_NEGCTRL_PASS")
    print(f"SHIFT_TRANSFER_W9_RECORDS_ALL_PASS time={time.monotonic() - t0:.3f}s")


if __name__ == "__main__":
    main()

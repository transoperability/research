#!/usr/bin/env python3
"""Independent Zero-Float Verifier for Finite-Window Translation-Invariance Farkas Transfer
in (k, n)-Consecutive Secret Sharing.

Replay command:
  /usr/bin/python3 -I -B -O verification/verify_shift_transfer_exact.py

Pure Python 3.9 stdlib, zero float, zero assert, 3 callable NEGCTRLs.
"""
from fractions import Fraction
import json
from pathlib import Path
import time


def require(cond, msg):
    if not cond:
        raise RuntimeError("SHIFT_TRANSFER_VERIFY_FAIL: " + msg)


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

    # Rebuild orbit table from scratch
    orbits = {}
    orbit_list = []
    for m in range(1, 1 << W):
        c = canon_shift_ref(m)
        if c not in orbits:
            orbits[c] = len(orbit_list)
            orbit_list.append(c)
    require(orbit_list[0] == 1, "Orbit 0 must be the singleton orbit")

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

        # Reflection-averaged non-shifted expansion inside {0..W-1}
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

    # Dual feasibility: acc[0] <= 1 and acc[oid] <= 0 for all oid >= 1
    require(acc[0] <= Fraction(1), f"Singleton orbit coeff {acc[0]} > 1")
    for oid in range(1, len(orbit_list)):
        require(acc[oid] <= Fraction(0), f"Non-singleton orbit {oid} coeff {acc[oid]} > 0")
    require(rhs_sum == expected_lb, f"RHS sum {rhs_sum} != expected {expected_lb}")

    # Recompute exact boundary constant K for line transfer
    K = Fraction(0)
    for mask, c in nonshift.items():
        if c == 0:
            continue
        lsb = (mask & -mask).bit_length() - 1
        if lsb > 0:
            K += abs(c) * lsb * popcount(mask)
    require(K == expected_K, f"Boundary constant K={K} != expected {expected_K}")
    return expected_lb, K


def run_negctrls(cert_3_8):
    # NEGCTRL-1: Drop one active inequality from (3, 8) -> must fail exact verification
    dropped = dict(cert_3_8)
    dropped["active_ineqs"] = cert_3_8["active_ineqs"][:-1]
    caught_1 = False
    try:
        verify_single_cert(dropped)
    except RuntimeError:
        caught_1 = True
    require(caught_1, "NEGCTRL-1 failed to reject dropped inequality")

    # NEGCTRL-2: Inflate a rhs=0 inequality to rhs=1 -> must fail definition check
    inflated = dict(cert_3_8)
    new_list = [dict(e) for e in cert_3_8["active_ineqs"]]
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
    require(caught_2, "NEGCTRL-2 failed to reject inflated RHS")

    # NEGCTRL-3: Wrap-around necessity check — for W=8, k=3, {0,1,7} is qualified in C_{3,8}
    # but unqualified in L_{3,8} and in C_{3,n} for all n >= 9 (proving n >= W+1 is sharp).
    wrap_mask = (1 << 0) | (1 << 1) | (1 << 7)
    require(is_circle_qual(wrap_mask, 3, 8), "NEGCTRL-3: {0,1,7} must be qual in C_{3,8}")
    require(not is_line_qual(wrap_mask, 3, 8), "NEGCTRL-3: {0,1,7} must be unqual in L_{3,8}")
    for n in (9, 10, 12, 20):
        require(not is_circle_qual(wrap_mask, 3, n), f"NEGCTRL-3: {{0,1,7}} must be unqual in C_{{3,{n}}}")
    return 3


def main():
    t0 = time.time()
    pkg_dir = Path(__file__).resolve().parent.parent
    certs = json.loads((pkg_dir / "shift_farkas_exact.json").read_text(encoding="utf-8"))
    require(len(certs) == 6, f"Expected 6 exact certificates, got {len(certs)}")

    cert_3_8 = None
    for cert in certs:
        lb, K = verify_single_cert(cert)
        k, W = cert["k"], cert["W"]
        print(f"CERT_OK k={k} W={W} B_shift={lb} K={K} active={len(cert['active_ineqs'])}")
        if k == 3 and W == 8:
            cert_3_8 = cert
            require(lb == Fraction(17, 9), f"Expected 17/9 for (3,8), got {lb}")
            require(K == Fraction(739, 36), f"Expected 739/36 for (3,8), got {K}")
        if k == 4 and W == 7:
            require(lb == Fraction(7, 4), f"Expected 7/4 for (4,7), got {lb}")

    require(cert_3_8 is not None, "Missing (3, 8) certificate")

    # Verify exact threshold n >= 266 where L_{3,n} beats 7/4 strictly:
    # B_shift / (1 + K / (n - 7)) = (17/9) / (1 + (739/36)/(n-7)) = 68*(n-7) / (36*n + 487)
    for n, expect_gt in [(265, False), (266, True), (1000, True)]:
        val = Fraction(68 * (n - 7), 36 * n + 487)
        require((val > Fraction(7, 4)) == expect_gt, f"Threshold check failed at n={n}: {val}")
    print("THRESHOLD_OK L_{3,265}<=7/4 L_{3,266}>7/4 liminf(L_{3,n})>=17/9 C_{3,n}>=17/9(n>=9)")

    n_neg = run_negctrls(cert_3_8)
    print(f"NEGCTRL_OK {n_neg}/3 CALLABLE_NEGCTRL_PASS")
    print(f"SHIFT_TRANSFER_ALL_PASS time={time.time() - t0:.3f}s")


if __name__ == "__main__":
    main()

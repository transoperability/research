#!/usr/bin/env python3
"""Pure-Python stdlib verifier for WEAK_TILING_PD (arXiv:2611.13593 + 2609.06677)."""

from fractions import Fraction
import json
from pathlib import Path
import sys


def fail(msg: str) -> None:
    print(f"WT_FAIL {msg}")
    sys.exit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def poly_trim(p):
    i = len(p) - 1
    while i > 0 and p[i] == 0:
        i -= 1
    return p[: i + 1]


def poly_exact_div_monic(num, den):
    """Divide integer poly `num` by monic integer poly `den`, returning (quotient, remainder)."""
    num = poly_trim(num[:])
    den = poly_trim(den)
    check(den[-1] == 1, f"divisor not monic: {den[-1]}")
    dn = len(num) - 1
    dd = len(den) - 1
    if dn < dd:
        return [0], num
    q = [0] * (dn - dd + 1)
    r = num[:]
    for k in range(dn - dd, -1, -1):
        coeff = r[k + dd]
        if coeff != 0:
            q[k] = coeff
            for j in range(dd + 1):
                r[k + j] -= coeff * den[j]
    return poly_trim(q), poly_trim(r)


_PHI_CACHE = {1: [-1, 1]}


def cyclotomic_poly(n: int):
    """Exact monic integer polynomial Phi_n(X) via X^n - 1 = prod_{d|n} Phi_d(X)."""
    if n in _PHI_CACHE:
        return _PHI_CACHE[n]
    cur = [-1] + [0] * (n - 1) + [1]  # X^n - 1
    for d in range(1, n):
        if n % d == 0:
            cur, rem = poly_exact_div_monic(cur, cyclotomic_poly(d))
            check(rem == [0], f"non-exact cyclotomic recursion at n={n}, d={d}")
    _PHI_CACHE[n] = cur
    return cur


def poly_is_divisible_by_phi(P_int, d: int) -> bool:
    phi = cyclotomic_poly(d)
    _, rem = poly_exact_div_monic(P_int, phi)
    return rem == [0]


def normalized_set_complements(tile, modulus):
    """Enumerate all exact covers whose translates include the tile itself."""
    masks = [sum(1 << ((a + shift) % modulus) for a in tile)
             for shift in range(modulus)]
    covering_shifts = [[shift for shift, mask in enumerate(masks) if mask >> r & 1]
                       for r in range(modulus)]
    full = (1 << modulus) - 1

    def search(covered, shifts):
        if covered == full:
            yield tuple(sorted(shifts))
            return
        choices = min(
            ([shift for shift in covering_shifts[r] if not covered & masks[shift]]
             for r in range(modulus) if not covered >> r & 1),
            key=len,
        )
        for shift in choices:
            yield from search(covered | masks[shift], (*shifts, shift))

    return set(search(masks[0], (0,)))


def verify_farkas_dual(A_set, M: int, vec, lam_int) -> int:
    """Verify exact integer Farkas certificate: sum b_eq * lam == 0 and A_eq^T * lam <= vec."""
    check(len(lam_int) == M + 1, f"bad dual length {len(lam_int)} != {M+1}")
    # b_eq = [1] + [1]*M
    b_dot_lam = sum(lam_int)
    check(b_dot_lam == 0, f"nonzero Farkas objective bound: {b_dot_lam}")
    # Compute (A_eq^T * lam)[y] = lam[0]*(y==0) + sum_{a in A_set} lam[1 + ((a + y) % M)]
    # Wait: conv[z, y] = count of a in A_set with (z - a) % M == y <=> z == (a + y) % M
    max_slack = 0
    for y in range(M):
        lhs = lam_int[0] if y == 0 else 0
        for a in A_set:
            z = (a + y) % M
            lhs += lam_int[1 + z]
        rhs = vec[y]
        check(lhs <= rhs, f"Farkas violation at y={y}: lhs={lhs} > rhs={rhs}")
        max_slack = max(max_slack, rhs - lhs)
    return max_slack


def verify_remark_25_posctrl():
    """Verify arXiv:2611.13593 Remark 2.5: {0,3} in Z_6 weak complement f = (1, 3/4, 1/4, 0, 1/4, 3/4)."""
    A = [0, 3]
    f = [Fraction(1), Fraction(3, 4), Fraction(1, 4), Fraction(0), Fraction(1, 4), Fraction(3, 4)]
    for z in range(6):
        s = sum(f[(z - a) % 6] for a in A)
        check(s == 1, f"Remark 2.5 convolution failed at z={z}: {s}")
    # 4 * F(X) in Z[X]: [4, 3, 1, 0, 1, 3] -> Phi_2, Phi_3 both divide F (meaning F fails T1 since F(1)=3 < 2*3=6)
    P4 = [4, 3, 1, 0, 1, 3]
    check(poly_is_divisible_by_phi(P4, 2) and poly_is_divisible_by_phi(P4, 3), "Remark 2.5 missing Phi_2/Phi_3")
    check(poly_exact_div_monic(P4, cyclotomic_poly(6))[1] == [6], "Remark 2.5 order-6 remainder")


def main():
    wit_path = Path(__file__).resolve().parent.parent / "witnesses" / "musica_wt_witnesses.json"
    with wit_path.open() as fh:
        wit = json.load(fh)

    verify_remark_25_posctrl()

    # 1. POSCTRL: E5 (M=30) 4 integer Farkas duals
    e5 = wit["E5_M30"]
    E5 = e5["E5"]
    cos6_30 = [2, 1, -1, -2, -1, 1] * 5
    sin6_30 = [0, 1, 1, 0, -1, -1] * 5
    verify_farkas_dual(E5, 30, [-x for x in cos6_30], e5["duals"]["cos6_neg"])
    verify_farkas_dual(E5, 30, cos6_30, e5["duals"]["cos6_pos"])
    verify_farkas_dual(E5, 30, [-x for x in sin6_30], e5["duals"]["sin6_neg"])
    verify_farkas_dual(E5, 30, sin6_30, e5["duals"]["sin6_pos"])

    # 2. Theorem 1: Non-Rigid Tan-Zhang C180 (18 distinct 0/1 tiling complements, yet Phi_6 = 0 forced!)
    c180 = wit["C180"]
    C = c180["C"]
    M180 = 180
    check(len(C) == 30 and len(set(C)) == 30, "bad C180")
    # Check C180 mask polynomial cyclotomic signature: S_C = {4, 5, 9}, unsupported Phi_6, Phi_2/3 absent
    C_poly = [1 if i in C else 0 for i in range(M180)]
    for d in (4, 5, 9, 6):
        check(poly_is_divisible_by_phi(C_poly, d), f"C180 missing Phi_{d}")
    for d in (2, 3):
        check(not poly_is_divisible_by_phi(C_poly, d), f"C180 should not vanish at Phi_{d}")
    # Check C180 is aperiodic: shifting by any 1 <= s < 180 does not preserve C
    C_set = set(C)
    for s in range(1, M180):
        check({(x + s) % M180 for x in C} != C_set, f"C180 periodic with shift {s}")

    comps = c180["complements_found"]
    check(len(comps) == 18, f"expected 18 distinct complements on C180, got {len(comps)}")
    comp_tuples = set()
    for D in comps:
        check(len(D) == 6 and len(set(D)) == 6 and 0 in D, f"bad complement size: {D}")
        comp_tuples.add(tuple(sorted(D)))
        sums = [0] * M180
        for a in C:
            for b in D:
                sums[(a + b) % M180] += 1
        check(all(v == 1 for v in sums), f"complement {D} does not tile C180")
    check(len(comp_tuples) == len(comps), "duplicate complements found")
    check(normalized_set_complements(C, M180) == comp_tuples, "incomplete normalized complement list")

    cos6_180 = [2, 1, -1, -2, -1, 1] * 30
    sin6_180 = [0, 1, 1, 0, -1, -1] * 30
    verify_farkas_dual(C, M180, [-x for x in cos6_180], c180["duals"]["cos6_neg"])
    verify_farkas_dual(C, M180, cos6_180, c180["duals"]["cos6_pos"])
    verify_farkas_dual(C, M180, [-x for x in sin6_180], c180["duals"]["sin6_neg"])
    verify_farkas_dual(C, M180, sin6_180, c180["duals"]["sin6_pos"])

    # 3. Theorem 2: A900 = 5 * C180 exact dichotomy (NPD 3-prime failure vs PD forced T2)
    a900 = wit["A900"]
    A = a900["A"]
    B = a900["B"]
    M900 = 900
    check(sorted(A) == sorted(5 * x for x in C), "A900 != 5 * C180")
    sums9 = [0] * M900
    for a in A:
        for b in B:
            sums9[(a + b) % M900] += 1
    check(all(v == 1 for v in sums9), "A900 (+) B900 != Z_900")
    A_poly = [1 if i in A else 0 for i in range(M900)]
    for d in (4, 9, 25, 6, 30):
        check(poly_is_divisible_by_phi(A_poly, d), f"A900 missing Phi_{d}")
    for d in (2, 3, 5):
        check(not poly_is_divisible_by_phi(A_poly, d), f"A900 should not vanish at Phi_{d}")

    # Verify exact rational witness f900 (scaled by denom=30)
    denom = a900["denom"]
    check(denom == 30, f"unexpected denom {denom}")
    fnum = [0] * M900
    for k_str, val in a900["f900_num"].items():
        k = int(k_str)
        check(0 <= k < M900 and val > 0, f"invalid witness entry ({k}, {val})")
        fnum[k] = val
    check(fnum[0] == denom, f"f900(0) != 1: {fnum[0]}/{denom}")
    for z in range(M900):
        conv_z = sum(fnum[(z - a) % M900] for a in A)
        check(conv_z == denom, f"1_A900 * f900 != 1 at z={z}: {conv_z}/{denom}")
    check(sum(fnum) == 30 * denom, f"mass mismatch: {sum(fnum)}")

    # Any extra prime must divide P(1)=900; degree bounds its power.
    orders = []
    for prime in (2, 3, 5):
        power = prime
        while power - power // prime <= M900 - 1:
            orders.append(power)
            power *= prime
    signature = {d for d in orders if poly_is_divisible_by_phi(fnum, d)}
    check(len(orders) == 20 and signature == {2, 3, 5}, "ordinary prime-power signature")
    check(sum(v > 0 for v in fnum) == 246 and set(fnum) == {0, 2, 3, 4, 30},
          "witness support and coefficients")
    check(fnum[3] == 4, "witness coefficient at residue 3")
    check(poly_exact_div_monic(fnum, cyclotomic_poly(6))[1] == [-180],
          "unexpected order-6 remainder")
    check(poly_exact_div_monic(fnum, cyclotomic_poly(30))[1] ==
          [0, 180, 180, 120, 60, -60, -120, -60],
          "unexpected order-30 remainder")

    print(
        f"WT_PASS c180_comps={len(comps)} c180_duals=4/4 "
        f"a900_nz={len(a900['f900_num'])} a900_denom={denom} "
        f"T1_checked={len(orders)} T2_fail=6,30 all_complements=18/18 order6=-6"
    )


if __name__ == "__main__":
    main()

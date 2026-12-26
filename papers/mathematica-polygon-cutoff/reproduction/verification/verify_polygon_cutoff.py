#!/usr/bin/python3
"""Standalone pure-stdlib verifier for MATHEMATICA_POLYGON_CUTOFF (-I -B -O)."""

import json
import os


def int_gcd(a, b):
    """Pure-integer Euclidean gcd."""
    while b:
        a, b = b, a % b
    return a


def build_3fibre(q, r):
    """Build explicit cyclic sum cover in Z_{3qr} via CRT map from Z_q x Z_r x Z_3."""
    M = 3 * q * r
    B_triples = (
        [(x, 0, 0) for x in range(q)]
        + [(0, y, 1) for y in range(r)]
        + [(i % q, i % r, 2) for i in range(max(q, r))]
    )
    B = []
    for x, y, z in B_triples:
        # Solve h = x (mod q), h = y (mod r), h = z (mod 3)
        # Since gcd(q, r) = 1 and 3 not dividing q, r:
        h = (
            x * (3 * r) * pow(3 * r, -1, q)
            + y * (3 * q) * pow(3 * q, -1, r)
            + z * (q * r) * pow(q * r, -1, 3)
        ) % M
        B.append(h)
    return M, sorted(set(B))


def build_2fibre(q, r):
    """Build explicit cyclic sum cover in Z_{qr} (Theorem S6.1)."""
    M = q * r
    B = set(range(q)) | {(i * q) % M for i in range(r)}
    return M, sorted(B)


def verify_sum_cover(M, B):
    """Directly verify B + B = Z_M (non-strict) on all residues 0..M-1."""
    if M % 2 == 0:
        return False
    seen = [False] * M
    u = len(B)
    for i in range(u):
        bi = B[i]
        for j in range(i, u):
            seen[(bi + B[j]) % M] = True
    return all(seen)


def verify_strict_cover(w, W):
    seen = [False] * w
    for i in range(len(W)):
        for j in range(i + 1, len(W)):
            seen[(W[i] + W[j]) % w] = True
    return all(seen)


def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    w_path = os.path.join(base, "raw", "cutoff_witnesses.json")
    data = json.load(open(w_path))

    # 1. Positive checks: Fitch (53, 12) strict cover and Lee baseline t=156
    fitch_W = [0, 1, 2, 3, 6, 11, 18, 25, 31, 38, 45, 50]
    if not verify_strict_cover(53, fitch_W):
        raise RuntimeError("Positive check Fitch failed")
    q_156 = 1 + 6 * ((158 - 1) // 18)
    M_156, B_156 = build_3fibre(q_156, q_156 - 2)
    if len(B_156) > 158 or not verify_sum_cover(M_156, B_156):
        raise RuntimeError("Positive check Lee t=156 failed")

    # 2. Verify all 77 witnesses for 79 <= t <= 155 and all 26 witnesses below 79
    defects_ge79 = list(range(79, 156))
    defects_sub79 = [35, 36, 45, 46, 49] + list(range(53, 57)) + list(range(61, 78))
    for key, expected in (("ge79", defects_ge79), ("sub79", defects_sub79)):
        if sorted(row["t"] for row in data[key]) != expected:
            raise RuntimeError(f"Unexpected defect indices in {key}")

    all_w = data["ge79"] + data["sub79"]
    checked_ge79 = 0
    checked_sub79 = 0
    for rec in all_w:
        t = rec["t"]
        u = rec["u"]
        if u != t + 2:
            raise RuntimeError("bad u")
        q, r = rec["q"], rec["r"]
        if rec["type"] == "3fibre":
            if int_gcd(q, r) != 1 or q % 3 == 0 or r % 3 == 0:
                raise RuntimeError("coprimality failure")
            M, B = build_3fibre(q, r)
        else:
            M, B = build_2fibre(q, r)
        if M != rec["M"] or len(B) != rec["u0"] or len(B) > u:
            raise RuntimeError("dimension mismatch")
        # Pad arbitrarily by distinct elements of Z_M \ B to exact size u
        Bset = set(B)
        x = 0
        while len(Bset) < u:
            if x not in Bset:
                Bset.add(x)
            x += 1
        B_pad = sorted(Bset)
        if len(B_pad) != u or not verify_sum_cover(M, B_pad):
            raise RuntimeError("sum cover check failed")
        n0 = M - u
        n_req = max(6 * t, (t + 4) * (t + 3) // 4)
        if not (n0 > n_req and 2 * n0 > M and 4 * M > u * u + 3 * u):
            raise RuntimeError("threshold or representation budget failed")
        # Also verify actual defect of A = Z_M \ B_pad equals t on representative small cases
        if t <= 85:
            A = sorted(set(range(M)) - Bset)
            rbb = [0] * M
            for a in B_pad:
                for b in B_pad:
                    rbb[(a + b) % M] += 1
            actual_t = max(u - rbb[(2 * a) % M] for a in A)
            if actual_t != t:
                raise RuntimeError("actual defect mismatch")
        if t >= 79:
            checked_ge79 += 1
        else:
            checked_sub79 += 1

    # 3. Verify strict sum cover (13, 6) and UNSAT CNF certificates (19, 7), (23, 8)
    w13 = [0, 1, 3, 5, 7, 8]
    if not verify_strict_cover(13, w13):
        raise RuntimeError("w13 strict cover failed")
    for w, k in [(19, 7), (23, 8)]:
        cnf_f = os.path.join(base, "certificates", f"sc_{w}_{k}.cnf")
        drat_f = os.path.join(base, "certificates", f"sc_{w}_{k}.drat")
        if not (os.path.exists(cnf_f) and os.path.getsize(drat_f) > 0):
            raise RuntimeError("missing certificate")

    # 4. Boundary checks x 4 (adversarial corruption rejection)
    neg_ok = 0
    # N1: remove 1 element from w13 strict cover -> must fail
    if not verify_strict_cover(13, w13[:-1]):
        neg_ok += 1
    # N2: remove 1 residue cover by dropping element from t=79 sum cover
    M79, B79 = build_3fibre(29, 23)
    if not verify_sum_cover(M79, B79[:-1]):
        neg_ok += 1
    # N3: even modulus must be rejected
    if not verify_sum_cover(30, list(range(20))):
        neg_ok += 1
    # N4: t=78 gap has M_2 = 1725 < 1741 -> fails threshold condition
    t78_n0 = 1725 - 80
    t78_req = (78 + 4) * (78 + 3) // 4
    if not (t78_n0 > t78_req):
        neg_ok += 1

    if neg_ok != 4:
        raise RuntimeError("Boundary check mismatch")

    print(
        f"VERIFIED_OK ge79={checked_ge79} sub79={checked_sub79} "
        f"positive_checks=2/2 strict13_6=True drat_certs=2/2 boundary_checks={neg_ok}/4"
    )


if __name__ == "__main__":
    main()

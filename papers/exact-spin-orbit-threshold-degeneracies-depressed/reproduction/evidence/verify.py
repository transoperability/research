#!/usr/bin/env python3
"""Pure-integer verifier for exact spin-orbit threshold degeneracies (k_0 in {1, 2, 3})."""

import json
from pathlib import Path


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += v
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] -= v
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_scale(a, s):
    return [x * s for x in a]


def poly_eval(a, x):
    acc = 0
    for c in reversed(a):
        acc = acc * x + c
    return acc


def poly_deriv(a):
    if len(a) <= 1:
        return [0]
    return [i * a[i] for i in range(1, len(a))]


def pseudo_rem_neg(a, b):
    """Division-free negated pseudo-remainder of integer polynomials a by b."""
    r = list(a)
    db = len(b) - 1
    lb = b[-1]
    while len(r) >= len(b) and not (len(r) == 1 and r[0] == 0):
        dr = len(r) - 1
        shift = dr - db
        lr = r[-1]
        lb2 = lb * lb
        r = poly_scale(r, lb2)
        sub_term = poly_scale(([0] * shift) + b, lr * lb)
        r = poly_sub(r, sub_term)
    return poly_scale(r, -1)


def sturm_count(p, lo, hi):
    """Count distinct real roots of squarefree integer polynomial p in (lo, hi]."""
    seq = [p, poly_deriv(p)]
    while len(seq[-1]) > 1:
        nxt = pseudo_rem_neg(seq[-2], seq[-1])
        if len(nxt) == 1 and nxt[0] == 0:
            break
        seq.append(nxt)

    def sign_changes(x):
        vals = [poly_eval(s, x) for s in seq]
        signs = [1 if v > 0 else (-1 if v < 0 else 0) for v in vals if v != 0]
        cnt = 0
        for i in range(len(signs) - 1):
            if signs[i] != signs[i + 1]:
                cnt += 1
        return cnt

    return sign_changes(lo) - sign_changes(hi)


def cleared_quintic(c, n0, L, S, nu, Cphi):
    """Return integer scale D_tot > 0, scaled D_tot * P(lambda), and reduced Q_{6-k_0}."""
    L0, L1, L2 = L
    S0, S1, S2 = S
    DL = L0 * L1 * L2
    w2_num = 3 * Cphi * (
        c[0] * c[0] * n0[0] * L1 * L2
        + c[1] * c[1] * n0[1] * L0 * L2
        + c[2] * c[2] * n0[2] * L0 * L1
    )
    G = [3 * nu[j] * (L[j] - 3 * S[j]) for j in range(3)]
    F = [[G[j], S[j]] for j in range(3)]
    A_num = [
        27 * c[0] * c[0] * n0[0] * nu[0] * Cphi * L1 * L2,
        27 * c[1] * c[1] * n0[1] * nu[1] * Cphi * L0 * L2,
        27 * c[2] * c[2] * n0[2] * nu[2] * Cphi * L0 * L1,
    ]
    term0 = poly_mul([w2_num, 0, DL], poly_mul(F[0], poly_mul(F[1], F[2])))
    term1 = poly_scale(poly_mul(F[1], F[2]), A_num[0] * S0)
    term2 = poly_scale(poly_mul(F[0], F[2]), A_num[1] * S1)
    term3 = poly_scale(poly_mul(F[0], F[1]), A_num[2] * S2)
    P_scaled = poly_add(term0, poly_add(term1, poly_add(term2, term3)))
    D_tot = DL * S0 * S1 * S2

    k0 = sum(1 for g in G if g == 0)
    kp = sum(1 for g in G if g > 0)
    km = sum(1 for g in G if g < 0)
    zmult = 0
    while zmult < len(P_scaled) and P_scaled[zmult] == 0:
        zmult += 1
    Q_scaled = P_scaled[zmult:]
    return D_tot, P_scaled, Q_scaled, zmult, k0, kp, km, w2_num, DL, G, A_num


def verify_case(reg):
    """Evaluate a single regime and return (passed_checks, failed_checks, record)."""
    D_tot, P_scaled, Q_scaled, zmult, k0, kp, km, w2_num, DL, G, A_num = cleared_quintic(
        reg["c"], reg["n0"], reg["L"], reg["S"], reg["nu"], reg["Cphi"]
    )
    checks = 0
    fails = 0

    # 1. Exact threshold counts (k_+, k_0, k_-) and zero-root multiplicity k_0 - 1
    checks += 1
    if (kp, k0, km) != reg["tuple"]:
        fails += 1
    checks += 1
    expected_zmult = k0 - 1 if k0 >= 1 else 0
    if zmult != expected_zmult:
        fails += 1
    checks += 1
    if len(Q_scaled) - 1 != 6 - k0:
        fails += 1

    # 2. Q(0) != 0 and exact sign (-1)^{k_-}
    q0 = poly_eval(Q_scaled, 0)
    expected_q0_sign = -1 if (km % 2 == 1) else 1
    checks += 1
    if q0 == 0 or (q0 > 0 and expected_q0_sign < 0) or (q0 < 0 and expected_q0_sign > 0):
        fails += 1

    # 3. Sturm root counts on (-1000, 0] and (0, 1000]
    neg_roots = sturm_count(Q_scaled, -1000, 0)
    pos_roots = sturm_count(Q_scaled, 0, 1000)
    tot_roots = neg_roots + pos_roots
    checks += 3
    if neg_roots != reg["expected_neg"]:
        fails += 1
    if pos_roots != reg["expected_pos"]:
        fails += 1
    if tot_roots != reg["expected_neg"] + reg["expected_pos"]:
        fails += 1

    # 4. Sign-change brackets for every real root of Q_{6-k_0}
    bracket_ok = True
    for lo, hi in reg["brackets"]:
        v_lo = poly_eval(Q_scaled, lo)
        v_hi = poly_eval(Q_scaled, hi)
        if v_lo * v_hi >= 0:
            bracket_ok = False
    checks += 1
    if not bracket_ok or len(reg["brackets"]) != tot_roots:
        fails += 1

    rec = {
        "D_tot": D_tot,
        "tuple": [kp, k0, km],
        "zero_mult": zmult,
        "deg_Q": len(Q_scaled) - 1,
        "Q_scaled_asc": Q_scaled,
        "Q0_scaled": q0,
        "neg_real_roots": neg_roots,
        "pos_real_roots": pos_roots,
        "brackets": reg["brackets"],
    }
    return checks, fails, rec


def run():
    regimes = [
        {
            "name": "T1_2_1_0",
            "c": (1, -4, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 18),
            "S": (1, 3, 4),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (2, 1, 0),
            "expected_neg": 3,
            "expected_pos": 0,
            "brackets": [(-8, -7), (-5, -4), (-1, 0)],
        },
        {
            "name": "T2_1_1_1",
            "c": (1, -4, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 9),
            "S": (1, 3, 4),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (1, 1, 1),
            "expected_neg": 2,
            "expected_pos": 1,
            "brackets": [(-20, -4), (-4, 0), (0, 10)],
        },
        {
            "name": "T3_0_1_2",
            "c": (1, -4, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 9),
            "S": (1, 5, 4),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (0, 1, 2),
            "expected_neg": 1,
            "expected_pos": 2,
            "brackets": [(-20, 0), (0, 2), (2, 10)],
        },
        {
            "name": "T4_1_2_0",
            "c": (2, -5, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 18),
            "S": (1, 4, 4),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (1, 2, 0),
            "expected_neg": 2,
            "expected_pos": 0,
            "brackets": [(-20, -4), (-4, 0)],
        },
        {
            "name": "T5_0_2_1",
            "c": (2, -5, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 9),
            "S": (1, 4, 4),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (0, 2, 1),
            "expected_neg": 1,
            "expected_pos": 1,
            "brackets": [(-20, 0), (0, 10)],
        },
        {
            "name": "T6_0_3_0",
            "c": (2, -5, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 9),
            "S": (1, 4, 3),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (0, 3, 0),
            "expected_neg": 1,
            "expected_pos": 0,
            "brackets": [(-20, 0)],
        },
    ]

    pos_checks = 0
    pos_fails = 0
    out = {}
    for reg in regimes:
        c_cnt, f_cnt, rec = verify_case(reg)
        pos_checks += c_cnt
        pos_fails += f_cnt
        out[reg["name"]] = rec

    # Negative controls: deliberately invalid expectations must trigger nonzero failures
    neg_controls = [
        # NC1: k_0=0 non-threshold baseline (should fail tuple=(2,1,0) and zero_mult)
        {
            "name": "NC1_non_threshold_k0_0",
            "c": (1, -4, 3),
            "n0": (1, 1, 1),
            "L": (2, 16, 34),
            "S": (1, 7, 11),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (2, 1, 0),
            "expected_neg": 3,
            "expected_pos": 0,
            "brackets": [(-8, -7), (-5, -4), (-1, 0)],
        },
        # NC2: Wrong zero-root multiplicity claim on T4 (claiming 2 neg + 1 pos instead of 0 pos)
        {
            "name": "NC2_wrong_pos_count_T4",
            "c": (2, -5, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 18),
            "S": (1, 4, 4),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (1, 2, 0),
            "expected_neg": 2,
            "expected_pos": 1,
            "brackets": [(-20, -4), (-4, 0)],
        },
        # NC3: Invalid sign-change bracket on T6 (positive interval has no root)
        {
            "name": "NC3_invalid_bracket_T6",
            "c": (2, -5, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 9),
            "S": (1, 4, 3),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (0, 3, 0),
            "expected_neg": 1,
            "expected_pos": 0,
            "brackets": [(0, 10)],
        },
        # NC4: Wrong tuple claim on T6 (claiming (0,2,1) instead of (0,3,0))
        {
            "name": "NC4_wrong_tuple_T6",
            "c": (2, -5, 3),
            "n0": (1, 1, 1),
            "L": (3, 12, 9),
            "S": (1, 4, 3),
            "nu": (1, 1, 1),
            "Cphi": 10,
            "tuple": (0, 2, 1),
            "expected_neg": 1,
            "expected_pos": 0,
            "brackets": [(-20, 0)],
        },
    ]

    neg_rejected = 0
    for nc in neg_controls:
        _, f_cnt, _ = verify_case(nc)
        if f_cnt > 0:
            neg_rejected += 1

    neg_total = len(neg_controls)
    total_fails = pos_fails + (neg_total - neg_rejected)

    witness_path = Path(__file__).resolve().parent.joinpath("witnesses.json")
    witness_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"pos_checks={pos_checks} pos_fails={pos_fails} "
        f"neg_rejected={neg_rejected}/{neg_total} total_fails={total_fails} "
        f"T6_Q0={out['T6_0_3_0']['Q0_scaled']}"
    )


if __name__ == "__main__":
    run()

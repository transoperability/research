#!/usr/bin/env python3
"""Independent integer-only verification of Proposition 3, its 39 maximizers,
and constraint-sensitivity bounds for (112,109,67) in AG(7,3)."""

def eval_scenario(u_max=45, v_max=45, use_diag=True, offdiag_limit=None):
    if offdiag_limit is None:
        offdiag_limit = {}
    feasible = 0
    best_f = -10**9
    maximizers = []
    for u0 in range(min(67, u_max) + 1):
        for u1 in range(min(67 - u0, u_max) + 1):
            u2 = 67 - u0 - u1
            if u2 > u_max:
                continue
            u = (u0, u1, u2)
            for v0 in range(min(109, v_max) + 1):
                for v1 in range(min(109 - v0, v_max) + 1):
                    v2 = 109 - v0 - v1
                    if v2 > v_max:
                        continue
                    v = (v0, v1, v2)
                    ok = True
                    for i in range(3):
                        for j in range(3):
                            if (i + j) % 3 == 0:
                                if use_diag and u[i] + v[j] > 90:
                                    ok = False
                                    break
                            else:
                                lim = offdiag_limit.get((i, j), 67)
                                if lim is not None and u[i] + v[j] > lim:
                                    ok = False
                                    break
                        if not ok:
                            break
                    if not ok:
                        continue
                    feasible += 1
                    p0 = u[0] * v[0] + u[1] * v[2] + u[2] * v[1]
                    fval = 3 * p0 - 7303
                    if fval > best_f:
                        best_f = fval
                        maximizers = [(u, v)]
                    elif fval == best_f:
                        maximizers.append((u, v))
    return feasible, best_f, maximizers


def verify_algebraic_bound():
    for x in range(37, 46):
        for y in range(32, x + 1):
            z = 109 - x - y
            if z < 0 or z > y:
                continue
            lhs4 = 4 * (67 * x - (x - y) * y - (y - z) * (x + y - 67))
            f4 = 3 * x * x - 168 * x + 109 * 109
            rhs4 = f4 + 2 * (134 - 3 * x) * (y - z) - (y - z) * (y - z)
            if lhs4 != rhs4:
                raise ValueError(f"Algebraic identity mismatch at {(x, y, z)}")
    for x in range(37, 45):
        f4 = 3 * x * x - 168 * x + 109 * 109
        disc = 4 * 2599 - f4 - (134 - 3 * x) * (134 - 3 * x)
        if disc < 95:
            raise ValueError(f"Discriminant below 95 at x={x}: {disc}")


def main():
    fails = []

    verify_algebraic_bound()

    b_feas, b_max, b_maxs = eval_scenario(u_max=45, v_max=45, use_diag=True)
    if not (b_feas == 36729 and b_max == 494 and len(b_maxs) == 39 and 56 * b_max == 27664):
        fails.append("Baseline mismatch")
    print(f"[BASELINE] feasible={b_feas} max_F={b_max} maximizers={len(b_maxs)} 56*max={56 * b_max}")

    d_feas, d_max, d_maxs = eval_scenario(u_max=45, v_max=45, use_diag=False)
    if not (d_feas == 36729 and d_max == 494 and len(d_maxs) == 39):
        fails.append("Drop-diagonals mismatch")
    print(f"[DROP-DIAG] feasible={d_feas} max_F={d_max} maximizers={len(d_maxs)}")

    r1_feas, r1_max, r1_maxs = eval_scenario(u_max=45, v_max=45, use_diag=True, offdiag_limit={(0, 1): 68})
    if not (r1_max == 530 and 56 * r1_max == 29680):
        fails.append("Offdiag-68 mismatch")
    print(f"[OFFDIAG-68] feasible={r1_feas} max_F={r1_max} 56*max={56 * r1_max} sample={r1_maxs[0]}")

    od_feas, od_max, od_maxs = eval_scenario(u_max=45, v_max=45, use_diag=True, offdiag_limit={(1, 1): None})
    if not (od_feas == 66379 and od_max == 1742 and 56 * od_max == 97552):
        fails.append("Drop-offdiag mismatch")
    print(f"[DROP-OFFDIAG] feasible={od_feas} max_F={od_max} 56*max={56 * od_max} sample={od_maxs[0]}")

    v1_feas, v1_max, v1_maxs = eval_scenario(u_max=45, v_max=46, use_diag=True)
    if not (v1_feas == 38445 and v1_max == 566 and 56 * v1_max == 31696):
        fails.append("v_ub-46 mismatch")
    print(f"[V-UB-46] feasible={v1_feas} max_F={v1_max} maximizers={len(v1_maxs)} 56*max={56 * v1_max} sample={v1_maxs[0]}")

    vr_feas, vr_max, vr_maxs = eval_scenario(u_max=45, v_max=109, use_diag=True)
    if not (vr_feas == 41064 and vr_max == 1106 and len(vr_maxs) == 6 and 56 * vr_max == 61936):
        fails.append("Drop-v_ub mismatch")
    print(f"[DROP-V-UB] feasible={vr_feas} max_F={vr_max} maximizers={len(vr_maxs)} 56*max={56 * vr_max} sample={vr_maxs[0]}")

    if fails:
        raise SystemExit(f"FAILED: {fails}")
    print("ALL_PROP3_SENSITIVITY_VERIFIED")


if __name__ == "__main__":
    main()

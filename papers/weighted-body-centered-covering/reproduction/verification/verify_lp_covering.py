from fractions import Fraction
import sys


def lp_branch_l(w, t, p):
    total = Fraction(0, 1)
    for wi, ti in zip(w, t):
        total = total + wi * (ti ** p)
    return total * Fraction(1, 2 ** p)


def lp_branch_u(w, t, p):
    total = Fraction(0, 1)
    for wi, ti in zip(w, t):
        total = total + wi * ((Fraction(1, 1) - ti) ** p)
    return total * Fraction(1, 2 ** p)


def phi_pair(t, p):
    # Returns (u = t^p - (1-t)^p, Phi_p(u) = t^p + (1-t)^p)
    a = t ** p
    b = (Fraction(1, 1) - t) ** p
    return a - b, a + b


def check_phi_strict_convexity():
    pts = [Fraction(k, 12) for k in range(13)]
    checked = 0
    for p in (2, 3, 4, 5):
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                for k in range(j + 1, len(pts)):
                    u1, f1 = phi_pair(pts[i], p)
                    u2, f2 = phi_pair(pts[j], p)
                    u3, f3 = phi_pair(pts[k], p)
                    # Cross-multiplied strict convexity:
                    # f2 * (u3 - u1) < f1 * (u3 - u2) + f3 * (u2 - u1)
                    lhs = f2 * (u3 - u1)
                    rhs = f1 * (u3 - u2) + f3 * (u2 - u1)
                    if not (u1 < u2 < u3 and lhs < rhs):
                        raise RuntimeError(f"Convexity failed at p={p}, {i},{j},{k}")
                    checked += 1
    return checked


def check_l1_boundary():
    tuples = [
        (1, 1, 1),
        (1, 2, 3),
        (2, 3, 5),
        (3, 4, 27),
        (5, 6, 6, 10, 10),
        (1, 1, 1, 1, 10),
    ]
    checked = 0
    for w_int in tuples:
        w = [Fraction(x, 1) for x in w_int]
        W = sum(w, Fraction(0, 1))
        # Center t = 1/2 gives L1 = U1 = W/4
        t_mid = [Fraction(1, 2)] * len(w)
        if lp_branch_l(w, t_mid, 1) != W * Fraction(1, 4):
            raise RuntimeError("L1 midpoint mismatch")
        if lp_branch_u(w, t_mid, 1) != W * Fraction(1, 4):
            raise RuntimeError("U1 midpoint mismatch")
        # Perturb first two coordinates while preserving sum w_i t_i = W/2
        eps = Fraction(1, 8)
        t_pert = list(t_mid)
        t_pert[0] = t_pert[0] + eps * w[1] * Fraction(1, (w[0] + w[1]).numerator)
        t_pert[1] = t_pert[1] - eps * w[0] * Fraction(1, (w[0] + w[1]).numerator)
        if lp_branch_l(w, t_pert, 1) != W * Fraction(1, 4):
            raise RuntimeError("L1 hyperplane invariance failed")
        if lp_branch_u(w, t_pert, 1) != W * Fraction(1, 4):
            raise RuntimeError("U1 hyperplane invariance failed")
        checked += 1
    return checked


def check_p3_exact_witnesses():
    # Witness 1: w = (3, 4, 27), W = 34, w_3 = 27 > 17 = W/2
    w1 = [Fraction(3, 1), Fraction(4, 1), Fraction(27, 1)]
    t_a = [Fraction(1, 1), Fraction(1, 1), Fraction(1, 3)]
    t_b = [Fraction(0, 1), Fraction(0, 1), Fraction(2, 3)]
    la, ua = lp_branch_l(w1, t_a, 3), lp_branch_u(w1, t_a, 3)
    lb, ub = lp_branch_l(w1, t_b, 3), lp_branch_u(w1, t_b, 3)
    if not (la == Fraction(1, 1) and ua == Fraction(1, 1) and lb == Fraction(1, 1) and ub == Fraction(1, 1)):
        raise RuntimeError("p=3 exact rational witness (3,4,27) failed")

    # Grid check on {0, 1/6, ..., 1}^3 (343 points) for w=(3,4,27)
    grid_vals = [Fraction(k, 6) for k in range(7)]
    grid_checked = 0
    for t0 in grid_vals:
        for t1 in grid_vals:
            for t2 in grid_vals:
                t = (t0, t1, t2)
                val = min(lp_branch_l(w1, t, 3), lp_branch_u(w1, t, 3))
                if val > Fraction(1, 1):
                    raise RuntimeError(f"Grid exceeded R_3^3=1 at {t}: {val}")
                grid_checked += 1

    # Negative control: center t=(1/2, 1/2, 1/2) is strictly below R_3^3 = 1
    t_mid = [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]
    mid_val = min(lp_branch_l(w1, t_mid, 3), lp_branch_u(w1, t_mid, 3))
    if not (mid_val == Fraction(17, 32) and mid_val < Fraction(1, 1)):
        raise RuntimeError("p=3 center negative control failed")

    # Witness 2: w = (1, 1, 1), W = 3, R_3^3 = 9/64
    w2 = [Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)]
    t_u = [Fraction(1, 1), Fraction(1, 2), Fraction(0, 1)]
    lu, uu = lp_branch_l(w2, t_u, 3), lp_branch_u(w2, t_u, 3)
    if not (lu == Fraction(9, 64) and uu == Fraction(9, 64)):
        raise RuntimeError("p=3 unweighted (1,1,1) failed")
    for t0 in grid_vals:
        for t1 in grid_vals:
            for t2 in grid_vals:
                t = (t0, t1, t2)
                val = min(lp_branch_l(w2, t, 3), lp_branch_u(w2, t, 3))
                if val > Fraction(9, 64):
                    raise RuntimeError(f"Grid exceeded R_3^3=9/64 at {t}: {val}")
                grid_checked += 1

    # Witness 3: Partition witness w = (2, 3, 5), W = 10, R_3^3 = W/16 = 5/8
    w3 = [Fraction(2, 1), Fraction(3, 1), Fraction(5, 1)]
    t_p = [Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)]
    if lp_branch_l(w3, t_p, 3) != Fraction(5, 8) or lp_branch_u(w3, t_p, 3) != Fraction(5, 8):
        raise RuntimeError("p=3 partition (2,3,5) failed")

    return grid_checked


def main():
    conv_checked = check_phi_strict_convexity()
    l1_checked = check_l1_boundary()
    grid_checked = check_p3_exact_witnesses()
    print(
        f"LP_COVERING_PASS phi_triples={conv_checked} "
        f"l1_instances={l1_checked} p3_grid_points={grid_checked} "
        f"witnesses=3/3"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

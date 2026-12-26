"""Exact rational verifier for convex averaging of two correlated estimators
and second-moment growth of additive error chains.

Runs with stdlib only (python3 -I -S -B -W error). Read and print only.
Supports --negative to verify that injected algebraic mutations are caught.
"""
from fractions import Fraction as F
from itertools import product
import sys


def risk(u, v, lam):
    return sum(((1 - lam) * x + lam * y) ** 2 for x, y in zip(u, v)) / len(u)


def moments(u, v):
    a = sum(x * x for x in u) / len(u)
    b = sum(y * y for y in v) / len(v)
    c = sum(x * y for x, y in zip(u, v)) / len(u)
    return a, b, c


def optimal_weight(a, b, c):
    d = a + b - 2 * c
    if d == 0:
        return F(0), d
    raw = (a - c) / d
    lam = min(F(1), max(F(0), raw))
    return lam, d


def run_checks(mutation=None):
    n_pairs = 0
    n_interior = 0
    n_boundary = 0
    n_degenerate = 0
    n_grid_checks = 0
    n_penalty_gen = 0
    n_penalty_int = 0

    for vals in product(map(F, range(-2, 3)), repeat=4):
        u, v = vals[:2], vals[2:]
        a, b, c = moments(u, v)
        lam_star, d = optimal_weight(a, b, c)
        r_star = risk(u, v, lam_star)

        if d < 0 or not (0 <= lam_star <= 1):
            raise ValueError(("domain violation", vals, d, lam_star))

        strict_gain = r_star < min(a, b)
        cond_iff = (c <= min(a, b)) if mutation == "iff_le" else (c < min(a, b))
        if strict_gain != cond_iff:
            raise ValueError(("strict-gain iff violation", vals, r_star, a, b, c))

        if d == 0:
            if not (r_star == a == b == c):
                raise ValueError(("degenerate violation", vals))
            n_degenerate += 1
        else:
            if 0 < lam_star < 1:
                c_sq = 2 * c * c if mutation == "interior_risk_2c2" else c * c
                if r_star != (a * b - c_sq) / d:
                    raise ValueError(("interior risk formula mismatch", vals))
                if a - r_star != (a - c) ** 2 / d:
                    raise ValueError(("gain over U mismatch", vals))
                if b - r_star != (b - c) ** 2 / d:
                    raise ValueError(("gain over V mismatch", vals))
                n_interior += 1
            else:
                n_boundary += 1

            grad_at_star = 2 * ((c - a) + d * lam_star)
            for i in range(21):
                lam = F(i, 20)
                r_lam = risk(u, v, lam)
                if r_lam != a + 2 * (c - a) * lam + d * lam * lam:
                    raise ValueError(("quadratic expansion mismatch", vals, lam))
                gap = r_lam - r_star
                expected_gap = d * (lam - lam_star) ** 2 + grad_at_star * (lam - lam_star)
                if gap != expected_gap or gap < d * (lam - lam_star) ** 2:
                    raise ValueError(("optimality gap mismatch", vals, lam))
                n_grid_checks += 1

            if a + b > 0:
                lam_ind = a / (a + b)
                r_ind = risk(u, v, lam_ind)
                diff = lam_ind - lam_star
                expected_pen = d * diff * diff + grad_at_star * diff
                if r_ind - r_star != expected_pen:
                    raise ValueError(("penalty identity mismatch", vals))
                n_penalty_gen += 1
                if 0 < lam_star < 1:
                    mult = 2 if mutation == "double_penalty" else 1
                    closed = mult * (c * c * (b - a) * (b - a)) / ((a + b) * (a + b) * d)
                    if r_ind - r_star != closed:
                        raise ValueError(("closed interior penalty mismatch", vals))
                    n_penalty_int += 1

        n_pairs += 1

    # Explicit shared-noise counterexample: U in {-1,1}, V = 2U
    u_ex, v_ex = (F(-1), F(1)), (F(-2), F(2))
    a_ex, b_ex, c_ex = moments(u_ex, v_ex)
    lam_ex, d_ex = optimal_weight(a_ex, b_ex, c_ex)
    lam_ind_ex = a_ex / (a_ex + b_ex)
    r_ind_ex = risk(u_ex, v_ex, lam_ind_ex)
    r_opt_ex = risk(u_ex, v_ex, lam_ex)
    if (a_ex, b_ex, c_ex, d_ex) != (1, 4, 2, 1):
        raise ValueError("counterexample moments")
    if lam_ex != 0 or r_opt_ex != 1:
        raise ValueError("counterexample optimum")
    if lam_ind_ex != F(1, 5) or r_ind_ex != F(36, 25):
        raise ValueError("counterexample independent risk")

    # Additive chain examples (t = 2, 3; unit variance per step)
    z = (F(-1), F(1))
    mz = lambda seq: sum(x * x for x in seq) / len(seq)
    same2 = tuple(x + x for x in z)
    opp2 = tuple(x - x for x in z)
    same3 = tuple(x + x + x for x in z)
    alt3 = tuple(x - x + x for x in z)
    if mz(same2) != 4 or mz(opp2) != 0:
        raise ValueError("t=2 chain extremes")
    if mz(same3) != 9 or mz(alt3) != 1:
        raise ValueError("t=3 chain extremes")

    # Uncorrelated t=2 two-point orthogonal increments: (1,1,-1,-1) and (1,-1,1,-1)
    e1 = (F(1), F(1), F(-1), F(-1))
    e2 = (F(1), F(-1), F(1), F(-1))
    orth2 = tuple(x + y for x, y in zip(e1, e2))
    if mz(orth2) != 2:
        raise ValueError("t=2 orthogonal chain")

    print("CHECK PASS")
    print(f"pairs={n_pairs} interior={n_interior} boundary={n_boundary} degenerate={n_degenerate}")
    print(f"grid_checks={n_grid_checks} penalty_gen_checks={n_penalty_gen} penalty_int_checks={n_penalty_int}")
    print(f"shared_noise: a={a_ex} b={b_ex} c={c_ex} D={d_ex} lam_opt={lam_ex} R_opt={r_opt_ex} lam_ind={lam_ind_ex} R_ind={r_ind_ex}")
    print(f"chains: t2_same={mz(same2)} t2_orth={mz(orth2)} t2_opp={mz(opp2)} t3_same={mz(same3)} t3_alt={mz(alt3)}")


def main():
    args = sys.argv[1:]
    if not args:
        run_checks()
        return
    if args == ["--negative"]:
        mutations = ["double_penalty", "interior_risk_2c2", "iff_le"]
        caught = 0
        for m in mutations:
            try:
                run_checks(mutation=m)
            except ValueError as exc:
                caught += 1
                print(f"CAUGHT {m}: {exc.args[0]}")
        print(f"NEGATIVE CONTROL SUMMARY: {caught}/{len(mutations)} mutations caught")
        sys.exit(1 if caught == len(mutations) else 2)
    sys.stderr.write(f"Unknown argument(s): {' '.join(args)}\nUsage: verify_cross_moment.py [--negative]\n")
    sys.exit(2)


if __name__ == "__main__":
    main()

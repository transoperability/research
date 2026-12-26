"""Exact stdlib verifier for monotone comparative statics of optimal helping effort
with W_rho(x) = rho * (F(x)/8) + G(x)."""

from fractions import Fraction as Q
from itertools import product
import sys


def verify(negative_check=False):
    # 1. Exhaustive discrete check: X = {0,1,2,3}, F strictly increasing with steps in {1,2,3},
    # G in {-2..2}^4, rho in {0/8, 1/8, ..., 8/8}, normalization F_tilde(x) = F(x) / 8.
    domain = (0, 1, 2, 3)
    rhos = tuple(Q(i, 8) for i in range(9))
    n_sets = 0
    n_ties = 0
    for steps in product((1, 2, 3), repeat=3):
        f_vals = (0, steps[0], steps[0] + steps[1], steps[0] + steps[1] + steps[2])
        for g_vals in product((-2, -1, 0, 1, 2), repeat=4):
            prev_max = None
            for rho in rhos:
                w_vals = [rho * Q(a, 8) + b for a, b in zip(f_vals, g_vals)]
                w_max = max(w_vals)
                maximizers = [i for i in domain if w_vals[i] == w_max]
                if negative_check and rho == Q(1, 2):
                    maximizers = [3]
                if prev_max is not None and prev_max > min(maximizers):
                    raise ValueError(f"ordering failed: {f_vals} {g_vals} {rho} {prev_max} {maximizers}")
                if len(maximizers) > 1:
                    n_ties += 1
                prev_max = max(maximizers)
                n_sets += 1

    # 2. Convexity of parameter interval supporting a fixed maximizer x*
    # Checked on a discrete sample with weakly increasing check:
    # if x* in argmax W_{rho1} and argmax W_{rho2}, then x* in argmax W_rho for rho in [rho1, rho2].
    n_interval = 0
    for steps in ((1, 1, 1), (1, 2, 3), (3, 1, 2)):
        f_vals = (0, steps[0], steps[0] + steps[1], steps[0] + steps[1] + steps[2])
        for g_vals in ((0, 0, 0, 0), (0, -1, -2, -3), (0, 0, -1, -2), (0, -1, -1, -1)):
            opt_sets = {}
            for rho in rhos:
                w_vals = [rho * Q(a, 8) + b for a, b in zip(f_vals, g_vals)]
                w_max = max(w_vals)
                opt_sets[rho] = {i for i in domain if w_vals[i] == w_max}
            for x_star in domain:
                supporting = [rho for rho in rhos if x_star in opt_sets[rho]]
                if len(supporting) >= 2:
                    lo, hi = supporting[0], supporting[-1]
                    for rho in rhos:
                        if lo <= rho <= hi:
                            if x_star not in opt_sets[rho]:
                                raise ValueError("interval convexity failed")
                            n_interval += 1

    # 3. Smooth worked examples on [0, 1] with F(x) = x, F_tilde(x) = x / 8
    n_smooth = 0
    for rho in rhos:
        for j in range(17):
            x = Q(j, 16)
            # Quadratic cost G(x) = -x^2 / 16 => unique optimum x* = rho
            w_opt = rho * rho / 8 - rho * rho / 16
            w_x = rho * x / 8 - x * x / 16
            if w_opt - w_x != (rho - x) ** 2 / 16:
                raise ValueError("quadratic identity failed")
            if w_opt < w_x:
                raise ValueError("quadratic optimality failed")
            # Linear cost G(x) = -x / 4 => boundary optimum x* = 0 for every rho in [0, 1]
            if rho * x / 8 - x / 4 > 0:
                raise ValueError("boundary saturation failed")
            n_smooth += 1

    # 4. Counterexample when F is only weakly increasing: F = (0, 0, 1, 1), G = (0, 0, 0, 0)
    # At rho = 0, argmax = {0,1,2,3} (includes x1=1); at rho = 1, argmax = {2,3} (includes x2=2, ok);
    # with F = (0, 1, 1, 2) and G = (0, 0, 0, 0): at rho = 0, x1=3 maximizes W_0 while at rho=1/8, x2=3.
    # Direct reversal example: F = (0, 1, 1, 2), G = (0, 0, 0, -1):
    # At rho=0, argmax={0,1,2} (contains x1=2); at rho=1/8, argmax={1,2} (contains x2=1) => x1 > x2!
    f_weak = (0, 1, 1, 2)
    g_weak = (0, 0, 0, -1)
    w0 = [Q(0) * Q(a, 8) + b for a, b in zip(f_weak, g_weak)]
    w1 = [Q(1, 8) * Q(a, 8) + b for a, b in zip(f_weak, g_weak)]
    m0 = {i for i in domain if w0[i] == max(w0)}
    m1 = {i for i in domain if w1[i] == max(w1)}
    if not (2 in m0 and 1 in m1 and max(m0) > min(m1)):
        raise ValueError("weakly increasing F counterexample failed")

    # 5. Uniform-paternity cousin probabilities rho = (1, p, p, p^2) for p in {0, 1/4, 1/2, 3/4, 1}
    for num in range(5):
        p = Q(num, 4)
        probs = (Q(1), p, p, p * p)
        if not (probs[3] <= probs[2] <= probs[1] <= probs[0]):
            raise ValueError("cousin probability order failed")

    # 6. Two-point heterogeneous-cost criterion (X={0,1}, F(x)=x, rho1 < rho2):
    # Some maximizers satisfy x1 > x2 iff rho1/8 + Delta_{rho1} >= 0 >= rho2/8 + Delta_{rho2}.
    # Also confirm counterexample: G_{rho1}(x) = -x, G_{rho2}(x) = -2x => M(rho1) = M(rho2) = {0}.
    n_two_pt = 0
    for r1_i in range(9):
        r1 = Q(r1_i, 8)
        for r2_i in range(r1_i + 1, 9):
            r2 = Q(r2_i, 8)
            for d1_n in range(-4, 5):
                d1 = Q(d1_n, 2)
                for d2_n in range(-4, 5):
                    d2 = Q(d2_n, 2)
                    w1_0, w1_1 = Q(0), r1 / 8 + d1
                    w2_0, w2_1 = Q(0), r2 / 8 + d2
                    m1_set = [x for x, w in ((0, w1_0), (1, w1_1)) if w == max(w1_0, w1_1)]
                    m2_set = [x for x, w in ((0, w2_0), (1, w2_1)) if w == max(w2_0, w2_1)]
                    has_rev = any(x1 > x2 for x1 in m1_set for x2 in m2_set)
                    cond = (r1 / 8 + d1 >= 0) and (0 >= r2 / 8 + d2)
                    if has_rev != cond:
                        raise ValueError("two-point criterion mismatch")
                    n_two_pt += 1
            # Counterexample check: rise in marginal cost = 1 >= (r2 - r1)/8, yet no reversal
            ce_m1 = [x for x, w in ((0, Q(0)), (1, r1 / 8 - 1)) if w == max(Q(0), r1 / 8 - 1)]
            ce_m2 = [x for x, w in ((0, Q(0)), (1, r2 / 8 - 2)) if w == max(Q(0), r2 / 8 - 2)]
            if ce_m1 != [0] or ce_m2 != [0]:
                raise ValueError("two-point counterexample failed")

    print("COUSIN_EFFORT_PASS")
    print(f"exact_argmax_sets={n_sets}; ties={n_ties}")
    print(f"interval_convexity_checks={n_interval}")
    print(f"smooth_quadratic_and_boundary_comparisons={n_smooth}")
    print(f"weak_F_counterexample: m0={sorted(m0)}, m1={sorted(m1)}")
    print(f"two_point_criterion_checks={n_two_pt}; counterexample_M={{0}}")


if __name__ == "__main__":
    verify(negative_check=("--negative-check" in sys.argv))

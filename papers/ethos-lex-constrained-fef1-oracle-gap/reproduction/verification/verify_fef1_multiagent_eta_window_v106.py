from fractions import Fraction as F


def check(cond, msg="verification failed"):
    if not cond:
        raise RuntimeError(msg)


def inv(x):
    return x ** -1


def run_multiagent_eta_case(n, m, a, d):
    k = m - 3 * n
    check(k >= 3 * n + 1, "m must be >= 6n + 1")
    eta = F(a, d)
    check(0 < a and (m - 1) * a < d, "eta must be in (0, 1/(m-1))")
    # Lower endpoint condition: (1 - eta)^2 < (k - 1)/k
    check((d - a) ** 2 * k < (k - 1) * d ** 2, "eta below lower window endpoint")

    v_q = d * d
    v_g0 = k * d * (d - a)
    v_g1 = k * (d - a) ** 2
    v_g2 = k * a * (d - a) + 1

    # 1. Shrinking deletes g_{i,2}
    check(v_g2 < v_g1, "g2 not smaller than g1")

    # 2. First oracle offer {g_{i,1}, g_{i,2}} is >= (1 - eta) * OPT(Q)
    opt_q = k * v_q
    check(v_g1 + v_g2 == v_g0 + 1, "g1+g2 identity failed")
    check((v_g1 + v_g2) * d >= (d - a) * opt_q, "first oracle offer invalid")

    # 3. OPT(Q U {g_{i,0}, g_{i,2}}) == opt_q
    check(v_g2 < v_q, "g2 >= v_q would break OPT")
    check(v_g0 < opt_q, "g0 >= opt_q")
    check(v_g0 * d == (d - a) * opt_q, "g0 exact (1-eta)*OPT failed")

    # 4. Coupled Algorithm 1 (theta = 1 - eta) halts at {g_{i,1}} and fails FEF1 for all n agents
    theta_coupled = F(d - a, d)
    check(theta_coupled * v_g0 == v_g1, "coupled halting condition failed")
    coupled_fef1_gap = (k - 1) * v_q - v_g1
    check(coupled_fef1_gap > 0, "coupled FEF1 gap not positive")

    # 5. Decoupled Algorithm 1 adopts {g_{i,0}} and halts with FEF1 + (1 - 1/(m-1))-FEFx
    theta_dec = F(m - 2, m - 1) * inv(theta_coupled)
    check(theta_dec < 1, "theta_dec >= 1")
    check(theta_dec * v_g0 > v_g1, "decoupled upgrade condition failed")
    check(v_g0 > theta_dec * (v_g0 + 1), "decoupled halting condition failed")

    dec_fef1_margin = v_g0 - (k - 1) * v_q
    check(dec_fef1_margin > 0, "decoupled FEF1 margin not positive")
    check(v_g0 * (m - 1) > (m - 2) * opt_q, "decoupled FEFx failed")

    return coupled_fef1_gap, dec_fef1_margin


def main():
    # Test multi-agent continuous eta-window across n in {1,2,3,4} and multiple m >= 6n+1
    case_count = 0
    for n in (1, 2, 3, 4):
        for m_off in (1, 2, 4):
            m = 6 * n + m_off
            # Generate 4 rational eta = a/d in (1 - sqrt((k-1)/k), 1/(m-1))
            # Note 1/m is always inside the window, as are m/(m^2 - 1), (2m-1)/(2m*(m-1)), etc.
            candidates = [
                (1, m),
                (m, m * m - 1),
                (2 * m - 1, 2 * m * (m - 1)),
                (3 * m - 2, 3 * m * (m - 1)),
            ]
            for a, d in candidates:
                gap, margin = run_multiagent_eta_case(n, m, a, d)
                check(gap > 0 and margin > 0)
                case_count += 1

    # Negative control 1: m = 6n at eta = 1/m fails coupled FEF1 gap > 0
    neg1 = False
    try:
        run_multiagent_eta_case(2, 12, 1, 12)
    except RuntimeError:
        neg1 = True
    check(neg1, "neg_ctrl_m6n unexpectedly passed")

    # Negative control 2: eta = 1/(m-1) violates open upper bound
    neg2 = False
    try:
        run_multiagent_eta_case(2, 13, 1, 12)
    except RuntimeError:
        neg2 = True
    check(neg2, "neg_ctrl_upper_eta unexpectedly passed")

    print(f"MULTIAGENT_ETA_WINDOW_PASS cases={case_count} neg_ctrl=2")


if __name__ == "__main__":
    main()

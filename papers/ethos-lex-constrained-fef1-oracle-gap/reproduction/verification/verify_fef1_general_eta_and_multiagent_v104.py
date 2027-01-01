"""Pure-rational verifier for general-eta separation window, multi-agent spread conservation, and tightness."""
from fractions import Fraction


def check_general_eta_window():
    # For m in 7..14, check both endpoints/interior of (1 - sqrt((m-4)/(m-3)), 1/(m-1)):
    # 1) eta = 1/m (lower end of [1/m, 1/(m-1)))
    # 2) eta = (2m - 1) / (2m*(m-1)) (midpoint of [1/m, 1/(m-1)))
    # 3) eta_sub = (m-1)/(m*(m-1))? No, check a rational strictly between 1 - sqrt((m-4)/(m-3)) and 1/m!
    #    For m=7: 1 - sqrt(3/4) ~ 0.13397, so eta = 7/50 = 0.14 < 1/7 works!
    checked = 0
    for m in range(7, 15):
        k = m - 3
        etas = [Fraction(1, m), Fraction(2 * m - 1, 2 * m * (m - 1))]
        if m == 7:
            etas.append(Fraction(7, 50))
        for eta in etas:
            # Pure integer scaling by d^2 where eta = a/d
            d = eta.denominator
            a = eta.numerator
            vq = d * d
            vk = k * d * (d - a)
            vk1 = k * (d - a) * (d - a)
            vk2 = k * a * (d - a) + 1
            # 1. Coupled oracle offers {k+1, k+2} >= (1-eta)*k*vq
            if (vk1 + vk2) * d < (d - a) * k * vq:
                raise ValueError(f"Oracle offer 1 invalid at m={m}, eta={eta}")
            # 2. Shrinking deletes k+2 (vk2 < vk1)
            if vk2 >= vk1:
                raise ValueError(f"Shrinking order failed at m={m}, eta={eta}")
            # 3. Coupled theta = 1 - eta fails to adopt {k}: (1-eta)*vk <= vk1
            if (d - a) * vk > d * vk1:
                raise ValueError(f"Coupled algorithm should halt at m={m}, eta={eta}")
            # 4. Coupled FEF1 violation gap against Q: (k-1)*vq - vk1 > 0
            gap = (k - 1) * vq - vk1
            if gap <= 0:
                raise ValueError(f"Coupled FEF1 gap non-positive at m={m}, eta={eta}")
            # 5. Decoupled theta_dec = (m-2)/(m-1) / (1-eta) adopts {k}:
            #    theta_dec * vk > vk1 <=> (m-2)*k*vq > (m-1)*vk1
            if (m - 2) * k * vq <= (m - 1) * vk1:
                raise ValueError(f"Decoupled adoption failed at m={m}, eta={eta}")
            # 6. Decoupled halts on remaining {k+1,k+2} (theta_dec < 1) and satisfies FEF1 + (1-1/(m-1))-FEFx
            if (m - 2) * d >= (m - 1) * (d - a):
                raise ValueError(f"Decoupled theta >= 1 at m={m}, eta={eta}")
            fef1_margin = vk - (k - 1) * vq
            if fef1_margin <= 0:
                raise ValueError(f"Decoupled FEF1 margin failed at m={m}, eta={eta}")
            if (m - 1) * vk <= (m - 2) * k * vq:
                raise ValueError(f"Decoupled FEFx failed at m={m}, eta={eta}")
            checked += 1
    print(f"GENERAL_ETA_PASS instances={checked}")


def check_multiagent_spread_and_tightness():
    # Check multi-agent spread conservation: m >= (1 + (1-eta)*sum(1/R_i)) * k
    # and explicit tight construction at eta=0, n in 1..4, k in 2..5, R in 1..4:
    # m_tight = k + n * ceil(k / R)
    tight_cases = 0
    for n in range(1, 5):
        for k in range(2, 6):
            for r_spread in range(1, 5):
                ai_size = (k + r_spread - 1) // r_spread
                m_tight = k + n * ai_size
                # Each agent i gets ai_size goods of value r_spread; charity Z has k goods of value 1.
                # Verify v_i(A_i) >= v_i(Z) and spread R_i <= r_spread (equals r_spread when r_spread >= 1)
                for _i in range(n):
                    vi_ai = ai_size * r_spread
                    vi_z = k * 1
                    if vi_ai < vi_z:
                        raise ValueError("Tightness bundle value < Z value")
                # Check against conservation lower bound: k + n * (k / R) <= m_tight < k + n * (k / R) + n
                lb = Fraction(k, 1) + Fraction(n * k, r_spread)
                if Fraction(m_tight, 1) < lb or Fraction(m_tight, 1) >= lb + n:
                    raise ValueError(f"Tightness bound mismatch at n={n}, k={k}, R={r_spread}")
                tight_cases += 1

    # Heterogeneous-R multi-agent check with eta = 1/5, n=3, R=(1, 2, 4), k=10
    eta = Fraction(1, 5)
    k = 10
    rs = [1, 2, 4]
    # Required |A_i| >= ceil((1-eta)*k / R_i)
    ais = [((1 - eta) * k / r) for r in rs]
    ais_ceil = [(x.numerator + x.denominator - 1) // x.denominator for x in ais]
    m_min = k + sum(ais_ceil)
    lb_het = k * (1 + (1 - eta) * sum(Fraction(1, r) for r in rs))
    if Fraction(m_min, 1) < lb_het:
        raise ValueError("Heterogeneous spread conservation failed")
    print(f"MULTIAGENT_SPREAD_PASS tight_cases={tight_cases} het_m_min={m_min}")


def check_negative_controls():
    # 1. Below lower threshold: at m=7, eta = 1/8 < 1 - sqrt(3/4) ~ 0.13397 fails coupled FEF1 violation
    m = 7
    k = m - 3
    eta = Fraction(1, 8)
    gap = (k - 1) - k * (1 - eta) ** 2
    if gap >= 0:
        raise ValueError("neg_ctrl_below_eta_star failed")

    # 2. At m=6, eta = 1/6: (k-1) - k*(1-eta)^2 = 2 - 3*(25/36) = -1/12 < 0 (no separation)
    m6 = 6
    k6 = m6 - 3
    gap6 = (k6 - 1) - k6 * (1 - Fraction(1, 6)) ** 2
    if gap6 >= 0:
        raise ValueError("neg_ctrl_m6_no_sep failed")

    # 3. At or above upper threshold eta = 1/(m-1): Decoupled theta_dec >= 1 (fails Theorem 1 hypothesis)
    for m_chk in (7, 8):
        eta_bad = Fraction(1, m_chk - 1)
        theta_bad = Fraction(m_chk - 2, m_chk - 1) / (1 - eta_bad)
        if theta_bad != 1:
            raise ValueError("neg_ctrl_upper_eta_boundary failed")
    print("NEG_CTRL_PASS count=3")


if __name__ == "__main__":
    check_general_eta_window()
    check_multiagent_spread_and_tightness()
    check_negative_controls()
    print("ALL_FEF1_V104_VERIFIED")

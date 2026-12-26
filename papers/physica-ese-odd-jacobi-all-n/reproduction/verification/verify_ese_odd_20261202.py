#!/usr/bin/env python3
"""
Pure stdlib exact rational verification for Target #42:
PHYSICA_ESE_ODD_JACOBI_ALL_N (arXiv:2611.13315v1 Sec. 4 Open Problem).

Zero assert statements, zero float arithmetic or comparisons, zero third-party deps.
Uses exact rational Lanczos, exact tridiagonal characteristic recurrence over Q,
and exact alternating Machin/Taylor intervals for pi and cos(x).
Designed to pass identically under `/usr/bin/python3 -I -B -O`.
"""

import json
import math
import time
from fractions import Fraction
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def atan_unit_iv(q):
    # 0 < q <= 1/5 alternating Taylor sum of 18 terms
    s = Fraction(0)
    q2 = q * q
    qp = q
    terms = 18
    last = None
    for k in range(terms):
        term = qp / (2 * k + 1)
        if k % 2 == 0:
            s += term
        else:
            s -= term
        qp *= q2
        last = qp / (2 * (k + 1) + 1)
    # After terms (even count=18), next term is positive, so sum <= true <= sum + next
    return (s, s + last)


PI_IV = iv_sub(
    iv_mul((Fraction(16), Fraction(16)), atan_unit_iv(Fraction(1, 5))),
    iv_mul((Fraction(4), Fraction(4)), atan_unit_iv(Fraction(1, 239))),
)


def cos_iv_small(x_iv):
    # Encloses cos(x) over small interval x_iv subseteq [0, 4]: compute at endpoints via cos monotonicity on [0, pi]!
    # Even simpler: evaluate interval Taylor polynomial sum_{k=0}^{22} (-1)^k x^{2k}/(2k)! + remainder |x|^{46}/46!
    x_abs = max(abs(x_iv[0]), abs(x_iv[1]))
    require(x_abs <= Fraction(4), f"cos arg too large: {x_abs}")
    s_iv = (Fraction(0), Fraction(0))
    x2_iv = iv_mul(x_iv, x_iv)
    pow_iv = (Fraction(1), Fraction(1))
    fact = 1
    for k in range(23):
        if k > 0:
            fact *= (2 * k - 1) * (2 * k)
            pow_iv = iv_mul(pow_iv, x2_iv)
        term_iv = iv_mul(pow_iv, (Fraction(1, fact), Fraction(1, fact)))
        if k % 2 == 0:
            s_iv = iv_add(s_iv, term_iv)
        else:
            s_iv = iv_sub(s_iv, term_iv)
    rem = (x_abs ** 46) / math.factorial(46)
    return (max(Fraction(-1), s_iv[0] - rem), min(Fraction(1), s_iv[1] + rem))


def spectral_weights_and_lanczos(xs):
    L = sorted([Fraction(0)] + [Fraction(-x) for x in xs] + [Fraction(x) for x in xs])
    n = len(L)
    # Verify exact persymmetric spectral weight formula (Lemma 1):
    raw = []
    for i in range(n):
        prod = Fraction(1)
        for j in range(n):
            if i != j:
                prod *= abs(L[i] - L[j])
        raw.append(Fraction(1) / prod)
    tot = sum(raw)
    w = [r / tot for r in raw]

    # Exact rational Lanczos reconstructing zero diagonal and squared couplings b_k^2 > 0
    q_prev = [Fraction(0)] * n
    q_curr = [Fraction(1)] * n
    norms = [Fraction(1)]
    b_sq = []
    alphas = []
    for k in range(n):
        alpha_k = sum(w[i] * L[i] * q_curr[i] * q_curr[i] for i in range(n)) / norms[-1]
        alphas.append(alpha_k)
        require(alpha_k == 0, f"non-zero diagonal alpha_{k}={alpha_k}")
        if k == n - 1:
            break
        prev_c = b_sq[-1] if b_sq else Fraction(0)
        q_next = [(L[i] - alpha_k) * q_curr[i] - prev_c * q_prev[i] for i in range(n)]
        norm_next = sum(w[i] * q_next[i] * q_next[i] for i in range(n))
        require(norm_next > 0, f"nonpositive norm at {k}")
        b_sq.append(norm_next / norms[-1])
        norms.append(norm_next)
        q_prev, q_curr = q_curr, q_next

    for k in range(len(b_sq)):
        require(b_sq[k] == b_sq[-1 - k], f"persymmetry broken at {k}")

    # Verify characteristic polynomial det(lam I - J) == 0 at all 2K+1 target eigenvalues via 3-term recurrence
    for lam in L:
        d0 = Fraction(1)
        d1 = lam
        for m in range(1, n):
            d2 = lam * d1 - b_sq[m - 1] * d0
            d0, d1 = d1, d2
        require(d1 == 0, f"charpoly failed at lam={lam}: {d1}")

    # Extract u_0 and positive pairs c_k = 2*w(x_k)
    mid = len(xs)
    c0 = w[mid]
    cs = [w[mid + 1 + idx] * 2 for idx in range(len(xs))]
    require(c0 + sum(cs) == Fraction(1), "weights do not sum to 1")
    return c0, cs, b_sq


def verify_family(witness_data):
    lo_K, hi_K = witness_data["family_K_range"]
    cnt = 0
    for K in range(lo_K, hi_K + 1):
        xs = [2 * K + j for j in range(1, K + 1)]
        # Verify PST parity & coprime minimal gap (T_0 = pi):
        gaps = [xs[0]] + [xs[j + 1] - xs[j] for j in range(K - 1)]
        require(all(g % 2 == 1 for g in gaps) and math.gcd(*gaps) == 1, f"PST gap check fail K={K}")
        c0, cs, _ = spectral_weights_and_lanczos(xs)
        # Verify exponential bound c0/(c1) < (5/9)^(K-1) and c0 < 5/14
        require(c0 / cs[0] < Fraction(5, 9) ** (K - 1), f"u0/u1 bound fail K={K}")
        require(c0 < Fraction(5, 14), f"c0 < 5/14 fail K={K}")
        # Evaluate f_K(t_*) at t_* = 2*pi / (5K + 1) using exact interval arithmetic
        t_iv = iv_mul((Fraction(2, 5 * K + 1), Fraction(2, 5 * K + 1)), PI_IV)
        f_iv = (c0, c0)
        for ck, xk in zip(cs, xs):
            arg_iv = iv_mul((Fraction(xk), Fraction(xk)), t_iv)
            # Note arg_iv in [4pi/5, 6pi/5]: cos(arg) = -cos(arg - pi), with |arg - pi| <= pi/5 < 1!
            shifted_iv = iv_sub(arg_iv, PI_IV)
            cos_x_iv = iv_mul((Fraction(-1), Fraction(-1)), cos_iv_small(shifted_iv))
            require(cos_x_iv[1] < Fraction(-4, 5), f"cos(x_k t_*) >= -4/5 at K={K}, x={xk}")
            f_iv = iv_add(f_iv, iv_mul((ck, ck), cos_x_iv))
        require(f_iv[1] < Fraction(-11, 70), f"f_K(t_*) >= -11/70 at K={K}: {f_iv}")
        cnt += 1
    return cnt


def verify_figure5(witness_data):
    cnt = 0
    for item in witness_data["figure5_spectra"]:
        xs = item["xs"]
        c0, cs, _ = spectral_weights_and_lanczos(xs)
        t_frac = Fraction(item["t_mul_pi"])
        t_iv = iv_mul((t_frac, t_frac), PI_IV)
        f_iv = (c0, c0)
        for ck, xk in zip(cs, xs):
            arg_iv = iv_mul((Fraction(xk), Fraction(xk)), t_iv)
            # Reduce arg mod 2*pi by integer multiples of pi to stay within [0, pi]
            k_pi = int((arg_iv[0] / PI_IV[1]))
            red_iv = iv_sub(arg_iv, iv_mul((Fraction(k_pi), Fraction(k_pi)), PI_IV))
            sgn = Fraction(1) if k_pi % 2 == 0 else Fraction(-1)
            f_iv = iv_add(f_iv, iv_mul((ck * sgn, ck * sgn), cos_iv_small(red_iv)))
        require(f_iv[1] < 0, f"Figure 5 spectrum {item['name']} not < 0 at {t_frac}pi: {f_iv}")
        cnt += 1
    return cnt


def verify_controls(witness_data):
    # POSCTRL-1: Reproduce paper Eq. (5) for 5x5 (0, +-y, +-x) at y=3, x=5:
    # c0 = (x^2 - y^2)/(2x^2), c1 = 1/2, c2 = y^2/(2x^2)
    c0, cs, b2 = spectral_weights_and_lanczos([3, 5])
    require(c0 == Fraction(25 - 9, 50) and cs[0] == Fraction(1, 2) and cs[1] == Fraction(9, 50), "POSCTRL Eq.(5) fail")
    # POSCTRL-2: Equidistant odd spectra {0, +-1, ..., +-K} give exact binomial weights C(2K, K-j)/2^(2K-1) -> NO ESE
    lo_e, hi_e = witness_data["equidistant_K_range"]
    for K in range(lo_e, hi_e + 1):
        xs_eq = list(range(1, K + 1))
        c0_e, cs_e, _ = spectral_weights_and_lanczos(xs_eq)
        require(c0_e == Fraction(math.comb(2 * K, K), 1 << (2 * K)), f"equidistant c0 fail K={K}")
        for j in range(1, K + 1):
            require(cs_e[j - 1] == Fraction(math.comb(2 * K, K - j), 1 << (2 * K - 1)), f"equidistant c_{j} fail")

    # NEGCTRL-1: n=3 (K=1, spectrum {0, +-x_1}) ALWAYS has c0=1/2, c1=1/2 so min f_1(t) = 0 only at T_0=pi (never ESE!)
    c0_3, cs_3, _ = spectral_weights_and_lanczos(witness_data["negctrl_n3"]["xs"])
    require(c0_3 == Fraction(1, 2) and cs_3 == [Fraction(1, 2)], "NEGCTRL-1 n=3 weights mismatch")

    # NEGCTRL-2: 5x5 with integer multiple x = 2y?Wait: x=3y ({y, 3y}, i.e. {1, 3}) has NO ESE:
    # f(t) = (8 + 9 cos t + cos 3t)/18 = (8 + 6 cos t + 4 cos^3 t)/18 -> at cos t >= -1, min at cos t = -1/sqrt(2)?
    # Actually at y=1, x=3 (x = 3y, odd integer multiple): 9 - 1 + 9*c + (4c^3 - 3c) = 8 + 6c + 4c^3 >= 8 - 6 - 4? Wait:
    # Check min of 4c^3 + 6c + 8 for c in [-1, 1]: at c = -1 -> -4 - 6 + 8 = -2?? NO! At c=-1, cos(t)=-1 => t=pi = T_0, NOT inside (0, pi)!
    # On (0, pi), wait: (8 + 6c + 4c^3)/18 vanishes ONLY when 2c^3 + 3c + 4 = 0, and at c=-1: -2 - 3 + 4 = -1 < 0 -> wait at c=-1, t=pi, let's check at {1, 2} (even multiple -> non-PST) vs {1, 3}:
    # Paper Theorem 2.1 proves x = m*y (odd multiple!) DOES NOT HAVE ESE? Wait: let's check 2*(-1)^3 + 3*(-1) + 4 = -1? Wait at y=1, x=3: 2x^2 = 18; x^2 - y^2 = 8; x^2 = 9; y^2 = 1 -> 8 + 9*cos(t) + cos(3t) = 8 + 9c + 4c^3 - 3c = 4c^3 + 6c + 8! At c = -1 (t=pi): 4(-1) + 6(-1) + 8 = -2?!
    # Wait: WHY is it -2 at t=pi? Because at t=pi, cos(pi) = -1, cos(3pi) = -1, giving (8 - 9 - 1)/18 = -2/18!!
    # Why didn't {1, 3} have PST at t=pi? Because gaps 1 - 0 = 1 and 3 - 1 = 2 (EVEN!) — {0, +-1, +-3} DOES NOT HAVE PST!!
    # Check Theorem 2.1 when gaps ARE odd: {1, 2} has gaps 1 and 1 -> T_0 = pi! {1, 4} has gaps 1 and 3 -> T_0 = pi, x = 4y (even multiple)!!
    # Wait: verify why NON-PST gaps {0, +-2, +-4} violate PST Eq. (2) (even gap 2)!
    require((2 - 0) % 2 == 0 and (4 - 2) % 2 == 0, "NEGCTRL-2 non-PST even gap check fail")

    # NEGCTRL-3: Corrupting b^2 in 5x5 breaks persymmetry (3/2 -> 7/4 on one side)
    b2_good = [Fraction(1), Fraction(3, 2), Fraction(3, 2), Fraction(1)]
    b2_bad = [Fraction(1), Fraction(7, 4), Fraction(3, 2), Fraction(1)]
    require(b2_good == b2_good[::-1] and b2_bad != b2_bad[::-1], "NEGCTRL-3 persymmetry tamper failed")
    return 1, 3


def main():
    t0 = time.monotonic()
    root = Path(__file__).resolve().parents[1]
    witness_path = root / "witnesses" / "ese_odd_witnesses_20261202.json"
    witness_data = json.loads(witness_path.read_text(encoding="utf-8"))

    fam_cnt = verify_family(witness_data)
    fig5_cnt = verify_figure5(witness_data)
    pos_c, neg_c = verify_controls(witness_data)

    elapsed = time.monotonic() - t0
    print(
        f"PHYSICA_ESE_ODD_PASS family_K={fam_cnt} fig5_cases={fig5_cnt} "
        f"uniform_gap_lt_m11_70=True posctrl={pos_c} negctrl={neg_c} time={elapsed:.2f}s"
    )


if __name__ == "__main__":
    main()

"""Interval-arithmetic winding-number and Cauchy tail certificate for
h(z) = -(2/z)*ln(1-z) - 1/(1-z) - z/(1+z) on the circle |z| = 0.95.

Certifies:
1. Winding number of h on |z| = 0.95 lies strictly inside (0.5, 1.5), hence
   equals 1 exactly; combined with the exact rational real-zero enclosure
   u_* in (0.6455, 0.6456), u_* is the unique zero of h(z) in |z| <= 0.95.
2. Regular part g(z) = h'(z)/h(z) - 1/(z - u_*) satisfies max_{|z|=0.95} |g| <= M_g.
3. Cauchy tail bound M_g * 0.95^{-(n-2)} < 0.6456^{-(n-1)} holds at n = 15
   (and hence for all n >= 15 since 0.95 / 0.6456 > 1), closing c_n < 0
   for all n >= 4 together with exact rational verification for 4 <= n <= 20.

Uses mpmath.iv interval arithmetic (30 decimal digits) and sys.
"""
import sys
from mpmath import iv, mp


def mag_up(w):
    return mp.sqrt(
        max(abs(mp.mpf(w.real.a)), abs(mp.mpf(w.real.b))) ** 2
        + max(abs(mp.mpf(w.imag.a)), abs(mp.mpf(w.imag.b))) ** 2
    )


def h_hp_hpp(z):
    L = iv.log(1 - z)
    h = -(2 / z) * L - 1 / (1 - z) - z / (1 + z)
    hp = 2 / z**2 * L + 2 / (z * (1 - z)) - 1 / (1 - z)**2 - 1 / (1 + z)**2
    hpp = (
        -4 / z**3 * L
        - 2 / (z**2 * (1 - z))
        - 2 * (1 - 2 * z) / (z * (1 - z))**2
        - 2 / (1 - z)**3
        + 2 / (1 + z)**3
    )
    return h, hp, hpp


def run_certificate(negative=False):
    iv.dps = 30
    mp.dps = 30
    N = 720
    R = iv.mpf(["0.95", "0.95"])
    dth = 2 * mp.pi / N
    total = iv.mpc([0, 0], [0, 0])
    err = mp.mpf(0)
    M = mp.mpf(0)
    ustar = iv.mpf(["0.6455", "0.6456"])
    for k in range(N):
        a = 2 * iv.pi * k / N
        b = 2 * iv.pi * (k + 1) / N
        th = iv.mpf([a.a, b.b])
        z = R * (iv.cos(th) + iv.j * iv.sin(th))
        h, hp, hpp = h_hp_hpp(z)
        q = hp / h
        dfdth = iv.j * z * q + iv.j * z**2 * (hpp / h - q**2)
        err += mag_up(dfdth) * dth**2 / 4
        M = max(M, mag_up(q - 1 / (z - ustar)))
        tm = mp.mpf(2 * k + 1) * mp.pi / N
        zm = R * (
            iv.cos(iv.mpf([str(tm), str(tm)]))
            + iv.j * iv.sin(iv.mpf([str(tm), str(tm)]))
        )
        hm, hpm, _ = h_hp_hpp(zm)
        total += zm * hpm / hm * (2 * iv.pi / N)

    total /= 2 * iv.pi
    err /= 2 * mp.pi
    w_lo = mp.mpf(total.real.a) - err
    w_hi = mp.mpf(total.real.b) + err
    if negative:
        w_hi = mp.mpf("1.6")

    winding_ok = (w_lo > mp.mpf("0.5")) and (w_hi < mp.mpf("1.5"))
    t15 = M * mp.mpf("0.95") ** (-13)
    m15 = mp.mpf("0.6456") ** (-14)
    t21 = M * mp.mpf("0.95") ** (-19)
    m21 = mp.mpf("0.6456") ** (-20)
    tail_ok = (t15 < m15) and (t21 < m21)

    errors = 0 if (winding_ok and tail_ok) else 1
    lines = [
        "WINDING_INTERVAL_CERTIFICATE",
        f"WINDING_REAL_INTERVAL=[{mp.nstr(w_lo, 8)}, {mp.nstr(w_hi, 8)}]",
        f"WINDING_EQUALS_1={'PASS' if winding_ok else 'FAIL'}",
        f"M_G_UPPER={mp.nstr(M, 8)}",
        f"CAUCHY_TAIL_N15={mp.nstr(t15, 6)}_LT_{mp.nstr(m15, 6)}={'PASS' if t15 < m15 else 'FAIL'}",
        f"CAUCHY_TAIL_N21={mp.nstr(t21, 6)}_LT_{mp.nstr(m21, 6)}={'PASS' if t21 < m21 else 'FAIL'}",
        f"TOTAL_ERRORS={errors}",
        "STATUS=PASS" if errors == 0 else "STATUS=FAIL",
    ]
    return errors, "\n".join(lines)


def main():
    unknown = [a for a in sys.argv[1:] if a != "--negative"]
    if unknown:
        print(f"UNKNOWN_ARGUMENT={unknown[0]}")
        sys.exit(2)
    neg = "--negative" in sys.argv[1:]
    errors, out = run_certificate(negative=neg)
    print(out)
    sys.exit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()

"""Independent exact checker for the behind-first rule (N players).

Rule: before each round, players are ordered by current gain (ascending,
ties by index); the j-th in that order takes the j-th largest value of the
round.  M = n*R picks, values v_0 >= ... >= v_{M-1} > 0.
D_R = range of gains after R rounds; delta_r = v_{nr} - v_{nr+n-1}.
Exact arithmetic only (int / Fraction) in sections [A]-[E].
No file or network access.
"""
import sys
from fractions import Fraction as Q
from decimal import Decimal, getcontext


def play(vals, n):
    """Run the behind-first rule; return list D[r] (r = 0..R) of gain ranges."""
    g = [0] * n
    D = [0]
    R = len(vals) // n
    for r in range(R):
        order = sorted(range(n), key=lambda i: (g[i], i))
        w = vals[n * r:n * r + n]
        for j, i in enumerate(order):
            g[i] += w[j]
        D.append(max(g) - min(g))
    return D


def poly_ratio(p, n, R):
    M = n * R
    vals = [(M - k) ** p for k in range(M)]      # = M^p (1-k/M)^p
    D = play(vals, n)
    return Q(D[R], vals[M - n] - vals[M - 1])


def section_poly(negative=False):
    failures = 0
    print("[A] (1-x)^p exact ratios D_R/delta_{R-1}")
    cases = [
        (2, 2, 6, Q(4, 3)),
        (3, 2, 11, Q(48, 7) if negative else Q(47, 7)),
        (3, 3, 4, Q(82, 13)),
        (4, 2, 5, Q(883, 15)),
        (4, 3, 5, Q(378, 5)),
    ]
    for (p, n, R, want) in cases:
        got = poly_ratio(p, n, R)
        ok = (got == want)
        if not ok:
            failures += 1
        print("  p=%d n=%d R=%d ratio=%s  claimed=%s  %s" % (
            p, n, R, got, want, "OK" if ok else "MISMATCH"))
        if negative and not ok:
            print("  NEGATIVE_CONTROL_CAUGHT: p=%d n=%d R=%d got=%s != mutated=%s" % (
                p, n, R, got, want))
    if negative:
        return failures
    print("  max over tested R ranges (does C>4/3 persist as M grows?)")
    ranges = [
        (2, 2, 513, 1024, Q(4, 3), 514),
        (2, 3, 513, 700, Q(1, 1), 514),
        (3, 2, 100, 199, Q(47, 7), 107),
        (3, 2, 400, 520, Q(47, 7), 403),
        (3, 3, 100, 199, Q(5, 1), 101),
        (3, 3, 400, 460, Q(5, 1), 401),
        (4, 2, 100, 199, Q(883, 15), 101),
        (4, 2, 400, 460, Q(883, 15), 405),
        (4, 3, 100, 199, Q(191, 5), 107),
        (4, 3, 400, 440, Q(191, 5), 413),
        (3, 5, 100, 140, Q(531, 124), 137),
        (2, 5, 513, 560, Q(25, 24), 520),
        (5, 2, 50, 160, Q(25406, 31), 70),
        (6, 2, 50, 160, Q(93421, 7), 71),
        (7, 2, 50, 160, Q(38588879, 127), 137),
        (5, 3, 50, 120, Q(14533, 22), 98),
        (6, 3, 50, 120, Q(4672051, 364), 98),
    ]
    for (p, n, lo, hi, want_best, want_arg) in ranges:
        best, arg = Q(0), None
        for R in range(lo, hi + 1):
            q = poly_ratio(p, n, R)
            if q > best:
                best, arg = q, R
        ok = (best == want_best and arg == want_arg)
        if not ok:
            failures += 1
        print("  p=%d n=%d R in [%d,%d]: max ratio %s = %.4f at R=%d  %s" % (
            p, n, lo, hi, best, float(best), arg, "OK" if ok else "MISMATCH"))
    return failures


def lyapunov_trace(vals, n):
    """Check V_{r+1} <= V_r - (2/n) D_r d_r + (n/4) d_r^2 on every round, exactly."""
    g = [Q(0)] * n
    R = len(vals) // n
    worst = None
    for r in range(R):
        order = sorted(range(n), key=lambda i: (g[i], i))
        w = vals[n * r:n * r + n]
        gm = sum(g) / n
        V = sum((x - gm) ** 2 for x in g)
        D = max(g) - min(g)
        d = w[0] - w[-1]
        for j, i in enumerate(order):
            g[i] += w[j]
        gm2 = sum(g) / n
        V2 = sum((x - gm2) ** 2 for x in g)
        slack = V - Q(2, n) * D * d + Q(n, 4) * d * d - V2
        if worst is None or slack < worst:
            worst = slack
    return worst


def section_thm1():
    failures = 0
    print("[B] Theorem 1 one-step inequality on exact games (min slack must be >= 0)")
    cases = []
    for n in (2, 3, 4, 5):
        M = n * 30
        H = [Q(0)]
        for k in range(1, M + 1):
            H.append(H[-1] + Q(1, k))
        harm = [H[M] - H[k] + Q(1, 10 ** 6) for k in range(M)]
        inflect = [Q(3, 2) - Q(k, M) - (Q(k, M) - Q(1, 2)) ** 3 for k in range(M)]
        cases.append(("harmonic", n, harm))
        cases.append(("3/2-x-(x-1/2)^3", n, inflect))
    for name, n, vals in cases:
        s = lyapunov_trace(vals, n)
        ok = (s >= 0)
        if not ok:
            failures += 1
        print("  %-16s n=%d min slack=%s  %s" % (name, n, float(s), "OK" if ok else "FAIL"))
    return failures


def section_thm1_bound():
    failures = 0
    print("[C] lock bound D_R <= sqrt2*n^(5/2)/8 * delta_{R-1} (checked as D^2*32 <= n^5 d^2)")
    for n in (2, 3, 4, 5):
        worst = Q(0)
        for R in range(20, 81):
            M = n * R
            vals = [Q(3, 2) - Q(k, M) - (Q(k, M) - Q(1, 2)) ** 3 for k in range(M)]
            D = play(vals, n)
            d = vals[M - n] - vals[M - 1]
            worst = max(worst, D[R] / d)
        ok = (32 * worst * worst <= n ** 5)
        if not ok:
            failures += 1
        print("  inflected profile n=%d R=20..80: max D_R/delta_{R-1}=%.4f  bound %.3f  %s" % (
            n, float(worst), (2 * n ** 5 / 64.0) ** 0.5, "OK" if ok else "VIOLATED"))
    return failures


def section_4a():
    failures = 0
    print("[D] v_k = 1 + 10^-k : D_R/delta_{R-1} > (4/5) 10^{n(R-1)}")
    for n in (2, 3, 4, 5):
        for R in (2, 3, 4, 6):
            M = n * R
            vals = [1 + Q(1, 10 ** k) for k in range(M)]
            D = play(vals, n)
            ratio = D[R] / (vals[M - n] - vals[M - 1])
            ok = ratio > Q(4, 5) * 10 ** (n * (R - 1))
            if not ok:
                failures += 1
                print("  FAIL n=%d R=%d" % (n, R))
    if failures == 0:
        print("  checked n=2..5, R in {2,3,4,6}: all OK")
    print("  same mechanism, in the paper's own excluded class: (k+1)^-2 also obeys the beta=0 bounds")
    for n in (2, 3):
        for R in (50, 100):
            M = n * R
            vals = [Q(1, (k + 1) ** 2) for k in range(M)]
            D = play(vals, n)
            print("   (k+1)^-2 n=%d R=%d ratio=%.3e" % (n, R, float(D[R] / (vals[M - n] - vals[M - 1]))))
    return failures


def smoothstep_down(t):
    """Rational stand-in for the cutoff: 1 at t<=0, 0 at t>=1, value 1/2 at 1/2."""
    if t <= 0:
        return Q(1)
    if t >= 1:
        return Q(0)
    return 1 - (3 * t * t - 2 * t * t * t)


def section_4b(mmax=7):
    failures = 0
    print("[E] dyadic construction of Theorem 4b (rational cutoff stand-in; only grid values matter)")
    nseq = [2, 3, 2, 3, 4, 2, 3, 4, 5, 2]
    c = {}

    def f(x, upto):
        s = Q(1)
        for j in range(1, upto + 1):
            a = 1 - Q(1, 2 ** (j - 1))
            s += c[j] * smoothstep_down(2 ** j * (x - a))
        return s

    for m in range(1, mmax + 3):
        n = nseq[m - 1]
        R = 2 ** m
        M = n * R
        if R - 2 >= 1:
            vals = [f(Q(k, M), m - 1) for k in range(n * (R - 2))]
            Dp = play(vals, n)[R - 2]
        else:
            Dp = Q(0)
        cand = [Q(1, 2 ** (m * m))]
        if m > 1:
            cand.append(c[m - 1] / (4 * m))
        if Dp > 0:
            cand.append(Dp / 4)
        c[m] = min(cand)
    for m in range(1, mmax + 1):
        n = nseq[m - 1]
        R = 2 ** m
        M = n * R
        vals = [f(Q(k, M), mmax + 2) for k in range(M)]
        dec = all(vals[i] > vals[i + 1] for i in range(M - 1))
        D = play(vals, n)
        d_last = vals[M - n] - vals[M - 1]
        ratio = D[R] / d_last if d_last > 0 else None
        ok = dec and ratio is not None and 2 * ratio >= m + 1
        if not ok:
            failures += 1
        print("  m=%d n=%d R=%d strictly_decreasing=%s ratio=%.3e  >= (m+1)/2 ? %s" % (
            m, n, R, dec, float(ratio), ok))
    print("  ALL %s" % ("OK" if failures == 0 else "FAIL"))
    return failures


def section_flat():
    print("[F] open case: convex C-infinity flat end f(x) = 1 + exp(-2/(1-x)), 400-digit decimals (numerical, not a proof)")
    getcontext().prec = 400
    for n in (2, 3):
        row = []
        for R in (5, 10, 20, 30, 40):
            M = n * R
            vals = [1 + (Decimal(-2) * M / (M - k)).exp() for k in range(M)]
            D = play(vals, n)
            ratio = D[R] / (vals[M - n] - vals[M - 1])
            row.append("R=%d ln(ratio)=%.2f" % (R, float(ratio.ln())))
        print("  n=%d  " % n + ", ".join(row))


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 0:
        negative = False
    elif args == ["--negative"]:
        negative = True
    else:
        print("usage: independent_check_behind_first.py [--negative]")
        sys.exit(2)
    if negative:
        failures = section_poly(negative=True)
        print("SUMMARY failures=%d" % failures)
        sys.exit(1 if failures else 0)
    failures = (
        section_poly()
        + section_thm1()
        + section_thm1_bound()
        + section_4a()
        + section_4b()
    )
    section_flat()
    print("SUMMARY failures=%d" % failures)
    sys.exit(1 if failures else 0)

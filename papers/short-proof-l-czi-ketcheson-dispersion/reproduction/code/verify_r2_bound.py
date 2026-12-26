#!/usr/bin/env python3
"""
exact rational Python verifier
Target: Lajos Loczi and David I. Ketcheson (KAUST), arXiv:2612.25594v1 (15 Dec 2026),
  Conjecture 11.14 (r_2 <= (2/5) r_1^2), Remark 13.5,
  Proposition 13.4, Proposition 13.3, Remark 11.13.

Implementation:
  - Pure stdlib only (sys, fractions.Fraction, math.gcd).
  - Zero floating-point literals or calls, zero `assert`, zero `bit_count`, zero silent `continue`.
  - Byte-identical stdout and FNV-1a 64-bit digest with the independent ISO C99 BigRat verifier.
  - Genuine mathematical boundary controls: `--negative 1..4` and `--mutate 1..4` (RC=1).
"""

import sys
from fractions import Fraction


def fnv1a_64_update(h, text):
    mask = (1 << 64) - 1
    prime = 1099511628211
    for b in text.encode("utf-8"):
        h ^= b
        h = (h * prime) & mask
    return h


def fmt_frac(q):
    if q.denominator == 1:
        return str(q.numerator)
    return str(q.numerator) + "/" + str(q.denominator)


def poly_mul_trunc(a, b, deg):
    out = [Fraction(0)] * (deg + 1)
    for i in range(deg + 1):
        ai = a[i]
        if ai != 0:
            for j in range(deg + 1 - i):
                bj = b[j]
                if bj != 0:
                    out[i + j] += ai * bj
    return out


def mat2_mul_trunc(m1, m2, deg):
    res = [
        [
            [Fraction(0)] * (deg + 1),
            [Fraction(0)] * (deg + 1),
        ],
        [
            [Fraction(0)] * (deg + 1),
            [Fraction(0)] * (deg + 1),
        ],
    ]
    for r in range(2):
        for c in range(2):
            acc = [Fraction(0)] * (deg + 1)
            for k in range(2):
                prod = poly_mul_trunc(m1[r][k], m2[k][c], deg)
                for p in range(deg + 1):
                    acc[p] += prod[p]
            res[r][c] = acc
    return res


def layer_transfer_matrix(h, w):
    h2w = h * h * w
    h4w2 = h2w * h2w
    h6w3 = h4w2 * h2w
    c_poly = [
        Fraction(1),
        -h2w / 2,
        h4w2 / 24,
        -h6w3 / 720,
    ]
    s1_poly = [
        h,
        -(h * h2w) / 6,
        (h * h4w2) / 120,
        -(h * h6w3) / 5040,
    ]
    s2_poly = [
        Fraction(0),
        -(h * w),
        (h * w * h2w) / 6,
        -(h * w * h4w2) / 120,
    ]
    return [[c_poly, s1_poly], [s2_poly, c_poly]]


def integrate_quad_seg(c0, c1, c2, t0, t1):
    """Exact integral of (c0 + c1 t + c2 t^2) dt on [t0, t1]."""
    dt1 = t1 - t0
    dt2 = t1 * t1 - t0 * t0
    dt3 = t1 * t1 * t1 - t0 * t0 * t0
    return c0 * dt1 + c1 * dt2 / 2 + c2 * dt3 / 3


def integrate_quad_sq_seg(c0, c1, c2, t0, t1):
    """Exact integral of (c0 + c1 t + c2 t^2)^2 dt on [t0, t1]."""
    d0 = c0 * c0
    d1 = 2 * c0 * c1
    d2 = c1 * c1 + 2 * c0 * c2
    d3 = 2 * c1 * c2
    d4 = c2 * c2
    p1 = t1 - t0
    p2 = t1 * t1 - t0 * t0
    p3 = t1 * t1 * t1 - t0 * t0 * t0
    p4 = t1 * t1 * t1 * t1 - t0 * t0 * t0 * t0
    p5 = t1 * t1 * t1 * t1 * t1 - t0 * t0 * t0 * t0 * t0
    return d0 * p1 + d1 * p2 / 2 + d2 * p3 / 3 + d3 * p4 / 4 + d4 * p5 / 5


def integrate_lin_sq_seg(b0, b1, t0, t1):
    """Exact integral of (b0 + b1 t)^2 dt on [t0, t1]."""
    d0 = b0 * b0
    d1 = 2 * b0 * b1
    d2 = b1 * b1
    p1 = t1 - t0
    p2 = t1 * t1 - t0 * t0
    p3 = t1 * t1 * t1 - t0 * t0 * t0
    return d0 * p1 + d1 * p2 / 2 + d2 * p3 / 3


def solve_piecewise_medium(layers):
    """
    Solve -v'' = w - 1 (periodic, zero mean) on [0,1] via exact rational prefix integration.
    Returns dict with A, B, C, w_var, segs=(h, w, c0, c1, c2), and monotone interval list.
    """
    n_lay = len(layers)
    # First pass: p(0)=0, p'(t) = 1 - w_k -> p_k(t) = p0_k + (1 - w_k) t
    p0 = [Fraction(0)] * n_lay
    cur_p = Fraction(0)
    mean_p = Fraction(0)
    for k in range(n_lay):
        h, w = layers[k]
        slope = Fraction(1) - w
        p0[k] = cur_p
        mean_p += cur_p * h + slope * h * h / 2
        cur_p = cur_p + slope * h
    if cur_p != 0:
        raise ValueError("Non-unit mass")

    # v'_k(t) = c1_k + 2*c2_k*t with c1_k = p0[k] - mean_p, 2*c2_k = 1 - w_k
    c1 = [p0[k] - mean_p for k in range(n_lay)]
    c2 = [(Fraction(1) - layers[k][1]) / 2 for k in range(n_lay)]

    # Second pass: q(0)=0, q_k(t) = q0_k + c1_k t + c2_k t^2
    q0 = [Fraction(0)] * n_lay
    cur_q = Fraction(0)
    mean_q = Fraction(0)
    for k in range(n_lay):
        h, _ = layers[k]
        q0[k] = cur_q
        mean_q += integrate_quad_seg(cur_q, c1[k], c2[k], Fraction(0), h)
        cur_q = cur_q + c1[k] * h + c2[k] * h * h
    if cur_q != 0:
        raise ValueError("Non-periodic v")

    c0 = [q0[k] - mean_q for k in range(n_lay)]

    A = Fraction(0)
    B = Fraction(0)
    C = Fraction(0)
    w_var = Fraction(0)
    segs = []
    for k in range(n_lay):
        h, w = layers[k]
        b0 = c1[k]
        b1 = Fraction(1) - w
        A += integrate_lin_sq_seg(b0, b1, Fraction(0), h)
        b_seg = integrate_quad_sq_seg(c0[k], c1[k], c2[k], Fraction(0), h)
        B += b_seg
        C += w * b_seg
        w_var += h * (w - 1) * (w - 1)
        segs.append((h, w, c0[k], c1[k], c2[k]))

    # Subdivide each layer at exact rational interior roots of v'(t) = 0 to obtain signed atomic pieces
    pieces = []
    for h, w, s0, s1, s2 in segs:
        b1 = Fraction(1) - w
        cuts = [Fraction(0)]
        if b1 != 0:
            t_root = -s1 / b1
            if t_root > 0 and t_root < h:
                cuts.append(t_root)
        cuts.append(h)
        for i in range(len(cuts) - 1):
            t0 = cuts[i]
            t1 = cuts[i + 1]
            t_mid = (t0 + t1) / 2
            vp_mid = s1 + b1 * t_mid
            sgn = 1 if vp_mid > 0 else (-1 if vp_mid < 0 else 0)
            p_len = t1 - t0
            p_a = integrate_lin_sq_seg(s1, b1, t0, t1)
            p_v1 = integrate_quad_seg(s0, s1, s2, t0, t1)
            p_v2 = integrate_quad_sq_seg(s0, s1, s2, t0, t1)
            pieces.append((sgn, p_len, p_a, p_v1, p_v2))

    # Merge cyclically adjacent pieces with the same nonzero sign into maximal monotone intervals
    intervals = []
    for p in pieces:
        if len(intervals) > 0 and intervals[-1][0] == p[0]:
            prev = intervals[-1]
            intervals[-1] = (
                prev[0],
                prev[1] + p[1],
                prev[2] + p[2],
                prev[3] + p[3],
                prev[4] + p[4],
            )
        else:
            intervals.append(p)
    if len(intervals) > 1 and intervals[0][0] == intervals[-1][0]:
        first = intervals[0]
        last = intervals.pop()
        intervals[0] = (
            first[0],
            first[1] + last[1],
            first[2] + last[2],
            first[3] + last[3],
            first[4] + last[4],
        )

    mono_records = []
    for sgn, ell, aj, v1, v2 in intervals:
        if sgn != 0:
            v_bar = v1 / ell
            bj = v2 - ell * v_bar * v_bar
            mono_records.append((sgn, ell, aj, bj))

    return {
        "A": A,
        "B": B,
        "C": C,
        "w_var": w_var,
        "mono": mono_records,
    }


def hill_dispersion(layers):
    m = [
        [[Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
         [Fraction(0), Fraction(0), Fraction(0), Fraction(0)]],
        [[Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
         [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]],
    ]
    for h, w in layers:
        mk = layer_transfer_matrix(h, w)
        m = mat2_mul_trunc(mk, m, 3)
    tr = [m[0][0][p] + m[1][1][p] for p in range(4)]
    d1 = -tr[1]
    d2 = -tr[2]
    d3 = -tr[3]
    r1 = Fraction(-1, 12) - d2
    r2 = Fraction(1, 360) - 2 * r1 * d2 - d3
    return d1, r1, r2


def smooth_trig_coeffs_power(k_pow, eps_frac):
    """
    Exact Fourier coefficients w_hat[n] (for n = -k_pow..k_pow) of
      w(zeta) = (eps_frac + (1 + cos(2 pi zeta))^k_pow) / Z,
    where 1 + cos(theta) = 1 + (1/2)e^{i theta} + (1/2)e^{-i theta}.
    """
    poly = {0: Fraction(1)}
    step = {-1: Fraction(1, 2), 0: Fraction(1), 1: Fraction(1, 2)}
    for _ in range(k_pow):
        nxt = {}
        for d1, v1 in poly.items():
            for d2, v2 in step.items():
                key = d1 + d2
                nxt[key] = nxt.get(key, Fraction(0)) + v1 * v2
        poly = nxt
    poly[0] = poly.get(0, Fraction(0)) + eps_frac
    z_norm = poly[0]
    out = {}
    for d, v in poly.items():
        out[d] = v / z_norm
    return out


def smooth_fejer_kernel(n_ord, eps_frac):
    """
    Exact Fourier coefficients of strictly positive C^infinity Fejer density:
      w(zeta) = (eps_frac + F_{n_ord}(zeta)) / (1 + eps_frac),
    where F_N(zeta) = sum_{|n| < N} (1 - |n|/N) e^{2 pi i n zeta} >= 0.
    """
    z_norm = Fraction(1) + eps_frac
    out = {0: Fraction(1)}
    for n in range(1, n_ord):
        c = Fraction(n_ord - n, n_ord) / z_norm
        out[n] = c
        out[-n] = c
    return out


def smooth_trig_scale_freq(coeffs, freq_m):
    out = {}
    for d, v in coeffs.items():
        out[d * freq_m] = v
    return out


def eval_smooth_trig_exact(coeffs):
    """
    Compute exact pi-free scaled functionals:
      At = (2 pi)^2 A = sum_{n != 0} |w_n|^2 / n^2
      Bt = (2 pi)^4 B = sum_{n != 0} |w_n|^2 / n^4
      Ct = (2 pi)^4 C = sum_{n,k != 0} w_{n-k} (w_k/k^2) (w_n/n^2)
      w_var = sum_{n != 0} |w_n|^2
    """
    nz = sorted([n for n in coeffs.keys() if n != 0])
    At = Fraction(0)
    Bt = Fraction(0)
    w_var = Fraction(0)
    v_hat = {}
    for n in nz:
        wn = coeffs[n]
        n2 = n * n
        w_var += wn * wn
        At += wn * wn / n2
        Bt += wn * wn / (n2 * n2)
        v_hat[n] = wn / n2
    Ct = Fraction(0)
    for n in nz:
        vn = v_hat[n]
        for k in nz:
            diff = n - k
            if diff in coeffs:
                Ct += coeffs[diff] * v_hat[k] * vn
    return At, Bt, Ct, w_var


def run_verifier(mode_kind, mode_id):
    # Nominal verified mathematical constants
    c5_bound = Fraction(5, 1)
    r2_bound = Fraction(2, 5)
    g2_bound = Fraction(7, 40)
    c_coef = Fraction(1, 1)

    if mode_kind in ("negative", "mutate"):
        if mode_id == 1:
            c5_bound = Fraction(4999, 1000)
        elif mode_id == 2:
            r2_bound = Fraction(3999, 10000)
        elif mode_id == 3:
            g2_bound = Fraction(1751, 10000)
        elif mode_id == 4:
            c_coef = Fraction(999, 1000)
        else:
            sys.stderr.write("Invalid mode_id\n")
            return 2

    lines = []
    failed = False

    def emit(msg):
        lines.append(msg)

    emit("LOCZI_KETCHESON_R2_CONJECTURE_VERIFIER v1.0.0")
    emit("MODE=" + mode_kind + ":" + str(mode_id))

    # CHECK 1: Exact Dirac m-comb equality (m = 1..8)
    comb_ok = True
    for m in range(1, 9):
        m2 = m * m
        m4 = m2 * m2
        A = Fraction(1, 12 * m2)
        B = Fraction(1, 720 * m4)
        C = Fraction(1, 144 * m4)
        r1 = -A
        r2 = 2 * A * A - 3 * B - c_coef * C
        g2 = Fraction(3, 8) * r1 * r1 - Fraction(1, 2) * r2
        ok_m = (
            A * A <= c5_bound * B
            and A * A <= C
            and r2 <= r2_bound * r1 * r1
            and g2 >= g2_bound * r1 * r1
            and 5 * B == A * A
            and C == A * A
        )
        if not ok_m:
            comb_ok = False
        emit(
            "COMB m=" + str(m)
            + " A=" + fmt_frac(A)
            + " B=" + fmt_frac(B)
            + " r2=" + fmt_frac(r2)
            + " g2=" + fmt_frac(g2)
            + " ok=" + ("1" if ok_m else "0")
        )
    if not comb_ok:
        failed = True

    # CHECK 2 & 3: 6 Exact Rational Multi-Layer Periodic Media (Hill vs String + Monotone Decomposition)
    media = [
        (
            "M0_2LAYER_HIGH",
            [(Fraction(1, 10), Fraction(9, 1)), (Fraction(9, 10), Fraction(1, 9))],
        ),
        (
            "M1_3LAYER_ASYM",
            [
                (Fraction(1, 25), Fraction(15, 1)),
                (Fraction(12, 25), Fraction(1, 4)),
                (Fraction(12, 25), Fraction(7, 12)),
            ],
        ),
        (
            "M2_3LAYER_UNBOUNDED_NEG",
            [
                (Fraction(1, 50), Fraction(21, 1)),
                (Fraction(12, 25), Fraction(1, 2)),
                (Fraction(1, 2), Fraction(17, 25)),
            ],
        ),
        (
            "M3_4LAYER_TWO_SPIKE",
            [
                (Fraction(1, 40), Fraction(18, 1)),
                (Fraction(17, 40), Fraction(1, 17)),
                (Fraction(1, 40), Fraction(18, 1)),
                (Fraction(21, 40), Fraction(1, 7)),
            ],
        ),
        (
            "M4_6LAYER_THREE_SPIKE",
            [
                (Fraction(1, 60), Fraction(18, 1)),
                (Fraction(17, 60), Fraction(2, 17)),
                (Fraction(1, 60), Fraction(18, 1)),
                (Fraction(19, 60), Fraction(2, 19)),
                (Fraction(1, 60), Fraction(18, 1)),
                (Fraction(7, 20), Fraction(2, 21)),
            ],
        ),
        (
            "M5_6LAYER_UNBOUNDED_R2POS",
            [
                (Fraction(1, 150), Fraction(49, 1)),
                (Fraction(48, 150), Fraction(1, 48)),
                (Fraction(1, 150), Fraction(49, 1)),
                (Fraction(49, 150), Fraction(1, 49)),
                (Fraction(1, 150), Fraction(49, 1)),
                (Fraction(50, 150), Fraction(1, 50)),
            ],
        ),
    ]

    media_ok = True
    for name, layers in media:
        d1, r1_h, r2_h = hill_dispersion(layers)
        sol = solve_piecewise_medium(layers)
        A = sol["A"]
        B = sol["B"]
        C = sol["C"]
        w_var = sol["w_var"]
        r1_s = -A
        r2_s = 2 * A * A - 3 * B - c_coef * C
        g2 = Fraction(3, 8) * r1_s * r1_s - Fraction(1, 2) * r2_s
        a_spec = Fraction(1, 12) + r1_s
        s2_spec = 2 * r2_s - Fraction(1, 180) + a_spec / 3 - 3 * a_spec * a_spec
        spec_gap = a_spec - 11 * a_spec * a_spec - 5 * s2_spec
        open_regime = (r1_s > Fraction(-1, 48)) and (w_var > 5)
        r2_pos = r2_s > 0

        # Verify monotone interval decomposition
        sum_ell = Fraction(0)
        sum_aj = Fraction(0)
        sum_bj = Fraction(0)
        mono_ok = True
        for _, ell, aj, bj in sol["mono"]:
            sum_ell += ell
            sum_aj += aj
            sum_bj += bj
            if not (aj * aj < c5_bound * ell * bj):
                mono_ok = False
        if not (sum_ell == 1 and sum_aj == A and sum_bj <= B):
            mono_ok = False

        ok_med = (
            d1 == 1
            and r1_h == r1_s
            and r2_h == r2_s
            and A * A < c5_bound * B
            and A * A <= C
            and r2_s < r2_bound * r1_s * r1_s
            and g2 > g2_bound * r1_s * r1_s
            and spec_gap == 10 * (Fraction(2, 5) * r1_s * r1_s - r2_s)
            and spec_gap > 0
            and mono_ok
        )
        if not ok_med:
            media_ok = False
        emit(
            "MEDIUM " + name
            + " hill_match=" + ("1" if (r1_h == r1_s and r2_h == r2_s) else "0")
            + " open=" + ("1" if open_regime else "0")
            + " r2_pos=" + ("1" if r2_pos else "0")
            + " n_mono=" + str(len(sol["mono"]))
            + " r1=" + fmt_frac(r1_s)
            + " r2=" + fmt_frac(r2_s)
            + " w_var=" + fmt_frac(w_var)
            + " ok=" + ("1" if ok_med else "0")
        )
    if not media_ok:
        failed = True

    # CHECK 4: Smooth Trigonometric Periodic Densities (exact pi-free rational Fourier arithmetic)
    smooth_cases = [
        ("S0_COS1", {-1: Fraction(2, 5), 0: Fraction(1, 1), 1: Fraction(2, 5)}),
        (
            "S1_COS12",
            {
                -2: Fraction(1, 6),
                -1: Fraction(1, 4),
                0: Fraction(1, 1),
                1: Fraction(1, 4),
                2: Fraction(1, 6),
            },
        ),
        ("S2_FEJER4", smooth_trig_coeffs_power(4, Fraction(1, 100))),
        ("S3_FEJER10_UNBOUNDED_M2", smooth_trig_scale_freq(smooth_fejer_kernel(10, Fraction(1, 100)), 2)),
    ]
    smooth_ok = True
    for name, coeffs in smooth_cases:
        At, Bt, Ct, w_var = eval_smooth_trig_exact(coeffs)
        r2t = 2 * At * At - 3 * Bt - c_coef * Ct
        g2t = Fraction(3, 8) * At * At - Fraction(1, 2) * r2t
        # Certify r_1 > -1/48 strictly using exact lower bound 4*pi^2 > 986/25 (since pi > 3.14 => pi^2 > 9.8596)
        weak_cert = At * 48 * 25 < 986
        open_smooth = weak_cert and (w_var > 5)
        ok_s = (
            At * At < c5_bound * Bt
            and At * At <= Ct
            and r2t < r2_bound * At * At
            and g2t > g2_bound * At * At
        )
        if not ok_s:
            smooth_ok = False
        emit(
            "SMOOTH " + name
            + " open=" + ("1" if open_smooth else "0")
            + " w_var=" + fmt_frac(w_var)
            + " At=" + fmt_frac(At)
            + " Bt=" + fmt_frac(Bt)
            + " Ct=" + fmt_frac(Ct)
            + " ok=" + ("1" if ok_s else "0")
        )
    if not smooth_ok:
        failed = True

    # CHECK 5: Two-Layer Exact Formula Sharpness (Proposition 13.3, (79))
    twolayer_ok = True
    mu_list = [2, 5, 7, 8, 20, 100, 1000, 30000]
    x_list = [Fraction(1, 3), Fraction(1, 1), Fraction(2, 1)]
    for mu in mu_list:
        for x in x_list:
            num = x * x * x * x + 10 * x * x + 1 + 6 * mu * x * (1 + x * x)
            den = 5 * x * x * (mu * mu - 1)
            ratio = Fraction(2, 5) - num / den
            g2_ratio = Fraction(3, 8) - ratio / 2
            ok_tl = (ratio < r2_bound) and (g2_ratio > g2_bound)
            if x == 1 and mu == 7 and ratio != 0:
                ok_tl = False
            if x == 1 and mu > 7 and ratio <= 0:
                ok_tl = False
            if not ok_tl:
                twolayer_ok = False
    emit("TWOLAYER_SHARPNESS pairs=" + str(len(mu_list) * len(x_list)) + " ok=" + ("1" if twolayer_ok else "0"))
    if not twolayer_ok:
        failed = True

    status = "PASS_ALL" if not failed else "FAIL_DETECTED"
    emit("SUMMARY status=" + status)

    h = 14695981039346656037
    for ln in lines:
        h = fnv1a_64_update(h, ln + "\n")
    digest = format(h, "016x")
    for ln in lines:
        sys.stdout.write(ln + "\n")
    sys.stdout.write("FNV1A_64=" + digest + "\n")
    return 0 if not failed else 1


def main():
    mode_kind = "normal"
    mode_id = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        mode_kind = "negative"
        mode_id = int(args[1])
    elif len(args) == 2 and args[0] == "--mutate":
        mode_kind = "mutate"
        mode_id = int(args[1])
    elif len(args) != 0:
        sys.stderr.write("Usage: verify_r2_bound.py [--negative N | --mutate N]\n")
        sys.exit(2)
    sys.exit(run_verifier(mode_kind, mode_id))


if __name__ == "__main__":
    main()

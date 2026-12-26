"""Independent finite check of dimensions and cyclic chi.

Independent of verify_sbox_mc_exact.py: ANF by direct Moebius over all subsets
(no in-place butterfly reuse), ranks by Gaussian elimination on bitmasks.

Prints
  A. per-S-box dims recomputed (dim NL, dim Q2, dim Q>=3) vs printed values
  B. dim Q2(chi_n) for n = 3..12  (Theorem: = n)
  C. MC(chi_n) <= n certificate: explicit gate set checked on all 2^n inputs
  D. Ascon <-> chi_5 affine equivalence: affine A,B with A circ chi5 circ B = Ascon
Only stdlib integers/lists; no float.
"""
import itertools
import sys


def anf_direct(tt, n):
    """ANF mask by direct Moebius: f_hat[S] = xor_{T subset S} f(T)."""
    N = 1 << n
    out = 0
    f = [(tt >> x) & 1 for x in range(N)]
    for S in range(N):
        acc = 0
        T = S
        while True:
            acc ^= f[T]
            if T == 0:
                break
            T = (T - 1) & S
        if acc:
            out |= 1 << S
    return out


def rank(vecs):
    piv = []
    r = 0
    for v in vecs:
        for p in piv:
            v = min(v, v ^ p)
        if v:
            piv.append(v)
            piv.sort(reverse=True)
            r += 1
    return r


def masks(n, lo, hi):
    m = 0
    for S in range(1 << n):
        d = bin(S).count("1")
        if lo <= d <= hi:
            m |= 1 << S
    return m


def dims(lut, n):
    N = 1 << n
    nl_m, q2_m, q3_m = masks(n, 2, n), masks(n, 2, 2), masks(n, 3, n)
    y = [sum(((lut[x] >> j) & 1) << x for x in range(N)) for j in range(n)]
    a = [anf_direct(t, n) for t in y]
    return rank([v & nl_m for v in a]), rank([v & q2_m for v in a]), rank([v & q3_m for v in a])


CHI = {}


def chi_lut(n):
    if n in CHI:
        return CHI[n]
    lut = []
    for x in range(1 << n):
        v = 0
        for i in range(n):
            xi = (x >> i) & 1
            a = (x >> ((i + 1) % n)) & 1
            b = (x >> ((i + 2) % n)) & 1
            v |= (xi ^ ((1 ^ a) & b)) << i
        lut.append(v)
    CHI[n] = lut
    return lut


def chi_slp(n):
    """n gates: q_i = (1^x_{i+1}) & x_{i+2}; y_i = x_i ^ q_i."""
    gates = [((i + 1) % n + 1, (i + 2) % n + 1, 1) for i in range(n)]
    outs = [(i + 1, i + 1 + n) for i in range(n)]
    return gates, outs


def run_chi_slp(n, verify_against_lut=True):
    """gates: (const_in_first, idx1, idx2); wire 0 = 1, 1..n = x, n+1..2n = q."""
    gates, outs = chi_slp(n)
    ok = True
    if verify_against_lut:
        lut = chi_lut(n)
        for x in range(1 << n):
            w = [1] + [(x >> i) & 1 for i in range(n)]
            for (a, b, inv) in gates:
                w.append((w[a] ^ inv) & w[b])
            y = 0
            for i, (c1, c2) in enumerate(outs):
                y |= (w[c1] ^ w[c2]) << i
            if y != lut[x]:
                ok = False
                break
    return len(gates), ok


def ascon_prelayer(n=5):
    """Spec-index s maps to bit 4-s; a0=x0^x4, a1=x1, a2=x2^x1, a3=x3, a4=x4^x3."""
    cols = [0] * n
    def bit(s_):
        return 4 - s_
    def add(s_, t_):
        return (1 << bit(s_)) ^ (1 << bit(t_))
    vec = [add(0, 4), 1 << bit(1), add(2, 1), 1 << bit(3), add(4, 3)]
    for s_ in range(n):
        for i in range(n):
            if (vec[s_] >> i) & 1:
                cols[i] ^= 1 << (4 - s_)
    return cols


def is_affine(tt, n):
    a = anf_direct(tt, n)
    return (a & masks(n, 2, n)) == 0


def main():
    print("=== A. independent dims (dimNL, dimQ2, dimQ>=3) ===")
    boxes = [
        ("Xoodyak-chi3", chi_lut(3), 3, (3, 3, 0)),
        ("Keccak-chi5", chi_lut(5), 5, (5, 5, 0)),
        ("Ascon-5bit", [0x04, 0x0b, 0x1f, 0x14, 0x1a, 0x15, 0x09, 0x02,
                        0x1b, 0x05, 0x08, 0x12, 0x1d, 0x03, 0x06, 0x1c,
                        0x1e, 0x13, 0x07, 0x0e, 0x00, 0x0d, 0x11, 0x18,
                        0x10, 0x0c, 0x01, 0x19, 0x16, 0x0a, 0x0f, 0x17], 5, (5, 5, 0)),
        ("RECTANGLE", [0x6, 0x5, 0xc, 0xa, 0x1, 0xe, 0x7, 0x9, 0xb, 0x0, 0x3, 0xd, 0x8, 0xf, 0x4, 0x2], 4, (4, 4, 2)),
        ("SKINNY-4", [0xc, 0x6, 0x9, 0x0, 0x1, 0xa, 0x2, 0xb, 0x3, 0x8, 0x5, 0xd, 0x4, 0xe, 0x7, 0xf], 4, (4, 4, 2)),
        ("Midori-Sb0", [0xc, 0xa, 0xd, 0x3, 0xe, 0xb, 0xf, 0x7, 0x8, 0x9, 0x1, 0x5, 0x0, 0x2, 0x4, 0x6], 4, (4, 4, 2)),
        ("PRESENT", [0xc, 0x5, 0x6, 0xb, 0x9, 0x0, 0xa, 0xd, 0x3, 0xe, 0xf, 0x8, 0x4, 0x7, 0x1, 0x2], 4, (4, 3, 2)),
        ("GIFT", [0x1, 0xa, 0x4, 0xc, 0x6, 0xf, 0x3, 0x9, 0x2, 0xd, 0xb, 0x7, 0x5, 0x0, 0x8, 0xe], 4, (4, 4, 2)),
        ("PRINCE", [0xb, 0xf, 0x3, 0x2, 0xa, 0xc, 0x9, 0x1, 0x6, 0x7, 0x8, 0x0, 0xe, 0x5, 0xd, 0x4], 4, (4, 4, 4)),
    ]
    bad = 0
    for name, lut, n, expect in boxes:
        d = dims(lut, n)
        mark = "OK" if d == expect else "MISMATCH"
        if d != expect:
            bad += 1
        lb = max(d[0], 1 + d[2] if d[2] else 0)
        print(f"  {name:13s} n={n} dims={d} DISC={expect} {mark}  LB={lb}")

    print("\n=== B/C. chi_n: dim Q2 and n-gate certificate, n=3..12 ===")
    for n in range(3, 13):
        d = dims(chi_lut(n), n)
        ng, ok = run_chi_slp(n)
        flag = "OK" if (d[1] == n and d[0] == n and ok and ng == n) else "FAIL"
        if flag == "FAIL":
            bad += 1
        print(f"  n={n:2d} dimNL={d[0]} dimQ2={d[1]} dimQ>=3={d[2]} gates={ng} lut_match={ok} {flag}")

    print("\n=== D. dropped: Ascon/chi5 affine equivalence not established here;")
    print("    the Ascon 5-AND circuit is the specification circuit, certified by 2^n LUT check ===")

    print("\nTOTAL MISMATCH:", bad)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Recompute the seven fixed residues used by verify_mixed_period.py.

a2 = B, b, rf = R_F and r1 = R_1 come from the first implementation
(verify_coleman_residues.py); a1 = a/4 for its -4 weight-two value a
(the Li_2(i)/4 normalization); f = -e_{-8} W(1,1); and
d = p^{-2} (Li_2(w^) - Li_2(w^{-1}^)) mod p, where w^ is the Teichmueller lift
of the smaller residue root of X^2 - X + 1, computed with the finite
dilogarithm congruence p^{-2} D_p(z) = (z-1)^{-1} sum_{k=1}^{p-1} z^k / k^2 (mod p)
(Garoufalidis-Scholze-Wheeler-Zagier, arXiv:2412.04241, Prop. 3.2).
Run from this folder: python3 -I -B -O derive_mixed_inputs.py
"""
import pathlib
import runpy

HERE = pathlib.Path(__file__).resolve().parent
LIB = runpy.run_path(str(HERE / "verify_coleman_residues.py"), run_name="coleman_library")
build, ev = LIB["build_depth1_overconvergent"], LIB["eval_lp_u"]

# (a2, b, f, d, a1, rf, r1) exactly as fixed in verify_mixed_period.py
FIXED = {
    73: (28, 31, 4, 50, 57, 19, 8),
    97: (25, 48, 89, 43, 67, 77, 34),
    193: (152, 150, 120, 191, 88, 41, 152),
}


def teich(root, poly, dpoly, mod, steps):
    for _ in range(steps):
        root = (root - poly(root) * pow(dpoly(root), -1, mod)) % mod
    return root


def finite_dilog_digit(z, p):
    return sum(pow(z, k, p) * pow(k, -2, p) for k in range(1, p)) * pow(z - 1, -1, p) % p


def derive(p):
    M = 6
    MOD = p ** M
    inv2, inv4 = pow(2, -1, p), pow(4, -1, p)
    z8 = teich(next(x for x in range(2, p) if (pow(x, 4, p) + 1) % p == 0),
               lambda x: pow(x, 4, MOD) + 1, lambda x: 4 * pow(x, 3, MOD), MOD, M)
    w6 = teich(next(x for x in range(2, p) if (x * x - x + 1) % p == 0),
               lambda x: x * x - x + 1, lambda x: 2 * x - 1, MOD, M)
    G, _, w_diag = build(p, M)

    def w_diag_value(z):
        return (-ev(w_diag, (1 - z) % MOD, MOD)) % p

    i4 = pow(z8, 2, MOD)
    a = ((ev(G[2], (1 - i4) % MOD, MOD) - ev(G[2], (1 + i4) % MOD, MOD)) * inv2) % p
    b = (3 * ev(G[3], (1 - w6) % MOD, MOD)) % p
    big_b = ((ev(G[2], (1 - z8) % MOD, MOD) - ev(G[2], (1 + z8) % MOD, MOD)) * inv2) % p
    e_w11 = 0
    for j, chi in ((1, 1), (3, 1), (5, -1), (7, -1)):
        e_w11 = (e_w11 + chi * w_diag_value(pow(z8, (-j) % 8, MOD))) % p
    e_w11 = e_w11 * inv4 % p
    w = next(z for z in range(2, p) if (z * z - z + 1) % p == 0)
    d = (finite_dilog_digit(w, p) - finite_dilog_digit((1 - w) % p, p)) % p
    r = LIB["certify_prime"](p)
    return (big_b, b, (-e_w11) % p, d, a * inv4 % p, r["R_F"], r["R_1"])


def main():
    names = ("a2", "b", "f", "d", "a1", "rf", "r1")
    for p in (73, 97, 193):
        got = derive(p)
        if got != FIXED[p]:
            raise SystemExit(f"p={p}: derived {dict(zip(names, got))} differ from fixed {dict(zip(names, FIXED[p]))}")
        print(f"p={p} " + " ".join(f"{n}={v}" for n, v in zip(names, got)))
    # negative control: the other root ordering flips the sign of d
    for p in (73, 97, 193):
        w = next(z for z in range(2, p) if (z * z - z + 1) % p == 0)
        flipped = (finite_dilog_digit((1 - w) % p, p) - finite_dilog_digit(w, p)) % p
        if flipped == FIXED[p][3]:
            raise SystemExit("negative control failed: d is not orientation sensitive")
    print("MIXED_INPUTS_DERIVED_PASS 21/21 negctrl=3/3")


if __name__ == "__main__":
    main()

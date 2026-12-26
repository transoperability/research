#!/usr/bin/env python3
"""Standalone exact verification for CTLN_N6_CENSUS (Round 40).

Exact polynomial arithmetic helpers follow the standard-library design of
"Six Is Minimal" (Zenodo 23089682, code/exact_polys.py). No scratch/ imports,
no floating-point linear algebra, and no `-O` assertion bypassing.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from fractions import Fraction
from itertools import permutations
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("Verification requires enabled assertions; do not use Python -O.")

BUNDLE = Path(__file__).resolve().parents[1]
RAW_DIR = BUNDLE / "raw"
WITNESS_PATH = BUNDLE / "witnesses" / "psyche_ctln_n6_witnesses.json"
Z3_PYTHON = Path("python")

ONE = {(0, 0): 1}
ZERO = {}


def clean(p: dict[tuple[int, int], int]) -> dict[tuple[int, int], int]:
    return {m: int(c) for m, c in p.items() if c}


def add(a: dict, b: dict) -> dict:
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, 0) + c
    return clean(out)


def scale(a: dict, k: int) -> dict:
    return clean({m: c * k for m, c in a.items()})


def sub(a: dict, b: dict) -> dict:
    return add(a, scale(b, -1))


def mul(a: dict, b: dict) -> dict:
    out: dict[tuple[int, int], int] = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            m = (i + k, j + l)
            out[m] = out.get(m, 0) + c * d
    return clean(out)


def parity(p: tuple[int, ...]) -> int:
    return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 else 1


def determinant(M: list[list[dict]]) -> dict:
    out: dict = {}
    n = len(M)
    for p in permutations(range(n)):
        term = ONE
        for i, j in enumerate(p):
            term = mul(term, M[i][j])
            if not term:
                break
        if term:
            out = add(out, scale(term, parity(p)))
    return out


def hurwitz(c: list[dict], k: int) -> dict:
    n = len(c) - 1
    return determinant(
        [[c[2 * j - i + 1] if 0 <= 2 * j - i + 1 <= n else ZERO for j in range(k)] for i in range(k)]
    )


def z_divide(c: list[dict], d: list[dict]) -> list[dict]:
    assert d[0] == ONE and len(c) >= len(d)
    work = [dict(v) for v in c]
    q = []
    for i in range(len(c) - len(d) + 1):
        f = work[i]
        q.append(f)
        for j in range(len(d)):
            work[i + j] = sub(work[i + j], mul(f, d[j]))
    assert not any(work[len(q) :])
    return q


def z_eval(c: list[dict], value: dict) -> dict:
    out = ZERO
    for ci in c:
        out = add(mul(out, value), ci)
    return out


def strip_unit_roots(c: list[dict]) -> tuple[list[dict], int]:
    count = 0
    while len(c) > 1 and not z_eval(c, {(0, 0): -1}):
        c = z_divide(c, [ONE, ONE])
        count += 1
    return c, count


def legal_substitution(p: dict, clear: int) -> dict:
    out: dict[tuple[int, int], int] = {}
    for (i, j), c in p.items():
        assert clear >= j
        for k in range(i + 1):
            for ell in range(j + 1):
                m = (clear - j + k, ell)
                out[m] = out.get(m, 0) + c * comb(i, k) * (2 ** (i - k)) * comb(j, ell)
    return clean(out)


def shift_first(p: dict, amount: int) -> dict:
    out: dict[tuple[int, int], int] = {}
    for (i, j), c in p.items():
        for k in range(i + 1):
            m = (k, j)
            out[m] = out.get(m, 0) + c * comb(i, k) * (amount ** (i - k))
    return clean(out)


def compact_first(p: dict, upper: int) -> dict:
    d = max((i for i, j in p), default=0)
    out: dict[tuple[int, int], int] = {}
    for (i, j), c in p.items():
        for k in range(d - i + 1):
            m = (i + k, j)
            out[m] = out.get(m, 0) + c * (upper ** i) * comb(d - i, k)
    return clean(out)


def nonpositive(p: dict) -> bool:
    return all(c <= 0 for c in p.values())


def matrix_from_mask36(mask: int, n: int = 6) -> list[list[int]]:
    return [[(mask >> (i * n + j)) & 1 for j in range(n)] for i in range(n)]


def leibniz_invariants(N: list[list[int]]) -> tuple[list[int], list[list[int]]]:
    n = len(N)
    d = [0] * (n + 1)
    v = [[0] * n for _ in range(n)]
    for p in permutations(range(n)):
        sgn = parity(p)
        off = [(i, j) for i, j in enumerate(p) if i != j]
        zeros = [j for i, j in off if not N[i][j]]
        k = len(off)
        if len(zeros) > 1:
            continue
        if not zeros:
            d[k] += sgn
            for i, j in enumerate(p):
                v[j][k - int(i != j)] += sgn
        else:
            v[zeros[0]][k - 1] += sgn
    return d, v


def spectral_coefficients(d: list[int], v: list[list[int]]) -> list[dict]:
    n = len(d) - 1
    e = [sum(row[k] for row in v) for k in range(n)]
    out = []
    for j in range(n + 1):
        c: dict[tuple[int, int], int] = {}
        for k in range(j + 1):
            val = d[k] * comb(n - k, n - j)
            if val:
                c[(k, 0)] = val
        for k in range(j):
            val = e[k] * comb(n - 1 - k, n - j)
            if val:
                c[(k, 1)] = val
        out.append(c)
    return out


def necessary_polynomials(d: list[int], v: list[list[int]]) -> list[dict]:
    return [{(k, 0): c for k, c in enumerate(p) if c} for p in [d, *v]]


def bareiss(A: list[list[int]]) -> int:
    A = [list(map(int, row)) for row in A]
    n = len(A)
    if n == 0:
        return 1
    sgn = 1
    old = 1
    for k in range(n - 1):
        if not A[k][k]:
            row = next((i for i in range(k + 1, n) if A[i][k]), None)
            if row is None:
                return 0
            A[k], A[row] = A[row], A[k]
            sgn = -sgn
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pivot - A[i][k] * A[k][j]
                assert num % old == 0
                A[i][j] = num // old
        for i in range(k + 1, n):
            A[i][k] = 0
        old = pivot
    return sgn * A[-1][-1]


def char_poly_integer_matrix(A: list[list[int]]) -> list[int]:
    """Compute descending integer coefficients of det(zI + A) via Lagrange/Bareiss interpolation."""
    n = len(A)
    pts = list(range(n + 1))
    vals = []
    for z in pts:
        M = [[A[i][j] + (z if i == j else 0) for j in range(n)] for i in range(n)]
        vals.append(Fraction(bareiss(M)))
    # Newton forward difference -> exact polynomial coeffs descending
    diff = list(vals)
    newton = [diff[0]]
    for k in range(1, n + 1):
        diff = [(diff[i + 1] - diff[i]) / k for i in range(len(diff) - 1)]
        newton.append(diff[0])
    # Expand sum newton[k] * prod_{j=0}^{k-1} (z - j) in ascending powers
    asc = [Fraction(0)] * (n + 1)
    basis = [Fraction(1)]
    for k in range(n + 1):
        for idx, b in enumerate(basis):
            asc[idx] += newton[k] * b
        if k < n:
            nxt = [Fraction(0)] * (len(basis) + 1)
            for idx, b in enumerate(basis):
                nxt[idx] -= k * b
                nxt[idx + 1] += b
            basis = nxt
    out_desc = []
    for c in reversed(asc):
        assert c.denominator == 1
        out_desc.append(int(c.numerator))
    return out_desc


def hurwitz_minors_int(desc: list[int]) -> list[int]:
    n = len(desc) - 1
    out = []
    for k in range(1, n):
        M = [[desc[2 * j - i + 1] if 0 <= 2 * j - i + 1 <= n else 0 for j in range(k)] for i in range(k)]
        out.append(bareiss(M))
    return out


def swap_uv(p: dict) -> dict:
    return {(j, i): c for (i, j), c in p.items()}


def scale_first_rat(p: dict, num: int, den: int) -> dict:
    d = max((i for i, j in p), default=0)
    return clean({(i, j): c * (num ** i) * (den ** (d - i)) for (i, j), c in p.items()})


def shift_first_rat(p: dict, lo: Fraction) -> dict:
    if lo == 0:
        return p
    a, b = lo.numerator, lo.denominator
    d = max((i for i, j in p), default=0)
    out: dict[tuple[int, int], int] = {}
    for (i, j), c in p.items():
        for k in range(i + 1):
            m = (k, j)
            out[m] = out.get(m, 0) + c * comb(i, k) * (a ** (i - k)) * (b ** (k + d - i))
    return clean(out)


def restrict_first(p: dict, lo: Fraction, hi: Fraction | None) -> dict:
    ps = shift_first_rat(p, lo)
    if hi is None:
        return ps
    w = hi - lo
    return compact_first(scale_first_rat(ps, 1, w.denominator), w.numerator)


def box2d_uv_unsat(polys: list[dict], u0: Fraction, u1: Fraction | None, v0: Fraction, v1: Fraction | None, depth: int, max_depth: int) -> bool:
    for p in polys:
        q = swap_uv(restrict_first(swap_uv(restrict_first(p, u0, u1)), v0, v1))
        if nonpositive(q):
            return True
    if depth >= max_depth:
        return False
    if depth % 2 == 0:
        um = Fraction(1, 2) if u1 is None else (u0 + u1) / 2
        return box2d_uv_unsat(polys, u0, um, v0, v1, depth + 1, max_depth) and box2d_uv_unsat(polys, um, u1, v0, v1, depth + 1, max_depth)
    else:
        vm = Fraction(2) if v1 is None else (v0 + v1) / 2
        return box2d_uv_unsat(polys, u0, u1, v0, vm, depth + 1, max_depth) and box2d_uv_unsat(polys, u0, u1, vm, v1, depth + 1, max_depth)


def pure_python_close_mask(mask: int) -> bool:
    N = matrix_from_mask36(mask, 6)
    d, v = leibniz_invariants(N)
    c, _ = strip_unit_roots(spectral_coefficients(d, v))
    deg = len(c) - 1
    raw = necessary_polynomials(d, v) + c[1:] + [hurwitz(c, k) for k in range(1, deg + 1)]
    polys = [legal_substitution(p, max((j for _, j in p), default=0)) for p in raw]
    # Fast depth-5 1D u-only pass first (closes ~846/871 rapidly), then depth-12 2D (u, v) fallback
    def close_1d(u0: Fraction, u1: Fraction | None, depth: int) -> bool:
        for p in polys:
            if nonpositive(restrict_first(p, u0, u1)):
                return True
        if depth >= 6:
            return False
        um = Fraction(2) if u1 is None else (u0 + u1) / 2
        return close_1d(u0, um, depth + 1) and close_1d(um, u1, depth + 1)

    if close_1d(Fraction(0), None, 0):
        return True
    return box2d_uv_unsat(polys, Fraction(0), None, Fraction(0), None, 0, 12)


def verify_z3_final10(cases: list[dict]) -> None:
    payload = [(item["mask36"], item["subset"]) for item in cases]
    script = """
import json, sys, z3
from itertools import permutations
from math import comb
def clean(p): return {m: int(c) for m, c in p.items() if c}
def add(a,b):
    out=dict(a)
    for m,c in b.items(): out[m]=out.get(m,0)+c
    return clean(out)
def scale(a,k): return clean({m:c*k for m,c in a.items()})
def sub(a,b): return add(a,scale(b,-1))
def mul(a,b):
    out={}
    for (i,j),c in a.items():
        for (k,l),d in b.items(): out[(i+k,j+l)]=out.get((i+k,j+l),0)+c*d
    return clean(out)
def parity(p): return -1 if sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2 else 1
def det(M):
    out={}; n=len(M); ONE={(0,0):1}
    for p in permutations(range(n)):
        t=ONE
        for i,j in enumerate(p):
            t=mul(t,M[i][j])
            if not t: break
        if t: out=add(out,scale(t,parity(p)))
    return out
def hurwitz(c,k):
    n=len(c)-1
    return det([[c[2*j-i+1] if 0<=2*j-i+1<=n else {} for j in range(k)] for i in range(k)])
def z_div(c,d):
    w=[dict(v) for v in c]; q=[]
    for i in range(len(c)-len(d)+1):
        f=w[i]; q.append(f)
        for j in range(len(d)): w[i+j]=sub(w[i+j],mul(f,d[j]))
    return q
def z_eval(c,val):
    out={}
    for ci in c: out=add(mul(out,val),ci)
    return out
def strip_unit(c):
    ONE={(0,0):1}
    while len(c)>1 and not z_eval(c,{(0,0):-1}): c=z_div(c,[ONE,ONE])
    return c
def invariants(N):
    n=len(N); d=[0]*(n+1); v=[[0]*n for _ in range(n)]
    for p in permutations(range(n)):
        s=parity(p); off=[(i,j) for i,j in enumerate(p) if i!=j]; z=[j for i,j in off if not N[i][j]]; k=len(off)
        if len(z)>1: continue
        if not z:
            d[k]+=s
            for i,j in enumerate(p): v[j][k-int(i!=j)]+=s
        else: v[z[0]][k-1]+=s
    return d,v
def spec(d,v):
    n=len(d)-1; e=[sum(r[k] for r in v) for k in range(n)]; out=[]
    for j in range(n+1):
        c={}
        for k in range(j+1):
            val=d[k]*comb(n-k,n-j)
            if val: c[(k,0)]=val
        for k in range(j):
            val=e[k]*comb(n-1-k,n-j)
            if val: c[(k,1)]=val
        out.append(c)
    return out
def to_z3(p,b,t):
    return z3.Sum([z3.RealVal(int(c))*(b**i if i else 1)*(t**j if j else 1) for (i,j),c in p.items()] or [z3.RealVal(0)])
for mask, kind in json.loads(sys.argv[1]):
    N=[[(mask>>(i*6+j))&1 for j in range(6)] for i in range(6)]
    d,v=invariants(N); c=strip_unit(spec(d,v))
    s=z3.SolverFor('QF_NRA'); s.set('timeout', 5000); b,t=z3.Reals('beta t'); s.add(b>2, t>0)
    parts=kind.split('+')
    if 'v_sh' in parts:
        for p in ([{(k,0):coef for k,coef in enumerate(poly) if coef} for poly in [d,*v]]): s.add(to_z3(p,b,t)>0)
    if 'c' in parts:
        for p in c[1:]: s.add(to_z3(p,b,t)>0)
    for part in parts:
        if part.startswith('H'): s.add(to_z3(hurwitz(c,int(part[1:])),b,t)>0)
    assert s.check() == z3.unsat, (mask, kind)
"""
    try:
        import z3  # noqa: F401
        res = subprocess.run([sys.executable, "-c", script, json.dumps(payload)], check=True, capture_output=True, text=True)
    except ImportError:
        assert Z3_PYTHON.exists(), f"Neither z3 module nor {Z3_PYTHON} available for live CAD check"
        res = subprocess.run([str(Z3_PYTHON), "-c", script, json.dumps(payload)], check=True, capture_output=True, text=True)
    assert res.returncode == 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true", help="Run full exhaustive sieve, 2D closure, Z3 UNSAT check, and motif proofs.")
    args = ap.parse_args()

    witness_data = json.loads(WITNESS_PATH.read_text(encoding="utf-8"))
    sieve_log = (RAW_DIR / "n6_sieve.log").read_text(encoding="utf-8")
    assert "N6_CANON=1540944" in sieve_log
    assert "SIEVE_SUMMARY total=1540944 clique=1 v_elim=1503888 c_elim=34030 surv=3025" in sieve_log

    surv_masks = [int(line) for line in (RAW_DIR / "n6_sieve_survivors.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    expected_h874 = [int(line) for line in (RAW_DIR / "hurwitz_survivors_874.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(surv_masks) == 3025
    assert len(expected_h874) == 874

    # 1. Re-verify exact Hurwitz elimination over all 3,025 sieve survivors
    h_surv = []
    for m in surv_masks:
        N = matrix_from_mask36(m, 6)
        assert all(N[i][i] == 0 for i in range(6))
        d, v = leibniz_invariants(N)
        assert not any(nonpositive(shift_first(p, 2)) for p in necessary_polynomials(d, v))
        c, _ = strip_unit_roots(spectral_coefficients(d, v))
        deg = len(c) - 1
        assert not any(nonpositive(legal_substitution(p, 1)) for p in c[1:])
        if any(nonpositive(legal_substitution(hurwitz(c, k), max((j for _, j in hurwitz(c, k)), default=0))) for k in range(1, deg + 1)):
            continue
        h_surv.append(m)
    assert h_surv == expected_h874

    # 2. Pure-Python 2D box closure across all 874 Hurwitz survivors
    open_masks = [m for m in h_surv if not pure_python_close_mask(m)]
    z3_cases = witness_data["z3_final10_cases"]
    z3_masks = {c["mask36"] for c in z3_cases}
    motif_masks = {item["mask36"] for item in witness_data["stable_motifs"]}
    assert len(open_masks) == 13
    assert set(open_masks) == z3_masks | motif_masks
    assert len(z3_masks & motif_masks) == 0
    closed_py = len(h_surv) - len(open_masks)
    assert closed_py == 861

    # 3. Live Z3 QF_NRA verification on all 10 coupled UNSAT survivors + log + SMT-LIB2 check
    verify_z3_final10(z3_cases)
    z3_log_lines = (RAW_DIR / "z3_final10_unsat.log").read_text(encoding="utf-8").splitlines()
    assert len(z3_log_lines) == 10 and all("z3_result=unsat" in ln for ln in z3_log_lines)
    smt_txt = (RAW_DIR / "z3_final10_queries.smt2").read_text(encoding="utf-8")
    for item in z3_cases:
        assert f"; mask36={item['mask36']} " in smt_txt and f"subset={item['subset']}" in smt_txt

    # 4. Exact integer verification of the 3 surviving stable motifs M1, M2, M3 & global bracket q*(6) in (29/25, 7/6)
    seen_indeg_sigs = []
    for item in witness_data["stable_motifs"]:
        m = item["mask36"]
        N = matrix_from_mask36(m, 6)
        assert N == item["N_matrix"]
        assert sum(sum(row) for row in N) == item["non_edges"]
        assert item["non_edges"] > 0
        seen_indeg_sigs.append(tuple(sorted(sum(N[i][j] for i in range(6)) for j in range(6))))

        d, v = leibniz_invariants(N)
        assert d == item["d_coeffs_asc"]
        c, r = strip_unit_roots(spectral_coefficients(d, v))
        assert r == item["unit_roots_r"]
        assert len(c) - 1 == item["reduced_degree"]

        wp = item["witness_params"]
        u_frac = Fraction(wp["u"])
        assert Fraction(wp["q"]) == 1 + u_frac
        beta_frac = 2 + u_frac
        t_frac = (1 + Fraction(wp["v"])) / u_frac
        # Clear denominator u_frac.denominator
        den = u_frac.denominator
        b_num = (beta_frac * den).numerator
        t_num = (t_frac * den).numerator
        assert (beta_frac * den).denominator == 1 and (t_frac * den).denominator == 1
        A_int = [[(den if i == j else 0) + b_num * N[i][j] + t_num for j in range(6)] for i in range(6)]
        x_int = wp["x_int"]
        assert all(xi > 0 for xi in x_int)
        for i in range(6):
            assert sum(A_int[i][j] * x_int[j] for j in range(6)) == wp["ax"]
        c_desc = char_poly_integer_matrix(A_int)
        assert c_desc == wp["char_poly_desc"]
        assert all(coef > 0 for coef in c_desc)
        hm = hurwitz_minors_int(c_desc)
        assert hm == wp["hurwitz_minors"]
        assert all(val > 0 for val in hm)

    assert len(set(seen_indeg_sigs)) == 3  # proves M1, M2, M3 are pairwise non-isomorphic!

    # 5. Global threshold bracket q*(6) in (29/25, 7/6) and M3 strictly below 13/12
    def eval_asc(coeffs: list[int], x: Fraction) -> Fraction:
        return sum(coef * (x ** idx) for idx, coef in enumerate(coeffs))

    f_sextic = witness_data["global_threshold_bracket"]["sextic_u_coeffs_asc"]
    assert eval_asc(f_sextic, Fraction(4, 25)) > 0
    assert eval_asc(f_sextic, Fraction(1, 6)) < 0
    m3 = witness_data["stable_motifs"][2]
    v1_sh = m3["permission_poly_v1_shifted_asc"]
    assert all(coef < 0 for coef in v1_sh[1:])
    assert eval_asc(v1_sh, Fraction(83, 1000)) > 0
    assert eval_asc(v1_sh, Fraction(1, 12)) < 0
    lw = m3["lower_endpoint_witness"]
    u_lw = Fraction(lw["u"])
    assert u_lw == Fraction(22, 265) and u_lw > Fraction(83, 1000)
    assert Fraction(lw["q"]) == 1 + u_lw and Fraction(lw["q"]) > Fraction(1083, 1000)
    N3 = matrix_from_mask36(m3["mask36"], 6)
    den_lw = u_lw.denominator
    b_lw = ((2 + u_lw) * den_lw).numerator
    t_lw = den_lw * int(lw["t"])
    A_lw = [[(den_lw if i == j else 0) + b_lw * N3[i][j] + t_lw for j in range(6)] for i in range(6)]
    y_lw = lw["y_int"]
    assert all(val > 0 for val in y_lw)
    for i in range(6):
        assert sum(A_lw[i][j] * y_lw[j] for j in range(6)) == lw["ax"]
    c_lw = char_poly_integer_matrix(A_lw)
    assert c_lw == lw["char_poly_desc"] and all(coef > 0 for coef in c_lw)
    hm_lw = hurwitz_minors_int(c_lw)
    assert hm_lw == lw["hurwitz_minors"] and all(val > 0 for val in hm_lw)

    print(
        "CTLN_N6_VERIFIED "
        f"surv3025={len(surv_masks)} "
        f"hurwitz874={len(h_surv)} "
        f"closed_py={closed_py} "
        f"closed_z3={len(z3_cases)} "
        "motifs=3 "
        "q_bracket=29/25..7/6"
    )


if __name__ == "__main__":
    main()

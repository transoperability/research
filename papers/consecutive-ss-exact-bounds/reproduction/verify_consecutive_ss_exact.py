"""Exact Rational Verification Suite for (k, n)-Consecutive Secret Sharing.

Pure Python 3.9 stdlib-only (-I -B -O), ZERO float, ZERO assert.

Verifies:
  1. Theorem 1 (Universal F_3-Linear Upper Bound):
     Explicit F_3-linear scheme achieving sigma_lin(C_{k, n}) <= (k + 1) / 2
     (in particular sigma_lin(C_{3, n}) <= 2 for all n >= 4) checked exhaustively
     over ALL 2^n subsets via exact F_3 Gaussian elimination for:
       circle (3, n) for n = 4..9 and circle (4, n) for n = 6..8.
  2. Theorem 2 (Exact Full-Space 2^n Shannon Polymatroid Lower Bounds):
     Solves exact Fraction Simplex in orbit space (D_n for circle, Z_2 for line),
     writes machine-readable exact rational Farkas certificates to
     `farkas_certificates_exact.json`, and INDEPENDENTLY verifies every certificate
     in the FULL 2^n subset space (ZERO symmetry assumption in the verifier!):
       circle (3, 7) >= 23/12
       circle (3, 8) >= 27/14
       circle (3, 9) >= 39/20
       circle (4, 8) >= 7/4
       circle (5, 8) >= 7/4
       circle (5, 7) >= 3/2
       line   (3, 5) >= 3/2
       line   (3, 6) >= 5/3
       line   (3, 7) >= 7/4
  3. Three Negative Controls (NEGCTRL-1, NEGCTRL-2, NEGCTRL-3).

Usage:
  /usr/bin/python3 -I -B -O verify_consecutive_ss_exact.py [--verify-only]
"""
from fractions import Fraction
import json
import os
import sys
import time


def popcount(x):
    return bin(x).count("1")


def is_circle_qual(mask, k, n):
    for start in range(n):
        ok = True
        for d in range(k):
            if not ((mask >> ((start + d) % n)) & 1):
                ok = False
                break
        if ok:
            return True
    return False


def is_line_qual(mask, k, n):
    for start in range(n - k + 1):
        ok = True
        for d in range(k):
            if not ((mask >> (start + d)) & 1):
                ok = False
                break
        if ok:
            return True
    return False


def apply_dn_perm(mask, n, shift, flip):
    out = 0
    for i in range(n):
        if (mask >> i) & 1:
            j = (n - 1 - i) if flip else i
            j = (j + shift) % n
            out |= 1 << j
    return out


def canon_dn(mask, n):
    best = mask
    for flip in (0, 1):
        for shift in range(n):
            m = apply_dn_perm(mask, n, shift, flip)
            if m < best:
                best = m
    return best


def apply_z2_perm(mask, n, flip):
    if not flip:
        return mask
    out = 0
    for i in range(n):
        if (mask >> i) & 1:
            out |= 1 << (n - 1 - i)
    return out


def canon_z2(mask, n):
    rev = apply_z2_perm(mask, n, 1)
    return mask if mask <= rev else rev


# ---------------------------------------------------------------------------
# PART 1: Exhaustive F_3-Linear Upper Bound Verifier (Theorem 1)
# ---------------------------------------------------------------------------

def f3_in_rowspace(rows, target, ncols):
    """Exact Gaussian elimination over F_3: return True iff target in span(rows)."""
    basis = {}
    for r in rows:
        vec = [x % 3 for x in r]
        for col in range(ncols):
            v = vec[col]
            if v == 0:
                continue
            if col in basis:
                brow = basis[col]
                for c in range(col, ncols):
                    vec[c] = (vec[c] - v * brow[c]) % 3
            else:
                inv = 1 if v == 1 else 2  # in F_3: 1^-1 = 1, 2^-1 = 2
                basis[col] = [(x * inv) % 3 for x in vec]
                break
    t = [x % 3 for x in target]
    for col in range(ncols):
        v = t[col]
        if v == 0:
            continue
        if col in basis:
            brow = basis[col]
            for c in range(col, ncols):
                t[c] = (t[c] - v * brow[c]) % 3
        else:
            return False
    return all(x == 0 for x in t)


def build_f3_circle_scheme(k, n, sabotage_collinear=False):
    """Build explicit F_3-linear scheme for (k, n)-circle-consecutive with ratio (k+1)/2.
    Secret is (S_0, S_1) in F_3^2 (columns 0, 1).
    For each i in 0..n-1, H_i uses (k-1) fresh random variables r_{i,0}..r_{i,k-2}.
    Total columns = 2 + n*(k-1).
    """
    ncols = 2 + n * (k - 1)
    # Choose v_0..v_{n-1} in F_3^2 so adjacent v_i, v_{i+1 mod n} are linearly independent.
    vecs = []
    for i in range(n):
        if sabotage_collinear and i in (0, 1):
            vecs.append((1, 0))
        elif n % 2 == 1 and i == n - 1:
            vecs.append((1, 1))
        else:
            vecs.append((1, 0) if (i % 2 == 0) else (0, 1))

    party_rows = [[] for _ in range(n)]
    for i in range(n):
        base = 2 + i * (k - 1)
        # Participants i, i+1, ..., i+k-2 get r_{i,0}, ..., r_{i,k-2}
        for t in range(k - 1):
            row = [0] * ncols
            row[base + t] = 1
            party_rows[(i + t) % n].append(row)
        # Participants (i - 1) mod n and (i + k - 1) mod n BOTH get v_i . S - sum r_{i,t}
        row_last = [0] * ncols
        row_last[0] = vecs[i][0] % 3
        row_last[1] = vecs[i][1] % 3
        for t in range(k - 1):
            row_last[base + t] = 2  # -1 mod 3
        party_rows[(i - 1) % n].append(row_last)
        party_rows[(i + k - 1) % n].append(list(row_last))
    return party_rows, ncols


def verify_f3_circle_scheme(k, n, sabotage_collinear=False):
    """Exhaustively check reconstruction AND perfect secrecy over ALL 2^n subsets."""
    party_rows, ncols = build_f3_circle_scheme(k, n, sabotage_collinear=sabotage_collinear)
    max_shares = max(len(r) for r in party_rows)
    ratio = Fraction(max_shares, 2)
    # Target vectors for S_0 and S_1, plus all 8 nonzero linear combinations of (S_0, S_1)
    # Perfect secrecy for a 2-symbol linear secret <=> NO nonzero combination a*S_0 + b*S_1
    # lies in rowspace(M_U)! (Standard linear secret sharing secrecy criterion.)
    e0 = [1, 0] + [0] * (ncols - 2)
    e1 = [0, 1] + [0] * (ncols - 2)
    nonzero_secret_targets = []
    for a in (0, 1, 2):
        for b in (0, 1, 2):
            if a == 0 and b == 0:
                continue
            nonzero_secret_targets.append([a, b] + [0] * (ncols - 2))

    recon_fail = 0
    secrecy_fail = 0
    for mask in range(1 << n):
        rows = []
        for p in range(n):
            if (mask >> p) & 1:
                rows.extend(party_rows[p])
        if is_circle_qual(mask, k, n):
            if not (f3_in_rowspace(rows, e0, ncols) and f3_in_rowspace(rows, e1, ncols)):
                recon_fail += 1
        else:
            for tgt in nonzero_secret_targets:
                if f3_in_rowspace(rows, tgt, ncols):
                    secrecy_fail += 1
                    break
    ok = (recon_fail == 0 and secrecy_fail == 0 and ratio == Fraction(k + 1, 2))
    return ok, ratio, recon_fail, secrecy_fail


# ---------------------------------------------------------------------------
# PART 2: Exact Orbit-Reduced Simplex & Full-Space 2^n Farkas Verifier
# ---------------------------------------------------------------------------

def solve_orbit_farkas(kind, k, n):
    """Solve exact Fraction Shannon LP in orbit space and return explicit orbit certificate."""
    N_all = 1 << n
    if kind == "circle":
        qual = [is_circle_qual(m, k, n) for m in range(N_all)]
        canon_fn = lambda m: canon_dn(m, n)
    else:
        qual = [is_line_qual(m, k, n) for m in range(N_all)]
        canon_fn = lambda m: canon_z2(m, n)

    orb_map = {}
    mask_to_orb = [-1] * N_all
    for m in range(1, N_all):
        cm = canon_fn(m)
        if cm not in orb_map:
            orb_map[cm] = len(orb_map)
        mask_to_orb[m] = orb_map[cm]
    num_orb = len(orb_map)
    single_orbs = sorted(set(mask_to_orb[1 << v] for v in range(n)))

    seen_ineqs = {}
    ineq_witness = {}

    def add_ineq(d, rhs, wit):
        items = tuple(sorted((o, c) for o, c in d.items() if c != 0))
        if not items:
            return
        prev = seen_ineqs.get(items)
        if prev is None or rhs > prev:
            seen_ineqs[items] = rhs
            ineq_witness[items] = wit

    full = N_all - 1
    for v in range(n):
        A = full ^ (1 << v)
        add_ineq({mask_to_orb[full]: 1, mask_to_orb[A]: -1}, 0, ("mono", full, A))

    for A in range(N_all):
        for v in range(n):
            if (A >> v) & 1:
                continue
            B = A | (1 << v)
            if (not qual[A]) and qual[B]:
                d = {mask_to_orb[B]: 1}
                if A != 0:
                    oa = mask_to_orb[A]
                    d[oa] = d.get(oa, 0) - 1
                add_ineq(d, 1, ("auth", B, A))

    for A in range(N_all):
        for i in range(n):
            if (A >> i) & 1:
                continue
            for j in range(i + 1, n):
                if (A >> j) & 1:
                    continue
                Ai = A | (1 << i)
                Aj = A | (1 << j)
                Aij = Ai | (1 << j)
                d = {}
                for m, c in ((Ai, 1), (Aj, 1), (Aij, -1)):
                    o = mask_to_orb[m]
                    d[o] = d.get(o, 0) + c
                if A != 0:
                    o = mask_to_orb[A]
                    d[o] = d.get(o, 0) - 1
                rhs_g = (
                    (1 if qual[Ai] else 0)
                    + (1 if qual[Aj] else 0)
                    - (1 if qual[Aij] else 0)
                    - (1 if qual[A] else 0)
                )
                rhs = 1 if rhs_g > 0 else 0
                add_ineq(d, rhs, ("sub", A, i, j, rhs))

    ineq_list = list(seen_ineqs.items())
    M = len(ineq_list)
    n_caps = len(single_orbs)
    n_rows = num_orb + 1
    idx_cap = M
    idx_s = M + n_caps
    rhs_col = M + n_caps + n_rows

    tab = [{idx_s + o: Fraction(1)} for o in range(num_orb)]
    basis = [idx_s + o for o in range(num_orb)]
    tab.append({idx_s + num_orb: Fraction(1), rhs_col: Fraction(1)})
    basis.append(idx_s + num_orb)

    obj = {}
    for j, (items, rhs) in enumerate(ineq_list):
        for o, c in items:
            tab[o][j] = Fraction(c)
        if rhs:
            obj[j] = Fraction(-rhs)
    for ci, o in enumerate(single_orbs):
        tab[o][idx_cap + ci] = Fraction(-1)
        tab[num_orb][idx_cap + ci] = Fraction(1)

    steps = 0
    while True:
        rc = dict(obj)
        for i in range(n_rows):
            ob = obj.get(basis[i])
            if ob:
                for col, val in tab[i].items():
                    if col < rhs_col:
                        rc[col] = rc.get(col, Fraction(0)) - ob * val
        enter = -1
        best_rc = Fraction(0)
        if steps < 500:
            for col, val in rc.items():
                if col < rhs_col and val < best_rc:
                    best_rc = val
                    enter = col
        else:
            for col in sorted(rc.keys()):
                if col < rhs_col and rc[col] < 0:
                    enter = col
                    break
        if enter == -1:
            break
        leave = -1
        min_r = None
        for i in range(n_rows):
            a = tab[i].get(enter, Fraction(0))
            if a > 0:
                rv = tab[i].get(rhs_col, Fraction(0)) / a
                if min_r is None or rv < min_r or (rv == min_r and basis[i] < basis[leave]):
                    min_r = rv
                    leave = i
        piv = tab[leave][enter]
        prow = {c: v / piv for c, v in tab[leave].items()}
        tab[leave] = prow
        for i in range(n_rows):
            if i == leave:
                continue
            fac = tab[i].get(enter)
            if fac:
                ri = tab[i]
                for c, pv in prow.items():
                    nv = ri.get(c, Fraction(0)) - fac * pv
                    if nv:
                        ri[c] = nv
                    elif c in ri:
                        del ri[c]
        basis[leave] = enter
        steps += 1

    opt = -sum(obj.get(basis[i], Fraction(0)) * tab[i].get(rhs_col, Fraction(0)) for i in range(n_rows))
    active = []
    for i in range(n_rows):
        b = basis[i]
        val = tab[i].get(rhs_col, Fraction(0))
        if val > 0 and b < M:
            items, rhs = ineq_list[b]
            wit = ineq_witness[items]
            active.append({
                "y": f"{val.numerator}/{val.denominator}",
                "rhs": rhs,
                "witness": list(wit),
            })
    return {
        "kind": kind,
        "k": k,
        "n": n,
        "exact_lb": f"{opt.numerator}/{opt.denominator}",
        "num_orbits": num_orb,
        "num_ineqs": M,
        "simplex_steps": steps,
        "active_orbit_ineqs": active,
    }


def verify_cert_fullspace(cert, perturb_drop_first=False):
    """INDEPENDENT FULL 2^n-SPACE FARKAS VERIFIER (ZERO SYMMETRY ASSUMPTION).

    Expands each orbit-averaged inequality over its symmetry group (2n elements of D_n
    for circle, 2 elements of Z_2 for line), verifies EVERY individual elementary Shannon
    inequality directly against the ground-truth access structure qual[mask], and checks:
      1. Every multiplier y > 0.
      2. For EVERY non-singleton subset mask (popcount(mask) >= 2):
           net coefficient c[mask] <= 0.
      3. For singletons (popcount(mask) == 1):
           sum_{v=0}^{n-1} max(0, c[1 << v]) <= 1.
      4. Total RHS sum equals cert['exact_lb'] exactly!
    """
    kind = cert["kind"]
    k = cert["k"]
    n = cert["n"]
    expected = Fraction(cert["exact_lb"])
    N_all = 1 << n
    is_qual = is_circle_qual if kind == "circle" else is_line_qual
    qual = [is_qual(m, k, n) for m in range(N_all)]

    if kind == "circle":
        group = [(shift, flip) for flip in (0, 1) for shift in range(n)]
        g_size = 2 * n
        perm_fn = lambda m, g: apply_dn_perm(m, n, g[0], g[1])
        perm_elem = lambda v, g: ((n - 1 - v) if g[1] else v + g[0]) % n
    else:
        group = [0, 1]
        g_size = 2
        perm_fn = lambda m, g: apply_z2_perm(m, n, g)
        perm_elem = lambda v, g: (n - 1 - v) if g else v

    # Fix perm_elem for circle (parentheses!)
    def map_vertex(v, g):
        if kind == "circle":
            j = (n - 1 - v) if g[1] else v
            return (j + g[0]) % n
        return (n - 1 - v) if g else v

    coeff = [Fraction(0)] * N_all
    total_rhs = Fraction(0)

    active = cert["active_orbit_ineqs"]
    if perturb_drop_first and len(active) > 0:
        active = active[1:]

    for entry in active:
        y = Fraction(entry["y"])
        if y <= 0:
            return False, "NONPOSITIVE_MULTIPLIER"
        wit = entry["witness"]
        wtype = wit[0]
        w_elem = y / g_size

        for g in group:
            if wtype == "mono":
                full_m = perm_fn(wit[1], g)
                sub_m = perm_fn(wit[2], g)
                if full_m != N_all - 1 or (sub_m & full_m) != sub_m:
                    return False, "INVALID_MONO"
                coeff[full_m] += w_elem
                coeff[sub_m] -= w_elem
            elif wtype == "auth":
                B = perm_fn(wit[1], g)
                A = perm_fn(wit[2], g)
                if (A & B) != A or qual[A] or (not qual[B]):
                    return False, "INVALID_AUTH"
                coeff[B] += w_elem
                if A != 0:
                    coeff[A] -= w_elem
                total_rhs += w_elem
            elif wtype == "sub":
                A = perm_fn(wit[1], g)
                vi = map_vertex(wit[2], g)
                vj = map_vertex(wit[3], g)
                if vi == vj or ((A >> vi) & 1) or ((A >> vj) & 1):
                    return False, "INVALID_SUB_ELEM"
                Ai = A | (1 << vi)
                Aj = A | (1 << vj)
                Aij = Ai | (1 << vj)
                rhs_true = (
                    (1 if qual[Ai] else 0)
                    + (1 if qual[Aj] else 0)
                    - (1 if qual[Aij] else 0)
                    - (1 if qual[A] else 0)
                )
                rhs_claimed = wit[4]
                if rhs_claimed > (1 if rhs_true > 0 else 0):
                    return False, "INVALID_SUB_RHS"
                coeff[Ai] += w_elem
                coeff[Aj] += w_elem
                coeff[Aij] -= w_elem
                if A != 0:
                    coeff[A] -= w_elem
                if rhs_claimed:
                    total_rhs += w_elem
            else:
                return False, "UNKNOWN_WITNESS_TYPE"

    # Check dual feasibility across EVERY mask in 1 .. 2^n - 1
    single_pos_sum = Fraction(0)
    for m in range(1, N_all):
        c = coeff[m]
        if popcount(m) == 1:
            if c > 0:
                single_pos_sum += c
        else:
            if c > 0:
                return False, f"NON_SINGLETON_POS(mask={m}, coeff={c})"

    if single_pos_sum > 1:
        return False, f"SINGLETON_BUDGET_EXCEEDED({single_pos_sum})"
    if total_rhs != expected:
        return False, f"RHS_MISMATCH({total_rhs} != {expected})"
    return True, f"PASS(budget={single_pos_sum}, lb={total_rhs}, 2^n={N_all})"


def main():
    t0 = time.time()
    verify_only = ("--verify-only" in sys.argv)
    here = os.path.dirname(os.path.abspath(__file__))
    cert_path = os.path.join(here, "farkas_certificates_exact.json")

    all_ok = True
    print("=== PART 1: Exhaustive F_3-Linear Upper Bound (Theorem 1: sigma_lin <= (k+1)/2) ===")
    ub_cases = [(3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (3, 9), (4, 6), (4, 7), (4, 8)]
    for k, n in ub_cases:
        t1 = time.time()
        ok, ratio, rf, sf = verify_f3_circle_scheme(k, n)
        print(f"  circle ({k}, {n}): ratio={ratio} | subsets={1<<n:4d} | recon_fail={rf} secrecy_fail={sf} | PASS={ok} ({time.time()-t1:.2f}s)")
        if not ok:
            all_ok = False

    print("\n=== PART 2: Exact Full-Space 2^n Shannon Polymatroid Lower Bounds (Theorem 2) ===")
    targets = [
        ("circle", 3, 4, "1"),
        ("circle", 3, 5, "3/2"),
        ("circle", 3, 6, "3/2"),
        ("circle", 3, 7, "23/12"),
        ("circle", 3, 8, "27/14"),
        ("circle", 3, 9, "39/20"),
        ("circle", 4, 8, "7/4"),
        ("circle", 5, 7, "3/2"),
        ("circle", 5, 8, "7/4"),
        ("line", 3, 4, "1"),
        ("line", 3, 5, "3/2"),
        ("line", 3, 6, "5/3"),
        ("line", 3, 7, "7/4"),
    ]

    if verify_only:
        with open(cert_path, "r", encoding="utf-8") as f:
            certs = json.load(f)
    else:
        certs = []
        for kind, k, n, exp in targets:
            t1 = time.time()
            cert = solve_orbit_farkas(kind, k, n)
            if Fraction(cert["exact_lb"]) != Fraction(exp):
                print(f"  [ERROR] {kind} ({k}, {n}): got {cert['exact_lb']} expected {exp}")
                all_ok = False
            certs.append(cert)
            print(f"  Solved {kind:6s} ({k}, {n}): LB={cert['exact_lb']:6s} (active={len(cert['active_orbit_ineqs']):2d}, {time.time()-t1:.2f}s)")
        with open(cert_path, "w", encoding="utf-8") as f:
            json.dump(certs, f, indent=2, sort_keys=True)
        print(f"  Wrote exact rational certificates -> {cert_path}")

    expected_targets = {(kind, k, n): Fraction(lb) for kind, k, n, lb in targets}
    actual_targets = {
        (cert["kind"], cert["k"], cert["n"]): Fraction(cert["exact_lb"])
        for cert in certs
    }
    if len(certs) != len(expected_targets) or actual_targets != expected_targets:
        sys.exit("FAIL: certificate set differs from the thirteen expected cases")

    print("\n--- Independent Full-Space 2^n Verification (ZERO symmetry assumption) ---")
    for cert in certs:
        t1 = time.time()
        ok, msg = verify_cert_fullspace(cert)
        print(f"  Verify {cert['kind']:6s} ({cert['k']}, {cert['n']}): {msg} ({time.time()-t1:.3f}s)")
        if not ok:
            all_ok = False

    print("\n=== PART 3: Three Negative Controls (NEGCTRL-1..3) ===")
    # NEGCTRL-1: Ideal structures circle (3, 4) and line (3, 4) must have LB == 1
    c34 = [c for c in certs if c["kind"] == "circle" and c["k"] == 3 and c["n"] == 4][0]
    l34 = [c for c in certs if c["kind"] == "line" and c["k"] == 3 and c["n"] == 4][0]
    nc1 = (Fraction(c34["exact_lb"]) == Fraction(1) and Fraction(l34["exact_lb"]) == Fraction(1))
    print(f"  NEGCTRL-1 (ideal cases == 1): circle(3,4)={c34['exact_lb']}, line(3,4)={l34['exact_lb']} -> PASS={nc1}")
    if not nc1:
        all_ok = False

    # NEGCTRL-2: Dropping 1 active Farkas inequality from circle (3, 9) must FAIL full-space verifier
    c39 = [c for c in certs if c["kind"] == "circle" and c["k"] == 3 and c["n"] == 9][0]
    ok_pert, msg_pert = verify_cert_fullspace(c39, perturb_drop_first=True)
    nc2 = (not ok_pert)
    print(f"  NEGCTRL-2 (corrupted circle(3,9) cert rejected): rejected={nc2} ({msg_pert})")
    if not nc2:
        all_ok = False

    # NEGCTRL-3: Collinear adjacent vectors in F_3 scheme for circle (3, 7) must FAIL reconstruction
    ok_sab, _, rf_sab, _ = verify_f3_circle_scheme(3, 7, sabotage_collinear=True)
    nc3 = (not ok_sab and rf_sab > 0)
    print(f"  NEGCTRL-3 (collinear F_3 scheme rejected): rejected={nc3} (recon_fail={rf_sab})")
    if not nc3:
        all_ok = False

    print(f"\nOVERALL STATUS: {'ALL_PASS' if all_ok else 'FAIL'} (total {time.time()-t0:.2f}s)")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

"""Independent checker: two-colour Rado numbers of the chained shifted Schur system
    S3(c, k):  x1 + x2 + c = z,   z + y1 + k = y0,
all five variables in [1, N], values may repeat, one colour for all five.
R2(S3(c,k)) = least N such that every red-blue colouring of [1, N] has a monochromatic solution.

Only label sets (lists of integer pairs) are taken over as data; every forcing argument is
re-derived here by a fresh DPLL search, so no proof tree from elsewhere is trusted.

usage: python3 check_independent_s3rado.py [--mut K]   (K = 1..6; each mutation must fail)
"""
import sys
import itertools

# Label sets (pairs (a,b) standing for the point a*delta + b*gamma).
LAB_A1 = (
    (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 0), (1, 1),
    (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (2, 0), (2, 2),
    (2, 3), (2, 5), (2, 6), (2, 7), (2, 8), (3, 1), (3, 2), (3, 4),
    (3, 7), (3, 8), (4, 2), (4, 6), (4, 9), (5, 2), (5, 5), (5, 9),
    (5, 10), (6, 5), (8, 9), (10, 11),
)
LAB_A2 = (
    (-2, 3), (-2, 4), (-2, 5), (-2, 6), (-2, 8), (-2, 9), (-1, 2), (-1, 3),
    (-1, 5), (-1, 6), (-1, 7), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5),
    (0, 6), (0, 7), (0, 9), (0, 10), (0, 11), (1, 2), (1, 3), (1, 5),
    (1, 7), (1, 9), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5),
    (2, 6), (2, 8), (2, 9), (3, 0), (3, 9), (4, 1), (4, 4), (4, 5),
    (4, 6), (4, 7), (4, 10), (8, 9), (10, 11),
)
LAB_B1 = (
    (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (1, 0),
    (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3),
    (2, 4), (2, 5), (2, 6), (2, 8), (2, 12), (3, 1), (3, 4), (3, 7),
    (3, 10), (4, 0), (4, 1), (4, 2), (4, 4), (4, 7), (4, 8), (4, 9),
    (4, 10), (4, 11), (5, 0), (6, 2), (6, 4), (6, 6), (6, 9), (6, 10),
    (6, 11), (7, 7), (7, 12), (8, 5), (8, 8), (8, 10), (8, 12), (9, 7),
    (10, 11), (10, 12),
)
LAB_B2 = (
    (-2, 3), (-2, 4), (-2, 5), (-2, 6), (-2, 7), (-2, 9), (-2, 10), (-1, 2),
    (-1, 3), (-1, 5), (0, 1), (0, 2), (0, 4), (0, 5), (0, 8), (0, 10),
    (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 10), (2, 0), (2, 2),
    (2, 3), (2, 4), (2, 6), (2, 7), (2, 9), (2, 10), (2, 11), (3, 0),
    (3, 1), (3, 2), (3, 7), (3, 10), (3, 11), (4, 0), (4, 1), (4, 2),
    (4, 7), (4, 10), (4, 11), (4, 12), (5, 12), (6, 6), (6, 11), (6, 12),
    (7, 12), (8, 8), (8, 12), (10, 11), (10, 12),
)


def r2_formula(c, k):
    """Claimed value (None when not claimed)."""
    if (c - k) % 2 != 0:
        return None
    if c == k:
        if c >= 0:
            return 12 * c + 13
        return (-12 * c) // 13 + 1
    if c == -2 and k >= 0:
        return 5 * k + 5
    if k == -2 and c >= 0:
        return 5 * c + 5
    if -1 <= c < k:
        return 5 * c + 5 * k + 11
    if -1 <= k < c:
        return 5 * c + 6 * k + 12
    return None


# ---------------------------------------------------------------- integer level
def mono_solution(colour, c, k, N):
    """colour: list indexed 1..N with values 0/1. Returns a monochromatic solution or None."""
    for s in (0, 1):
        cls = [v for v in range(1, N + 1) if colour[v] == s]
        inset = [0] * (N + 1)
        for v in cls:
            inset[v] = 1
        zs = {}
        for i, x1 in enumerate(cls):
            for x2 in cls[i:]:
                z = x1 + x2 + c
                if z > N:
                    break
                if z >= 1 and inset[z] and z not in zs:
                    zs[z] = (x1, x2)
        for z, (x1, x2) in zs.items():
            for y1 in cls:
                y0 = z + y1 + k
                if y0 > N:
                    break
                if y0 >= 1 and inset[y0]:
                    return (x1, x2, z, y1, y0)
    return None


def solution_sets(c, k, N):
    out = set()
    for x1 in range(1, N + 1):
        for x2 in range(x1, N + 1):
            z = x1 + x2 + c
            if z > N:
                break
            if z < 1:
                continue
            for y1 in range(1, N + 1):
                y0 = z + y1 + k
                if y0 > N:
                    break
                if y0 >= 1:
                    out.add(frozenset((x1, x2, z, y1, y0)))
    return [tuple(sorted(t)) for t in out]


def dpll(nvar, tuples, fixed):
    """Is there a 0/1 colouring of variables 0..nvar-1 (with fixed[v] preset) in which
    no tuple is monochromatic? Returns a colouring list or None. Plain DPLL + propagation."""
    occ = [[] for _ in range(nvar)]
    for ti, t in enumerate(tuples):
        for v in t:
            occ[v].append(ti)
    col = [-1] * nvar
    for v, val in fixed.items():
        col[v] = val

    def propagate(trail, queue):
        while queue:
            v = queue.pop()
            for ti in occ[v]:
                t = tuples[ti]
                free = -1
                nfree = 0
                c0 = 0
                c1 = 0
                for u in t:
                    cu = col[u]
                    if cu < 0:
                        if u != free:
                            nfree += 1
                            free = u
                    elif cu == 0:
                        c0 += 1
                    else:
                        c1 += 1
                if nfree == 0:
                    if c0 == 0 or c1 == 0:
                        return 0
                elif nfree == 1:
                    if c0 == 0:
                        col[free] = 0
                        trail.append(free)
                        queue.append(free)
                    elif c1 == 0:
                        col[free] = 1
                        trail.append(free)
                        queue.append(free)
        return 1

    # initial propagation from all tuples
    trail0 = []
    for t in tuples:
        if len(t) == 1:
            return None
    q = [v for v in range(nvar) if col[v] >= 0]
    if not q:
        q = []
    if propagate(trail0, q) == 0:
        return None
    # tuples with no preset variable still need a first scan
    for t in tuples:
        vals = [col[u] for u in t]
        if -1 not in vals and (min(vals) == max(vals)):
            return None

    stack = []
    while True:
        v = -1
        for u in range(nvar):
            if col[u] < 0:
                v = u
                break
        if v < 0:
            return list(col)
        done = 0
        for val in (1, 0):
            trail = [v]
            col[v] = val
            if propagate(trail, [v]) == 1:
                stack.append((v, val, trail))
                done = 1
                break
            for u in trail:
                col[u] = -1
        if done:
            continue
        # backtrack
        while True:
            if not stack:
                return None
            v, val, trail = stack.pop()
            for u in trail:
                col[u] = -1
            if val == 1:
                trail = [v]
                col[v] = 0
                if propagate(trail, [v]) == 1:
                    stack.append((v, 0, trail))
                    break
                for u in trail:
                    col[u] = -1


def avoidable(c, k, N):
    """True with witness if some colouring of [1,N] avoids; colour of 1 fixed (colour swap)."""
    if N < 1:
        return [0]
    sets = solution_sets(c, k, N)
    tuples = [tuple(v - 1 for v in t) for t in sets]
    res = dpll(N, tuples, {0: 1})
    if res is None:
        return None
    colour = [0] + res
    if mono_solution(colour, c, k, N) is not None:
        raise SystemExit("internal error: dpll witness has a monochromatic solution")
    return colour


def exact_value(c, k, claimed):
    a = avoidable(c, k, claimed - 1)
    b = avoidable(c, k, claimed)
    return a is not None and b is None


# ---------------------------------------------------------------- explicit colourings
def colour_diag_nonneg(c, N):
    return [0] + [1 if (v <= 2 * c + 2 or 5 * c + 6 <= v <= 7 * c + 7 or v >= 10 * c + 11) else 0
                  for v in range(1, N + 1)]


def colour_diag_neg(s, N):
    out = [0]
    for v in range(1, N + 1):
        w = 13 * (s - v)
        out.append(1 if (w < 3 * s or 6 * s <= w < 8 * s or w >= 11 * s) else 0)
    return out


def colour_regA(c, k, N):
    M = c + k + 2
    return [0] + [1 if (v <= M or v >= 4 * M + 1) else 0 for v in range(1, N + 1)]


def colour_regB(c, k, N):
    M = c + k + 2
    p = k + 1
    out = [0]
    for v in range(1, N + 1):
        red = v <= M or (3 * M - p + 1 <= v <= 4 * M - p) or v >= 5 * M + 1
        out.append(1 if red else 0)
    return out


def colour_neg2(m, N):
    return [0] + [1 if (v <= 2 * m + 1 or v >= 8 * m + 4) else 0 for v in range(1, N + 1)]


# ---------------------------------------------------------------- symbolic label level
def label_tuples_ordered(labels, sa1, sa2, sb1, sb2):
    """Admissible 5-tuples (x1, x2, z, y1, y0) of label indices:
       a1+a2+sa1 = az, az+ay1+sa2 = ay0, b1+b2+sb1 = bz, bz+by1+sb2 = by0."""
    idx = {}
    for i, p in enumerate(labels):
        idx.setdefault(p, i)
    out = []
    n = len(labels)
    for i1 in range(n):
        for i2 in range(i1, n):
            a = labels[i1][0] + labels[i2][0] + sa1
            b = labels[i1][1] + labels[i2][1] + sb1
            iz = idx.get((a, b))
            if iz is None:
                continue
            for iy1 in range(n):
                a0 = a + labels[iy1][0] + sa2
                b0 = b + labels[iy1][1] + sb2
                iy0 = idx.get((a0, b0))
                if iy0 is None:
                    continue
                out.append((i1, i2, iz, iy1, iy0))
    return out


def label_tuples(labels, sa1, sa2, sb1, sb2):
    """Distinct label sets of admissible tuples (the clauses of the forcing search)."""
    return sorted({tuple(sorted(set(t))) for t in label_tuples_ordered(labels, sa1, sa2, sb1, sb2)})


def rays_ok(labels, rays, top):
    """Each label value a*d + b*g must lie in [g, top(d,g)] at every ray (d,g); the value,
    the lower end g and the upper end are linear in (d,g), so the ray checks give the
    whole cone spanned by the rays (nonnegative combinations)."""
    for (a, b) in labels:
        for (d, g) in rays:
            v = a * d + b * g
            if v < g or v > top(d, g):
                return 0
    return 1


# ---------------------------------------------------------------- the suite
def main(mut):
    passed = 0
    total = 0
    log = []

    def rec(name, ok, info):
        nonlocal passed, total
        total += 1
        passed += 1 if ok else 0
        log.append("%-34s %s %s" % (name, "PASS" if ok else "FAIL", info))

    # C1 parity: colouring by parity avoids S3(c,k) whenever c, k have opposite parity
    bad = 0
    cnt = 0
    for c in range(-6, 9):
        for k in range(-6, 9):
            if (c - k) % 2 == 0 and mut != 6:
                continue
            if mut == 6 and not (c == 0 and k == 2):
                continue
            N = 60
            colour = [0] + [v % 2 for v in range(1, N + 1)]
            cnt += 1
            if mono_solution(colour, c, k, N) is not None:
                bad += 1
    rec("C1 parity colouring avoids", bad == 0, "pairs=%d" % cnt)

    # C2 explicit lower-bound colourings, checked against every solution
    bad = 0
    cnt = 0
    for c in range(0, 16):
        N = 12 * c + 12
        col = colour_diag_nonneg(c + (1 if mut == 1 else 0), N)
        cnt += 1
        if mono_solution(col, c, c, N) is not None:
            bad += 1
    for s in range(1, 41):
        N = (12 * s) // 13
        if N >= 1:
            cnt += 1
            if mono_solution(colour_diag_neg(s, N), -s, -s, N) is not None:
                bad += 1
    for c in range(-1, 13):
        for k in range(c + 1, 31):
            if (k - c) % 2:
                continue
            N = 5 * c + 5 * k + 10
            cnt += 1
            if mono_solution(colour_regA(c, k, N), c, k, N) is not None:
                bad += 1
            N = 5 * k + 6 * c + 11
            cnt += 1
            if mono_solution(colour_regB(k, c, N), k, c, N) is not None:
                bad += 1
    for m in range(0, 16):
        N = 10 * m + 4
        cnt += 2
        if mono_solution(colour_neg2(m, N), -2, 2 * m, N) is not None:
            bad += 1
        if mono_solution(colour_neg2(m, N), 2 * m, -2, N) is not None:
            bad += 1
    rec("C2 lower-bound colourings avoid", bad == 0, "instances=%d" % cnt)

    # C3 base case R2(S3(0,0)) = 13 by full enumeration (colour of 1 fixed)
    claim = 12 if mut == 2 else 13
    n_avoid_lo = 0
    for bits in itertools.product((0, 1), repeat=claim - 2):
        col = [0, 1] + list(bits)
        if mono_solution(col, 0, 0, claim - 1) is None:
            n_avoid_lo += 1
    n_avoid_hi = 0
    for bits in itertools.product((0, 1), repeat=claim - 1):
        col = [0, 1] + list(bits)
        if mono_solution(col, 0, 0, claim) is None:
            n_avoid_hi += 1
    rec("C3 R2(S3(0,0)) exhaustive", n_avoid_lo > 0 and n_avoid_hi == 0,
        "N=%d avoiding(N-1)=%d avoiding(N)=%d" % (claim, n_avoid_lo, n_avoid_hi))

    # C4 dilation maps used for the diagonal: images of all base solutions are solutions
    base = solution_sets(0, 0, 13)
    bad = 0
    for c in range(0, 12):
        phi = lambda t: t * (c + 1) - c
        for x1 in range(1, 14):
            for x2 in range(1, 14):
                for y1 in range(1, 14):
                    z = x1 + x2
                    y0 = z + y1
                    if y0 > 13:
                        continue
                    X = [phi(x1), phi(x2), phi(z), phi(y1), phi(y0)]
                    if not (X[0] + X[1] + c == X[2] and X[2] + X[3] + c == X[4]
                            and min(X) >= 1 and max(X) <= 12 * c + 13):
                        bad += 1
    for s in range(14, 60):
        d = (s - 1) // 13
        L1 = (12 * s) // 13 + 1
        psi = lambda t: s - t * d
        for x1 in range(1, 14):
            for x2 in range(1, 14):
                for y1 in range(1, 14):
                    z = x1 + x2
                    y0 = z + y1
                    if y0 > 13:
                        continue
                    X = [psi(x1), psi(x2), psi(z), psi(y1), psi(y0)]
                    if not (X[0] + X[1] - s == X[2] and X[2] + X[3] - s == X[4]
                            and min(X) >= 1 and max(X) <= L1):
                        bad += 1
    for s in range(1, 14):
        if (12 * s) // 13 + 1 != s:
            bad += 1
    rec("C4 diagonal dilation maps", bad == 0, "base_solutions=%d" % len(base))

    # C5 symbolic cone certificates: label sets inside the cone, then a fresh DPLL
    #    shows every colouring of the labels has a monochromatic admissible tuple.
    specs = (
        ("A cone1 (k>=3c+2)", LAB_A1, (0, 2), ((1, 0), (1, 1)), lambda d, g: 10 * d + 11 * g),
        ("A cone2 (2c+1<=k<=3c+2)", LAB_A2, (0, 2), ((1, 1), (1, 2)), lambda d, g: 10 * d + 11 * g),
        ("B cone1 (c>=3k+2)", LAB_B1, (2, 0), ((1, 0), (1, 1)), lambda d, g: 10 * d + 12 * g),
        ("B cone2 (2k+1<=c<=3k+2)", LAB_B2, (2, 0), ((1, 1), (1, 2)), lambda d, g: 10 * d + 12 * g),
    )
    for si, (name, labels, (sa1, sa2), rays, top) in enumerate(specs):
        labels = list(labels)
        if mut == 3 and si == 0:
            labels = labels + [(11, 0)]
        if mut == 4 and si == 1:
            labels = [p for p in labels if p[1] <= 3]
        okb = rays_ok(labels, rays, top)
        tuples = label_tuples(labels, sa1, sa2, 0, 0)
        res = dpll(len(labels), tuples, {})
        rec("C5 " + name, okb == 1 and res is None,
            "labels=%d tuples=%d rays_ok=%d forced=%d" % (len(labels), len(tuples), okb, 1 if res is None else 0))

    # C6 concrete instantiation: every ordered admissible tuple used by the search in C5
    #    becomes a true solution of S3(c,k) inside [1, claimed value] for concrete pairs
    bad = 0
    inst = 0
    for (labels, (sa1, sa2), reg, conei) in ((LAB_A1, (0, 2), "A", 1), (LAB_A2, (0, 2), "A", 2),
                                             (LAB_B1, (2, 0), "B", 1), (LAB_B2, (2, 0), "B", 2)):
        tuples5 = label_tuples_ordered(labels, sa1, sa2, 0, 0)
        for lo in range(-1, 9):
            for hi in range(lo + 2, 3 * lo + 20, 2):
                c, k = (lo, hi) if reg == "A" else (hi, lo)
                g = lo + 1
                d = (hi - lo) // 2
                if g > 2 * d or (g <= d) != (conei == 1):
                    continue
                if conei == 2 and lo < 0:
                    continue
                N = r2_formula(c, k)
                inst += 1
                for t in tuples5:
                    v = [labels[i][0] * d + labels[i][1] * g - lo for i in t]
                    if not (v[0] + v[1] + c == v[2] and v[2] + v[3] + k == v[4]
                            and min(v) >= 1 and max(v) <= N):
                        bad += 1
    # same for the m-grid of Theorem 4
    gridc = [(a, b) for a in range(0, 11) for b in range(1, 6)]
    for (sa1, sa2, sb1, sb2, which) in ((0, 2, -2, 0, "A"), (2, 0, 0, -2, "B")):
        tt = label_tuples_ordered(gridc, sa1, sa2, sb1, sb2)
        for m in range(0, 12):
            c, k = (-2, 2 * m) if which == "A" else (2 * m, -2)
            inst += 1
            for t in tt:
                v = [gridc[i][0] * m + gridc[i][1] for i in t]
                if not (v[0] + v[1] + c == v[2] and v[2] + v[3] + k == v[4]
                        and min(v) >= 1 and max(v) <= 10 * m + 5):
                    bad += 1
    rec("C6 label tuples instantiate", bad == 0 and inst > 0, "instances=%d" % inst)

    # C7 Theorem-4 grid {a m + b : 0<=a<=10, 1<=b<=5}: fresh DPLL for both systems
    bmax = 4 if mut == 5 else 5
    grid = [(a, b) for a in range(0, 11) for b in range(1, bmax + 1)]
    tA = label_tuples(grid, 0, 2, -2, 0)
    tB = label_tuples(grid, 2, 0, 0, -2)
    rA = dpll(len(grid), tA, {})
    rB = dpll(len(grid), tB, {})
    rec("C7 m-grid S3(-2,2m) and S3(2m,-2)", rA is None and rB is None,
        "labels=%d tuplesA=%d tuplesB=%d" % (len(grid), len(tA), len(tB)))

    # C8 exact values on concrete pairs by fresh DPLL (both directions)
    sample = [(0, 0), (1, 1), (2, 2), (-1, 1), (1, -1), (-1, 3), (3, -1), (0, 2), (2, 0),
              (1, 3), (3, 1), (0, 4), (4, 0), (2, 4), (4, 2), (-2, 0), (0, -2), (-2, 2),
              (2, -2), (-2, 4), (4, -2), (-3, -3), (-14, -14), (-27, -27)]
    bad = []
    for (c, k) in sample:
        v = r2_formula(c, k)
        if mut == 2 and (c, k) == (2, 4):
            v = v - 1
        if not exact_value(c, k, v):
            bad.append((c, k, v))
    rec("C8 exact values (DPLL)", not bad, "pairs=%d bad=%s" % (len(sample), bad))

    for line in log:
        sys.stdout.write(line + "\n")
    sys.stdout.write("SUMMARY %d/%d %s\n" % (passed, total, "ALL_PASS" if passed == total else "FAIL"))
    return 0 if passed == total else 1


if __name__ == "__main__":
    mut = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--mut":
        mut = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stdout.write("usage: check_independent_s3rado.py [--mut K]\n")
        sys.exit(2)
    sys.exit(main(mut))

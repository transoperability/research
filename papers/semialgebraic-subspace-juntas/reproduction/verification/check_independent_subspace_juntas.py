#!/usr/bin/env python3
"""Independent exact check of VC-dimension claims for semi-algebraic subspace juntas
F^b_{n,l,k,t} = { x -> b(sign q_1(Wx), ..., sign q_t(Wx)) }, W in R^{k x n}, deg q_i <= l
(Aaronson, Lee, Li, arXiv:2603.07388v3, Definition 5 and Theorem 8, PDF p. 11).

Usage: python3 -I -B check_independent_subspace_juntas.py [--mutate 1|2|3]

Checks (exact rational arithmetic only):
  A. Parameter counts: D_old = kn + t*C(k+l,l), D_new = k(n-k) + t*C(k+l,l),
     D_low = k(n-k) + t*(C(k+l,l)-1) (l>=2, k>=2).  D_old/D_new < 3 (l>=2) and
     <= 2 (l=1, t>=k), so the Grassmannian step changes the upper bound by a
     constant factor only; D_new/D_low <= 3/2.
  B. Genuine exact shattering (not only Jacobian rank) of D_low points by the class
     with b = AND_t, in small cases, via local shattering: for every sign vector
     sigma the parameter step delta = eps * J^{-1} sigma is applied and the class
     member is evaluated exactly at every point.  Witness points of cluster i keep
     every other q_j strictly positive.
  Mutations (must fail, rc 1):
     1: l=1, k=2 tangent points taken one full radius away from the touching point
        (as in an earlier certificate); some other q_j is <= 0 there.
     2: keep the u_1^l coefficient free (no scale normalisation): D+1 parameters,
        D+1 points -> Jacobian singular.
     3: claim D_old/D_new <= 2 for all l >= 2 (false near k = n).
"""
import sys
from fractions import Fraction as Fr
from itertools import product, combinations_with_replacement


def binom(a, b):
    if b < 0 or b > a:
        return 0
    r = 1
    for i in range(b):
        r = r * (a - i) // (i + 1)
    return r


def monomials(k, l):
    out = []
    for d in range(l + 1):
        for c in combinations_with_replacement(range(k), d):
            e = [0] * k
            for v in c:
                e[v] += 1
            out.append(tuple(e))
    return out


def poly_at(poly, w):
    s = Fr(0)
    for e, c in poly.items():
        m = Fr(c)
        for v, p in enumerate(e):
            if p:
                m *= w[v] ** p
        s += m
    return s


def pdiff(poly, r):
    out = {}
    for e, c in poly.items():
        if e[r]:
            e2 = list(e)
            e2[r] -= 1
            out[tuple(e2)] = out.get(tuple(e2), 0) + c * e[r]
    return out


def inverse(mat):
    n = len(mat)
    a = [list(map(Fr, row)) + [Fr(int(i == j)) for j in range(n)] for i, row in enumerate(mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        a[col], a[piv] = a[piv], a[col]
        pv = a[col][col]
        a[col] = [x / pv for x in a[col]]
        for r in range(n):
            if r != col and a[r][col] != 0:
                f = a[r][col]
                a[r] = [x - f * y for x, y in zip(a[r], a[col])]
    return [row[n:] for row in a]


class Instance:
    """Parameters: B (k x (n-k)) entries listed in bcols, coefficients of q_i for monomials free[i]."""

    def __init__(self, n, k, t, base_polys, free_monos, bcols, points):
        self.n, self.k, self.t = n, k, t
        self.base = base_polys          # list of dict
        self.free = free_monos          # list of list of exponent tuples
        self.bcols = bcols              # list of (r, s)
        self.points = points            # list of (cluster i, u, z)
        self.D = len(bcols) + sum(len(f) for f in free_monos)

    def unpack(self, theta):
        B = {}
        for idx, rs in enumerate(self.bcols):
            B[rs] = theta[idx]
        polys = []
        pos = len(self.bcols)
        for i in range(self.t):
            p = dict(self.base[i])
            for e in self.free[i]:
                p[e] = p.get(e, 0) + theta[pos]
                pos += 1
            polys.append(p)
        return B, polys

    def wx(self, B, u, z):
        w = [Fr(x) for x in u]
        for (r, s), v in B.items():
            w[r] += v * z[s]
        return w

    def qvals(self, theta, pt):
        B, polys = self.unpack(theta)
        _, u, z = pt
        w = self.wx(B, u, z)
        return [poly_at(p, w) for p in polys]

    def jacobian(self):
        rows = []
        grads = [[pdiff(self.base[i], r) for r in range(self.k)] for i in range(self.t)]
        for (i, u, z) in self.points:
            row = []
            for (r, s) in self.bcols:
                row.append(poly_at(grads[i][r], u) * z[s])
            for j in range(self.t):
                for e in self.free[j]:
                    row.append(poly_at({e: 1}, u) if j == i else Fr(0))
            rows.append(row)
        return rows

    def separated(self):
        zero = [Fr(0)] * self.D
        for pt in self.points:
            q = self.qvals(zero, pt)
            if q[pt[0]] != 0:
                return False
            if any(q[j] <= 0 for j in range(self.t) if j != pt[0]):
                return False
        return True

    def shatters(self, eps):
        J = self.jacobian()
        if len(J) != self.D:
            return False, "points != params"
        Ji = inverse(J)
        if Ji is None:
            return False, "singular Jacobian"
        if not self.separated():
            return False, "other q_j not strictly positive at a witness point"
        for sigma in product((1, -1), repeat=self.D):
            theta = [eps * sum(Ji[a][b] * sigma[b] for b in range(self.D)) for a in range(self.D)]
            for a, pt in enumerate(self.points):
                q = self.qvals(theta, pt)
                label = all(v > 0 for v in q)          # b = AND_t
                if label != (sigma[a] == 1):
                    return False, "pattern %s missed" % (sigma,)
        return True, "all %d patterns" % (2 ** self.D)


def linear_instance(n, k, t, units, tangents, step):
    """l = 1.  q_i(w) = 1 - p_i.w, free part = k linear coefficients (constant fixed)."""
    base = []
    for p in units:
        d = {tuple([0] * k): 1}
        for r in range(k):
            e = [0] * k
            e[r] = 1
            d[tuple(e)] = -p[r]
        base.append(d)
    free = [[tuple(int(c == r) for c in range(k)) for r in range(k)] for _ in range(t)]
    reff = min(k, t)
    bcols = [(r, s) for r in range(reff) for s in range(n - k)]
    zero = [0] * (n - k)
    pts = []
    for i in range(t):
        pts.append((i, list(units[i]), zero))
        for tv in tangents[i]:
            pts.append((i, [units[i][c] + step * tv[c] for c in range(k)], zero))
    for i in range(reff):
        for s in range(n - k):
            z = [0] * (n - k)
            z[s] = 1
            pts.append((i, list(units[i]), z))
    return Instance(n, k, t, base, free, bcols, pts)


def circle_pt(s):
    s = Fr(s)
    return [(1 - s * s) / (1 + s * s), 2 * s / (1 + s * s)]


def sphere_pt(a, b):
    a, b = Fr(a), Fr(b)
    d = 1 + a * a + b * b
    return [2 * a / d, 2 * b / d, (1 - a * a - b * b) / d]


def quad_instance(n, k, t, keep_lead=False):
    """l = 2, k in {2,3}.  q_i(w) = |w - c_i|^2 - 1, c_i = (0, 4(i+1), 0..); free = all
    monomials except w_1^2 (scale normalisation)."""
    l = 2
    monos = monomials(k, l)
    lead = tuple([2] + [0] * (k - 1))
    base = []
    for i in range(t):
        c = [0] * k
        c[1] = 4 * (i + 1)
        d = {}
        for r in range(k):
            e2 = [0] * k
            e2[r] = 2
            e1 = [0] * k
            e1[r] = 1
            d[tuple(e2)] = d.get(tuple(e2), 0) + 1
            d[tuple(e1)] = d.get(tuple(e1), 0) - 2 * c[r]
        d[tuple([0] * k)] = sum(x * x for x in c) - 1
        base.append(d)
    free = [[e for e in monos if keep_lead or e != lead] for _ in range(t)]
    bcols = [(r, s) for r in range(k) for s in range(n - k)]
    if k == 2:
        oval = [circle_pt(s) for s in (0, 1, 2, 3, -1, -2, Fr(1, 2), Fr(-1, 3), 5, -4)]
    else:
        oval = [sphere_pt(a, b) for a, b in ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1), (1, 1),
                                             (2, 1), (1, -2), (-1, 3), (3, 2), (-2, -1), (Fr(1, 2), 2))]
    m = len(free[0])
    pts = []
    for i in range(t):
        for u in oval[:m]:
            pts.append((i, [u[0], u[1] + 4 * (i + 1)] + list(u[2:]), [0] * (n - k)))
    idx = 0
    for r in range(k):
        for s in range(n - k):
            z = [0] * (n - k)
            z[s] = 1
            u = oval[(m + 2 * idx) % len(oval)]   # gradients at B-points must not be parallel
            pts.append((0, [u[0], u[1] + 4] + list(u[2:]), z))
            idx += 1
    return Instance(n, k, t, base, free, bcols, pts)


def main(argv):
    mut = 0
    if len(argv) == 2 and argv[0] == "--mutate" and argv[1] in ("1", "2", "3"):
        mut = int(argv[1])
    elif argv:
        print("usage: python3 -I -B check_independent_subspace_juntas.py [--mutate 1|2|3]")
        return 2
    ok_all = True

    def rec(name, ok, note=""):
        nonlocal ok_all
        ok_all = ok_all and ok
        print("%s %s %s" % ("PASS" if ok else "FAIL", name, note))

    # A. parameter counts over a grid
    worst_ge2 = Fr(0)
    worst_l1 = Fr(0)
    worst_low = Fr(0)
    for n in range(1, 13):
        for k in range(1, n + 1):
            for l in range(1, 7):
                for t in range(1, 7):
                    M = binom(k + l, l)
                    old, new = k * n + t * M, k * (n - k) + t * M
                    if l >= 2:
                        worst_ge2 = max(worst_ge2, Fr(old, new))
                        if k >= 2:
                            worst_low = max(worst_low, Fr(new, k * (n - k) + t * (M - 1)))
                    elif t >= k:
                        worst_l1 = max(worst_l1, Fr(old, new))
                    if l == 1 and t <= k and min(k, t) * (n - k) + t * k != t * n:
                        rec("A_thm3_piecewise", False, str((n, k, t)))
    bound = 2 if mut == 3 else 3
    rec("A_old_over_new_l>=2_below_%d" % bound, worst_ge2 < bound if bound == 3 else worst_ge2 <= bound,
        "max=%s" % worst_ge2)
    rec("A_old_over_new_l=1_t>=k_at_most_2", worst_l1 <= 2, "max=%s" % worst_l1)
    rec("A_new_over_low_at_most_3/2", worst_low <= Fr(3, 2), "max=%s" % worst_low)

    eps = Fr(1, 10 ** 6)
    # B1. l = 1, t >= k : k = 2, n = 3, t = 3  -> D = 2*1 + 3*2 = 8
    u2 = [[Fr(1), Fr(0)], [Fr(0), Fr(1)], [Fr(-3, 5), Fr(4, 5)]]
    tg2 = [[[-p[1], p[0]]] for p in u2]
    step = Fr(1) if mut == 1 else Fr(1, 10)
    inst = linear_instance(3, 2, 3, u2, tg2, step)
    r = inst.shatters(eps)
    rec("B1_l1_n3_k2_t3_D%d" % inst.D, r[0], r[1])
    # B2. l = 1, t < k : k = 3, n = 4, t = 2  -> D = 2*1 + 2*3 = 8 (= t*n)
    u3 = [[Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)]]
    tg3 = [[[0, 1, 0], [0, 0, 1]], [[1, 0, 0], [0, 0, 1]]]
    inst = linear_instance(4, 3, 2, u3, tg3, Fr(1, 10))
    r = inst.shatters(eps)
    rec("B2_l1_n4_k3_t2_D%d_eq_tn" % inst.D, r[0] and inst.D == 2 * 4, r[1])
    # B3. l = 2 cases: (n,k,t) = (3,2,1) D=7, (2,2,2) D=10, (3,3,1) D=9
    for (n, k, t) in ((3, 2, 1), (2, 2, 2), (3, 3, 1)):
        inst = quad_instance(n, k, t, keep_lead=(mut == 2))
        r = inst.shatters(eps)
        want = k * (n - k) + t * (binom(k + 2, 2) - 1) + (t if mut == 2 else 0)
        rec("B3_l2_n%d_k%d_t%d_D%d" % (n, k, t, inst.D), r[0] and inst.D == want, r[1])

    print("RESULT %s" % ("ALL_PASS" if ok_all else "SOME_FAIL"))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

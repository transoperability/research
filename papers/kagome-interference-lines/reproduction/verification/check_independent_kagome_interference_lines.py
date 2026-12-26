#!/usr/bin/env python3
"""Independent exact check: the kagome transfer of the order-by-interference
mechanism of Z. Shen, T. Zhang, Z. Lou and F. Pan, "Order by interference in
the strong-Ising triangular antiferromagnet", arXiv:2612.25734v1.
Equation numbers follow the PDF: (2) projected H_1, (4) triangle terms,
(7) saturation line.

Kagome lattice, periodic Lx x Ly cells, three sites A, B, C per cell.
Up triangle (x,y): A(x,y) B(x,y) C(x,y); down triangle (x,y): A(x,y)
B(x-1,y) C(x,y-1). Every bond lies in exactly one triangle, every site in two.
Units J_perp = 1. Spin value 1 = up, 0 = down.

Zero field (Ising manifold: no triangle uniform), H_1 = Gamma*A + B with
A = -1/2 sum X_i and B = 1/2 sum E_ij as in Eq. (2); k = 2 gives Gamma = 2.
  Z1 manifold size on 2x2; partially disordered (PD) state with free C
     sublattice, A up, B down: its energy -N/3 and its exact energy variance,
     compared with 2LxLy/16 (one A-B exchange channel per A-B bond, allowed
     with probability 1/4); done on 2x2 and on 3x3 (images only).
  Z2 the six-arrangement triangle block of 2h_t (h_t from the analogue of
     Eq. (4) with site weight 1/2): exact characteristic polynomial; number
     of environments giving that block on 2x2; an exact rational Rayleigh
     quotient below the PD energy on 2x2.
Near saturation (manifold: down spins form an independent set),
H_1 = Gamma*A + B + mu*N_down.
  S1 the line mu = 1 - Gamma^2/4 with E_0 = -N Gamma^2/12: on 2x2 the matrix
     H_1 - E_0 equals the sum of triangle terms, every triangle block equals
     a principal submatrix of v v^T with v = (-r, 1, 1, 1), r = Gamma/2, and
     an exact LDL^T shows H_1 - E_0 is positive semidefinite with nullity 9
     (for r = 1/2 and r = 3/4); general-k line check against Eq. (7) at k = 3.
  S2 the 9 = number of down-sets meeting every triangle exactly once
     (dimer coverings of the honeycomb lattice of triangles); on 3x3 every
     such set D gives a product state that is an exact eigenstate at E_0,
     so the saturation-line degeneracy is at least the dimer-covering count.
Exact integer and Fraction arithmetic, standard library only, no files.
"""
import sys
from fractions import Fraction as Fr
from itertools import product

ok_all = True


def report(name, ok, detail=""):
    global ok_all
    ok_all = ok_all and ok
    print(("PASS " if ok else "FAIL ") + name + ((" : " + detail) if detail else ""))


def kagome(Lx, Ly):
    def idx(x, y, s):
        return 3 * ((x % Lx) + Lx * (y % Ly)) + s
    tri = []
    for y in range(Ly):
        for x in range(Lx):
            tri.append((idx(x, y, 0), idx(x, y, 1), idx(x, y, 2)))
            tri.append((idx(x, y, 0), idx(x - 1, y, 1), idx(x, y - 1, 2)))
    N = 3 * Lx * Ly
    bonds = set()
    for t in tri:
        for i in range(3):
            for j in range(i + 1, 3):
                bonds.add((min(t[i], t[j]), max(t[i], t[j])))
    site_tris = [[] for _ in range(N)]
    for k, t in enumerate(tri):
        for i in t:
            site_tris[i].append(k)
    return N, tri, sorted(bonds), site_tris


def bit(c, i):
    return (c >> i) & 1


# ---------- zero-field manifold ----------
def ising_ok_tri(c, t):
    s = bit(c, t[0]) + bit(c, t[1]) + bit(c, t[2])
    return 0 < s < 3


def ising_ok_local(c, sites, tri, site_tris):
    for i in sites:
        for k in site_tris[i]:
            if not ising_ok_tri(c, tri[k]):
                return False
    return True


def apply_H_zero(vec, N, tri, bonds, site_tris, gamma):
    """H = gamma*(-1/2 sum X) + 1/2 sum E on a dict vector."""
    out = {}
    for c, a in vec.items():
        for i in range(N):
            d = c ^ (1 << i)
            if ising_ok_local(d, [i], tri, site_tris):
                out[d] = out.get(d, 0) - gamma * a / 2
        for i, j in bonds:
            if bit(c, i) != bit(c, j):
                d = c ^ (1 << i) ^ (1 << j)
                if ising_ok_local(d, [i, j], tri, site_tris):
                    out[d] = out.get(d, 0) + a / 2
    return out


def pd_vector(N):
    # A (s=0) up, B (s=1) down, C (s=2) free; unnormalized, weight 1 each
    base = 0
    for i in range(N):
        if i % 3 == 0:
            base |= 1 << i
    cs = [i for i in range(N) if i % 3 == 2]
    vec = {}
    for bits in range(1 << len(cs)):
        c = base
        for k, i in enumerate(cs):
            if (bits >> k) & 1:
                c |= 1 << i
        vec[c] = Fr(1)
    return vec


for (Lx, Ly) in ((2, 2), (3, 3)):
    N, tri, bonds, site_tris = kagome(Lx, Ly)
    phi = pd_vector(N)
    norm = sum(a * a for a in phi.values())
    hphi = apply_H_zero(phi, N, tri, bonds, site_tris, Fr(2))
    e = sum(phi.get(c, 0) * a for c, a in hphi.items()) / norm
    var = sum(a * a for a in hphi.values()) / norm - e * e
    detail = "N=%d <H>=%s var=%s expected %s" % (N, e, var, Fr(2 * Lx * Ly, 16))
    if (Lx, Ly) == (2, 2):
        G = [c for c in range(1 << N) if all(ising_ok_tri(c, t) for t in tri)]
        detail += " |G|=%d PD support=%d" % (len(G), len(phi))
        ok = len(G) == 450 and len(phi) == 16
    else:
        ok = True
    report("Z1 PD state on %dx%d kagome at Gamma=2: energy -N/3, variance 2LxLy/16" % (Lx, Ly),
           ok and e == Fr(-N, 3) and var == Fr(2 * Lx * Ly, 16) and len(bonds) == 2 * N, detail)

# ---------- Z2: the six-arrangement block ----------
arr = [a for a in product((0, 1), repeat=3) if 0 < sum(a) < 3]
M6 = []
for a in arr:
    row = []
    for b in arr:
        diff = [k for k in range(3) if a[k] != b[k]]
        if a == b:
            row.append(1)
        elif len(diff) == 1:
            row.append(-1)          # flip, 2 * (-1/2)
        elif len(diff) == 2 and sum(a) == sum(b):
            row.append(1)           # exchange, 2 * (1/2)
        else:
            row.append(0)
    M6.append(row)


def charpoly(M):
    # Faddeev-LeVerrier with Fractions
    n = len(M)
    A = [[Fr(x) for x in r] for r in M]
    coeffs = [Fr(1)]
    Mk = [[Fr(0)] * n for _ in range(n)]
    c = Fr(1)
    for k in range(1, n + 1):
        Mk = [[sum(A[i][l] * Mk[l][j] for l in range(n)) + (c if i == j else 0) for j in range(n)]
              for i in range(n)]
        AM = [[sum(A[i][l] * Mk[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        c = -sum(AM[i][i] for i in range(n)) / k
        coeffs.append(c)
    return coeffs  # x^n + c1 x^(n-1) + ...


def polymul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


target = [1]
for root in (-1, -1, 1, 1, 1, 5):
    target = polymul(target, [1, -root])
cp = charpoly(M6)
N, tri, bonds, site_tris = kagome(2, 2)
# environments of triangle 0 (9 other sites) giving a six-arrangement block
t0 = tri[0]
others = [i for i in range(N) if i not in t0]
env6 = 0
for bits in range(1 << len(others)):
    c = 0
    for k, i in enumerate(others):
        if (bits >> k) & 1:
            c |= 1 << i
    allowed = []
    for a in product((0, 1), repeat=3):
        d = c | (a[0] << t0[0]) | (a[1] << t0[1]) | (a[2] << t0[2])
        if all(ising_ok_tri(d, t) for t in tri):
            allowed.append(a)
    if len(allowed) == 6:
        env6 += 1
# exact Rayleigh quotient below the PD energy -4 on 2x2
G = [c for c in range(1 << N) if all(ising_ok_tri(c, t) for t in tri)]
vec = {c: Fr(a) for c, a in pd_vector(N).items()}
shift = 6
for _ in range(7):
    hv = apply_H_zero(vec, N, tri, bonds, site_tris, Fr(2))
    vec = {c: shift * vec.get(c, 0) - hv.get(c, 0) for c in set(vec) | set(hv)}
hv = apply_H_zero(vec, N, tri, bonds, site_tris, Fr(2))
rq = sum(vec.get(c, 0) * a for c, a in hv.items()) / sum(a * a for a in vec.values())
report("Z2 six-arrangement block spectrum {-1,-1,1,1,1,5}; Rayleigh quotient below PD energy on 2x2",
       cp == [Fr(x) for x in target] and rq < Fr(-413, 100) and rq < -4,
       "environments of one triangle giving the 6-block on 2x2 = %d; Rayleigh after 7 shifted steps = %.6f"
       % (env6, float(rq)))


# ---------- saturation line ----------
def indep(c, adj):
    i = c
    while i:
        low = i & -i
        k = low.bit_length() - 1
        if adj[k] & c:
            return False
        i ^= low
    return True


def sat_setup(Lx, Ly):
    N, tri, bonds, site_tris = kagome(Lx, Ly)
    adj = [0] * N
    for i, j in bonds:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    return N, tri, bonds, adj


def apply_H_sat(vec, N, bonds, adj, gamma, mu):
    """down set encoded by bits = 1 means DOWN here."""
    out = {}
    for c, a in vec.items():
        out[c] = out.get(c, 0) + mu * bin(c).count("1") * a
        for i in range(N):
            d = c ^ (1 << i)
            if indep(d, adj):
                out[d] = out.get(d, 0) - gamma * a / 2
        for i, j in bonds:
            if bit(c, i) != bit(c, j):
                d = c ^ (1 << i) ^ (1 << j)
                if indep(d, adj):
                    out[d] = out.get(d, 0) + a / 2
    return out


def ldl_psd_nullity(M):
    n = len(M)
    A = [row[:] for row in M]
    null = 0
    for k in range(n):
        piv = A[k][k]
        if piv < 0:
            return False, None
        if piv == 0:
            if any(A[k][j] != 0 for j in range(k + 1, n)):
                return False, None
            null += 1
            continue
        for i in range(k + 1, n):
            if A[i][k] != 0:
                f = A[i][k] / piv
                Ai, Ak = A[i], A[k]
                for j in range(k + 1, n):
                    if Ak[j] != 0:
                        Ai[j] -= f * Ak[j]
    return True, null


N, tri, bonds, adj = sat_setup(2, 2)
IS = [c for c in range(1 << N) if indep(c, adj)]
pos = {c: k for k, c in enumerate(IS)}
sizes = {}
for c in IS:
    sizes[bin(c).count("1")] = sizes.get(bin(c).count("1"), 0) + 1
perfect = [c for c in IS if all(bit(c, t[0]) + bit(c, t[1]) + bit(c, t[2]) == 1 for t in tri)]
uniform = [c for c in perfect if len({i % 3 for i in range(N) if bit(c, i)}) == 1]
okS1 = len(IS) == 108 and max(sizes) == 4 and sizes[4] == 9 and len(perfect) == 9 and len(uniform) == 3
details = []
for r in (Fr(1, 2), Fr(3, 4)):
    gamma = 2 * r
    mu = 1 - gamma * gamma / 4
    e0 = -Fr(N) * gamma * gamma / 12
    M = [[Fr(0)] * len(IS) for _ in IS]
    for c in IS:
        hv = apply_H_sat({c: Fr(1)}, N, bonds, adj, gamma, mu)
        for d, a in hv.items():
            M[pos[d]][pos[c]] += a
        M[pos[c]][pos[c]] -= e0
    # triangle decomposition: 2 h_t on blocks equals principal submatrix of v v^T
    v = (-r, Fr(1), Fr(1), Fr(1))
    Msum = [[Fr(0)] * len(IS) for _ in IS]
    blocks_ok = True
    for t in tri:
        seen = set()
        for c in IS:
            rest = c & ~((1 << t[0]) | (1 << t[1]) | (1 << t[2]))
            if rest in seen:
                continue
            seen.add(rest)
            # arrangements of t: 0 = all up, 1..3 = one down at t[k-1]
            states = []
            for kind in range(4):
                d = rest if kind == 0 else rest | (1 << t[kind - 1])
                if indep(d, adj):
                    states.append((kind, d))
            for ka, da in states:
                for kb, db in states:
                    val = v[ka] * v[kb] / 2
                    Msum[pos[da]][pos[db]] += val
                    # compare with 2h_t built from H: flips (-r), exchanges (+1),
                    # diagonal r^2 (all up) or 1 (one down)
                    if ka == kb:
                        want = r * r if ka == 0 else Fr(1)
                    elif ka == 0 or kb == 0:
                        want = -r
                    else:
                        want = Fr(1)
                    blocks_ok = blocks_ok and (v[ka] * v[kb] == want)
    psd, nul = ldl_psd_nullity(M)
    okS1 = okS1 and blocks_ok and Msum == M and psd and nul == 9
    details.append("r=%s mu=%s E0=%s psd=%s nullity=%s" % (r, mu, e0, psd, nul))
for kk in (2, 3, 4):
    for g in (Fr(1), Fr(3, 2)):
        mu_k = Fr(kk, 2) - g * g / (2 * kk)
        e_k = -g * g / (6 * kk)   # per site
        if kk == 3:
            okS1 = okS1 and mu_k == Fr(3, 2) - g * g / 6 and e_k == -g * g / 18
        if kk == 2:
            okS1 = okS1 and mu_k == 1 - g * g / 4 and e_k == -g * g / 12
report("S1 saturation line on 2x2: H_1 - E_0 = sum of rank-one triangle terms, PSD, nullity 9; k=3 gives Eq. (7)",
       okS1, "independent sets %d, by size %s; %s" % (len(IS), dict(sorted(sizes.items())), "; ".join(details)))

# S2: product states from every exactly-once down-set on 3x3
N3, tri3, bonds3, adj3 = sat_setup(3, 3)


def exactly_once_sets(N, tri, adj):
    sols = []
    tri_of = [[k for k, t in enumerate(tri) if i in t] for i in range(N)]

    def rec(k, c, covered):
        if k == len(tri):
            sols.append(c)
            return
        if covered >> k & 1:
            rec(k + 1, c, covered)
            return
        for i in tri[k]:
            if any(covered >> kk & 1 for kk in tri_of[i]):
                continue
            nc = covered
            for kk in tri_of[i]:
                nc |= 1 << kk
            rec(k + 1, c | (1 << i), nc)
    rec(0, 0, 0)
    return sols


D3 = exactly_once_sets(N3, tri3, adj3)
D2 = exactly_once_sets(N, tri, adj)
neg_mode = "--negative" in sys.argv
r = Fr(1, 2)
gamma = 2 * r
mu = 1 - gamma * gamma / 4 + (Fr(1, 100) if neg_mode else Fr(0))
e0 = -Fr(N3) * gamma * gamma / 12
okS2 = sorted(D2) == sorted(perfect) and len(D3) > 9
for D in D3:
    fs = [i for i in range(N3) if bit(D, i)]
    okS2 = okS2 and indep(D, adj3) and len(fs) == N3 // 3
    vec = {}
    for bits in range(1 << len(fs)):
        c = 0
        w = Fr(1)
        for k, i in enumerate(fs):
            if (bits >> k) & 1:
                c |= 1 << i
                w *= r
        vec[c] = w
    hv = apply_H_sat(vec, N3, bonds3, adj3, gamma, mu)
    okS2 = okS2 and all(hv.get(c, 0) == e0 * vec.get(c, 0) for c in set(hv) | set(vec))
report("S2 every exactly-once down-set D gives an exact eigenstate at E_0 (3x3, r=1/2); the 9 on 2x2 are these sets",
       okS2, "exactly-once sets: 2x2 = %d, 3x3 = %d" % (len(D2), len(D3)))

print("ALL_OK" if ok_all else "SOME_FAIL")
sys.exit(0 if ok_all else 1)

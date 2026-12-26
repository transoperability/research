#!/usr/bin/env python3
"""Independent checker for extensions of Lu-Pan-Zhang, arXiv:2612.41430v1
("A counterexample to Tuza's saturation conjecture").

Built from the paper's own definitions (Section 2, Lemma 2.1, Lemma 3.1):
  H = disjoint cliques A, B, C, D, S; a in X subset A, b in Y subset B;
  S = U + V + {z}; edge ab; S joined to X u Y; U joined to C; V joined to D.
Optional pendant extension: S also contains W (q vertices), clique E joined to W.

No file writes, no network, no os import. Standard library only.
Usage: python3 -I independent_check_tuza_template.py [--full] [--v11-only] [--v12-only]
"""
import sys

# ---------------------------------------------------------------- model
# classes: name -> size ; every class induces a clique; inter-class relation
# is complete or empty (so vertices in one class are twins up to ab).
def classes_of(r, s, x1, x2, u, v, c, d, q=0, e=0):
    sz = {"a": 1, "Xp": x1 - 1, "Ap": r - x1, "b": 1, "Yp": x2 - 1, "Bp": r - x2,
          "C": c, "D": d, "U": u, "V": v, "z": 1, "W": q, "E": e}
    assert s == u + v + 1 + q
    adj = set()
    def j(P, Q):
        adj.add((P, Q)); adj.add((Q, P))
    A = ["a", "Xp", "Ap"]; B = ["b", "Yp", "Bp"]
    Sc = ["U", "V", "z", "W"]
    for L in (A, B, Sc):
        for P in L:
            for Q in L:
                if P != Q:
                    j(P, Q)
    j("a", "b")
    for P in Sc:
        for Q in ("a", "Xp", "b", "Yp"):
            j(P, Q)
    j("U", "C"); j("V", "D"); j("W", "E")
    sz = {k: w for k, w in sz.items() if w > 0}
    adj = {(P, Q) for (P, Q) in adj if P in sz and Q in sz}
    return sz, adj

def build_graph(sz, adj):
    """Explicit graph as list of int bitmasks; also class label per vertex."""
    lab = []
    for P in sorted(sz):
        lab += [P] * sz[P]
    n = len(lab)
    nb = [0] * n
    for i in range(n):
        for k in range(i + 1, n):
            P, Q = lab[i], lab[k]
            if P == Q or (P, Q) in adj:
                nb[i] |= 1 << k; nb[k] |= 1 << i
    return lab, nb

def pc(x):
    return bin(x).count("1")

def edge_stats(nb):
    n = len(nb)
    deg = [pc(m) for m in nb]
    out = []
    for i in range(n):
        m = nb[i] >> (i + 1)
        k = i + 1
        while m:
            if m & 1:
                cod = pc(nb[i] & nb[k])
                out.append((i, k, cod, max(deg[i], deg[k]) + cod))
            m >>= 1; k += 1
    return deg, out

# quotient (class-level) weights: independent second route
def class_edge_stats(sz, adj):
    def nbr(P, Q):
        return P == Q or (P, Q) in adj
    def deg(P):
        return sum(sz[R] for R in sz if R != P and (P, R) in adj) + sz[P] - 1
    res = {}
    for P in sz:
        for Q in sz:
            if P > Q or not nbr(P, Q) or (P == Q and sz[P] < 2):
                continue
            cod = 0
            for R in sz:
                if nbr(R, P) and nbr(R, Q):
                    cod += sz[R] - (R == P) - (R == Q)
            res[(P, Q)] = (cod, max(deg(P), deg(Q)) + cod)
    return res

# ---------------------------------------------------- exact Lemma 2.1 value
def min_largest_component(sz, adj, t):
    """min over |T| = t of the largest component of H - T (exact, via twin classes)."""
    names = sorted(sz)
    best = None
    L = len(names)
    for mask in range(1 << L):
        F = [names[i] for i in range(L) if mask >> i & 1]
        cost = sum(sz[P] for P in F)
        if cost > t:
            continue
        rest = [P for P in names if P not in F]
        seen = set(); comps = []
        for P in rest:
            if P in seen:
                continue
            stack = [P]; seen.add(P); tot = 0
            while stack:
                X = stack.pop(); tot += sz[X]
                for Y in rest:
                    if Y not in seen and (X, Y) in adj:
                        seen.add(Y); stack.append(Y)
            comps.append(tot)
        beta = t - cost
        comps.sort(reverse=True)
        while beta > 0 and comps and comps[0] > 0:
            comps[0] -= 1; beta -= 1; comps.sort(reverse=True)
        val = comps[0] if comps else 0
        if best is None or val < best:
            best = val
    return best

# ---------------------------------------------------- exact vertex connectivity
def local_conn(nb, sV, tV, cap_stop):
    """max number of internally vertex-disjoint s-t paths (unit vertex capacities)."""
    n = len(nb)
    # node 2i = in, 2i+1 = out ; arc in->out cap 1 (inf for s,t) ; out_i -> in_j cap inf
    INF = 10 ** 9
    g = {}
    def add(a, b, cp):
        g.setdefault(a, {}); g.setdefault(b, {})
        g[a][b] = g[a].get(b, 0) + cp
        g[b].setdefault(a, 0)
    for i in range(n):
        add(2 * i, 2 * i + 1, INF if i in (sV, tV) else 1)
        m = nb[i]; k = 0
        while m:
            if m & 1:
                add(2 * i + 1, 2 * k, INF)
            m >>= 1; k += 1
    src, snk = 2 * sV + 1, 2 * tV
    flow = 0
    while flow < cap_stop:
        par = {src: None}; qu = [src]; h = 0
        while h < len(qu) and snk not in par:
            x = qu[h]; h += 1
            for y, cp in g[x].items():
                if cp > 0 and y not in par:
                    par[y] = x; qu.append(y)
        if snk not in par:
            break
        y = snk
        while par[y] is not None:
            x = par[y]; g[x][y] -= 1; g[y][x] += 1; y = x
        flow += 1
    return flow

def vertex_connectivity(nb):
    n = len(nb)
    full = (1 << n) - 1
    best = n - 1
    i = 0
    while i <= best and i < n:
        nonadj = full & ~nb[i] & ~(1 << i)
        k = 0; m = nonadj
        while m:
            if m & 1:
                f = local_conn(nb, i, k, best)
                if f < best:
                    best = f
            m >>= 1; k += 1
        i += 1
    return best

def connected_without(nb, removed):
    n = len(nb)
    alive = [i for i in range(n) if i not in removed]
    if not alive:
        return True
    rm = 0
    for x in removed:
        rm |= 1 << x
    seen = 1 << alive[0]; frontier = seen
    while frontier:
        new = 0; m = frontier; k = 0
        while m:
            if m & 1:
                new |= nb[k]
            m >>= 1; k += 1
        new &= ~rm & ~seen
        seen |= new; frontier = new
    return pc(seen) == len(alive)

# ---------------------------------------------------- Theorem-1 style search
def report_conditions(r, s, x1, x2, u, v, c, d):
    """Return (cond1, cond2, cond3) exactly as the extension report lists them."""
    c1 = u >= 1 and v >= 0 and u > s - (x1 + x2) and c + x1 + x2 > r
    c2 = c + u <= r and d + v + 2 <= r and x1 + x2 + v <= s and x1 + x2 + u - 1 <= s
    return c1, c2

def cond3(sz, adj, r, s):
    st = class_edge_stats(sz, adj)
    inside = {"A": {"a", "Xp", "Ap"}, "B": {"b", "Yp", "Bp"}, "CU": {"C", "U"},
              "DV": {"D", "V"}, "S": {"U", "V", "z", "W"}}
    for (P, Q), (cod, wt) in st.items():
        is_ab = {P, Q} == {"a", "b"}
        if not is_ab and cod <= s:
            return False
        if wt < r + 2 * s:
            return False
        if any(P in grp and Q in grp for grp in inside.values()) and wt <= r + 2 * s:
            return False
    return True

def template_search(nmax, use_exact_l21):
    sols = []
    for r in range(2, nmax // 2 + 1):
        for s in range(2, nmax - 2 * r + 1):
            for x1 in range(1, min(r, s) + 1):
                for x2 in range(1, min(r, s - x1) + 1):
                    for u in range(1, s):
                        v = s - 1 - u
                        if x1 + x2 + v > s or x1 + x2 + u - 1 > s:
                            continue
                        if not use_exact_l21 and not u > s - (x1 + x2):
                            continue
                        for c in range(0, r - u + 1):
                            if not use_exact_l21 and not c + x1 + x2 > r:
                                continue
                            # necessary for condition (3): an edge inside C (c >= 2) has
                            # weight 2(c+u)-3 and must exceed r+2s (re-checked by cond3)
                            if c >= 2 and 2 * (c + u) - 3 <= r + 2 * s:
                                continue
                            for d in range(0, r - v - 1):
                                if 2 * r + c + d + s > nmax:
                                    break
                                # same necessary filter for an edge inside D
                                if d >= 2 and 2 * (d + v) - 3 <= r + 2 * s:
                                    continue
                                sz, adj = classes_of(r, s, x1, x2, u, v, c, d)
                                if not cond3(sz, adj, r, s):
                                    continue
                                if use_exact_l21 and min_largest_component(sz, adj, s) <= r:
                                    continue
                                sols.append((2 * r + c + d + s, (r, s, x1, x2, u, v, c, d)))
    sols.sort()
    return sols

# ---------------------------------------------------- families
def fam(k, r, q=0):
    s = 4 * k - 2 + q
    return dict(r=r, s=s, x1=k, x2=k, u=2 * k - 1, v=2 * k - 2,
                c=r - 2 * k + 1, d=r - 2 * k, q=q, e=(r - q) if q else 0)

def check_family(k, r, q=0, do_kappa=True):
    p = fam(k, r, q)
    sz, adj = classes_of(**p)
    lab, nb = build_graph(sz, adj)
    deg, es = edge_stats(nb)
    s = p["s"]
    wmin = min(w for (_, _, _, w) in es)
    nmin = sum(1 for e in es if e[3] == wmin)
    cods = [e for e in es if e[2] <= s]
    ab_ok = len(cods) == 1 and {lab[cods[0][0]], lab[cods[0][1]]} == {"a", "b"} and cods[0][2] == s
    ia = lab.index("a"); ib = lab.index("b")
    wab = max(deg[ia], deg[ib]) + pc(nb[ia] & nb[ib])
    # cross-check quotient weights against explicit graph
    qst = class_edge_stats(sz, adj)
    qmin = min(w for (_, w) in qst.values())
    l21 = min_largest_component(sz, adj, s)
    # Lemma 2.2 style fit conditions used in the extension (sizes of embedded pieces)
    l22 = (p["c"] + p["u"] <= r and p["d"] + p["v"] + 2 <= r)
    kap = vertex_connectivity(nb) if do_kappa else None
    cutX = [i for i in range(len(lab)) if lab[i] in ("a", "Xp")]
    cutW = [i for i in range(len(lab)) if lab[i] == "W"]
    cut = cutW if q else cutX
    return dict(n=len(lab), s=s, kappa=kap, cut_size=len(cut), cut_disconnects=not connected_without(nb, set(cut)),
                wt_ab=wab, rp2s=r + 2 * s, wmin=wmin, qmin=qmin, n_min_wt=nmin, ab_unique_codeg_s=ab_ok,
                l21_min_largest=l21, l21_ok=l21 > r, l22_fit=l22)

# ======================================================= v1.1.0: residue graphs
# G(k,r,m,t,a,kc): P = K_s universal; Q_1..Q_m = K_r, each with a fixed a-subset S_i;
# R0 = t vertices joined to P and to every S_i; R0 = K_t (kc None) or K_kc v co-K_{t-kc}.
# t = 1, a = k-1 is the graph G_m^(k,r) of Theorem 4.2.

def h_classes(k, r):
    p = fam(k, r, 0)
    sz, adj = classes_of(**p)
    names = sorted(sz)
    idx = {P: i for i, P in enumerate(names)}
    L = len(names)
    am = [0] * L
    for (P, Q) in adj:
        am[idx[P]] |= 1 << idx[Q]
    return p, names, [sz[P] for P in names], am

def residue_graph_embeds(k, r, t, a, kc):
    """Exact test (all m large): does H_{k,r} embed in G(k,r,m,t,a,kc)?
    By (2.1) embed H - T (|T| = s) into G - P.  W = preimage of R0; every component K of
    H - T - W lies in one Q_i, so |K| <= r and its vertices adjacent to W go to S_i (<= a).
    H[W] must fit in R0: |W| <= t, and in the split case |W| <= kc + min(alpha, t - kc),
    alpha = largest set of pairwise non-adjacent classes met by W (each class is a clique).
    Vertices of a class are twins, so it suffices to choose per class the numbers kept in
    components (rho) and in W (omega); the optimal choice for fixed supports is greedy
    (proof in CHECK.md). Returns a witness (Rmask, Wmask, tau) or None."""
    p, names, sz, am = h_classes(k, r)
    s = p["s"]; L = len(names); nH = sum(sz)
    alpha = [0] * (1 << L)
    for W in range(1 << L):
        best = 0; sub = W
        while True:
            ok = True; x = sub
            while x and ok:
                i = (x & -x).bit_length() - 1
                if am[i] & sub:
                    ok = False
                x &= x - 1
            if ok:
                best = max(best, pc(sub))
            if sub == 0:
                break
            sub = (sub - 1) & W
        alpha[W] = best
    nmask = [0] * (1 << L)
    for W in range(1 << L):
        m = W; x = W
        while x:
            i = (x & -x).bit_length() - 1
            m |= am[i]; x &= x - 1
        nmask[W] = m
    comps_of = []
    for R in range(1 << L):
        seen = 0; comps = []
        for i in range(L):
            if R >> i & 1 and not seen >> i & 1:
                comp = 1 << i; fr = comp
                while fr:
                    j = (fr & -fr).bit_length() - 1; fr &= fr - 1
                    new = am[j] & R & ~comp
                    comp |= new; fr |= new
                seen |= comp; comps.append(comp)
        comps_of.append(comps)
    Wlist = [W for W in range(1 << L) if pc(W) <= t]
    for R in range(1 << L):
        comps = comps_of[R]
        for W in Wlist:
            Om = t if kc is None else min(t, kc + alpha[W])
            if pc(W) > Om:
                continue
            if any(sz[i] < 2 for i in range(L) if (R & W) >> i & 1):
                continue
            N = nmask[W]
            ok = True; rho_tot = 0; rho_RW = 0; rho_W = 0
            for K in comps:
                cls = [i for i in range(L) if K >> i & 1]
                nN = sum(1 for i in cls if N >> i & 1)
                if nN > a or len(cls) > r:
                    ok = False; break
                rcap = r - len(cls); ncap = a - nN
                ext = {i: sz[i] - (1 if W >> i & 1 else 0) - 1 for i in cls}
                x = min(rcap, sum(ext[i] for i in cls if not N >> i & 1))
                y = min(ncap, rcap - x, sum(ext[i] for i in cls if N >> i & 1 and not W >> i & 1))
                z = min(ncap - y, rcap - x - y, sum(ext[i] for i in cls if W >> i & 1))
                rho_tot += len(cls) + x + y + z
                rho_W += sum(1 for i in cls if W >> i & 1) + z
            if not ok:
                continue
            Lw = sum(sz[i] for i in range(L) if W >> i & 1) - rho_W
            tau = nH - rho_tot - min(Om, Lw)
            if tau <= s:
                return (R, W, tau)
    return None

def build_residue_graph(k, r, m, t, a, kc):
    s = 4 * k - 2
    n = s + r * m + t
    nb = [0] * n
    def e(i, j):
        nb[i] |= 1 << j; nb[j] |= 1 << i
    P = list(range(s)); Q = [list(range(s + r * i, s + r * (i + 1))) for i in range(m)]
    R0 = list(range(s + r * m, n))
    for i in range(n):
        for j in range(i + 1, n):
            if i < s:
                e(i, j)
    for q in Q:
        for x in q:
            for y in q:
                if x < y:
                    e(x, y)
    for x in R0:
        for q in Q:
            for y in q[:a]:
                e(x, y)
    core = R0 if kc is None else R0[:kc]
    for x in R0:
        for y in R0:
            if x < y and (x in core or y in core):
                e(x, y)
    return nb, P, Q, R0

def check_map(Hnb, Gnb, phi):
    if len(set(phi)) != len(phi):
        return False
    for i in range(len(Hnb)):
        m = Hnb[i] >> (i + 1); j = i + 1
        while m:
            if m & 1 and not Gnb[phi[i]] >> phi[j] & 1:
                return False
            m >>= 1; j += 1
    return True

def saturation_maps_t1(k, r):
    """Explicit maps of the Theorem 4.2 proof on G_4^(k,r) (t = 1): both non-edge types."""
    p = fam(k, r, 0); s = p["s"]
    sz, adj = classes_of(**p)
    lab, Hnb = build_graph(sz, adj)
    by = {}
    for i, P in enumerate(lab):
        by.setdefault(P, []).append(i)
    res = {}
    # type Q_0 - Q_1: S -> P, A -> Q_0, B -> Q_1 (a, b on the new edge), C -> Q_2, D -> Q_3
    Gnb, P, Q, R0 = build_residue_graph(k, r, 4, 1, k - 1, None)
    x, y = Q[0][r - 1], Q[1][r - 1]
    Gnb[x] |= 1 << y; Gnb[y] |= 1 << x
    phi = [0] * len(lab)
    Ssets = by["U"] + by["V"] + by["z"]
    for i, h in enumerate(Ssets): phi[h] = P[i]
    Aset = by["a"] + by["Xp"] + by["Ap"]; Bset = by["b"] + by["Yp"] + by["Bp"]
    phi[Aset[0]] = x; phi[Bset[0]] = y
    for i, h in enumerate(Aset[1:]): phi[h] = Q[0][i]
    for i, h in enumerate(Bset[1:]): phi[h] = Q[1][i]
    for i, h in enumerate(by["C"]): phi[h] = Q[2][i]
    for i, h in enumerate(by["D"]): phi[h] = Q[3][i]
    res["QQ"] = check_map(Hnb, Gnb, phi)
    # type z - Q_0 (vertex outside S_0): T = (S - z_H) + a -> P, z_H -> z, B -> Q_0 (Y on z's k nbrs),
    # A - a -> Q_1 (X - a on S_1), C -> Q_2, D -> Q_3
    Gnb, P, Q, R0 = build_residue_graph(k, r, 4, 1, k - 1, None)
    zG = R0[0]; w = Q[0][k - 1]
    Gnb[zG] |= 1 << w; Gnb[w] |= 1 << zG
    phi = [0] * len(lab)
    T = by["U"] + by["V"] + by["a"]
    for i, h in enumerate(T): phi[h] = P[i]
    phi[by["z"][0]] = zG
    for i, h in enumerate(by["b"] + by["Yp"] + by["Bp"]): phi[h] = Q[0][i]
    for i, h in enumerate(by["Xp"] + by["Ap"]): phi[h] = Q[1][i]
    for i, h in enumerate(by["C"]): phi[h] = Q[2][i]
    for i, h in enumerate(by["D"]): phi[h] = Q[3][i]
    res["zQ"] = check_map(Hnb, Gnb, phi)
    # edge count against 2e = (r+2s-1)n + 2(k-1)m - (s^2+sr+r-1)
    for m in (4, 5, 6):
        Gnb, P, Q, R0 = build_residue_graph(k, r, m, 1, k - 1, None)
        n = len(Gnb); twoe = sum(pc(x) for x in Gnb)
        res["2e_m%d" % m] = (twoe, (r + 2 * s - 1) * n + 2 * (k - 1) * m - (s * s + s * r + r - 1))
    # non-edges are exactly Q_i-Q_j and z-(Q_i - S_i)
    Gnb, P, Q, R0 = build_residue_graph(k, r, 4, 1, k - 1, None)
    n = len(Gnb); full = (1 << n) - 1
    non = sum(pc(full & ~Gnb[i] & ~(1 << i)) for i in range(n)) // 2
    res["nonedges"] = (non, 6 * r * r + 4 * (r - k + 1))
    return res

def main_v11():
    print("== v1.1.0: exact H-freeness of residue graphs (all m), controls marked (expect embed)")
    cases = [(3, 28, 1, 2, None, "G_m^(3,28) t=1"), (3, 28, 1, 3, None, "control a=k (expect embed)"),
             (3, 28, 21, 2, None, "K_t regime-1 top t=21"), (3, 28, 22, 2, None, "control K_t at t=22 (expect embed)"),
             (3, 28, 22, 2, 19, "split kc=19 t=22"), (3, 28, 27, 2, 19, "split kc=19 t=27"),
             (3, 28, 27, 2, 20, "control split kc=20 t=27 (expect embed)"),
             (4, 36, 1, 3, None, "G_m^(4,36) t=1"), (4, 36, 1, 4, None, "control a=k (expect embed)"),
             (4, 36, 26, 3, None, "K_t t=26"), (4, 36, 35, 3, 24, "split kc=24 t=35")]
    for (k, r, t, a, kc, name) in cases:
        print("  k=%d r=%d t=%d a=%d kc=%s %-38s embeds=%s" % (k, r, t, a, kc, name, residue_graph_embeds(k, r, t, a, kc)))
    print("== v1.1.0: saturation maps and edge counts for G_m^(k,r), t = 1")
    for (k, r) in [(3, 28), (4, 36)]:
        print("  k=%d r=%d:" % (k, r), saturation_maps_t1(k, r))

# ======================================================= v1.2.0: anchor-clique graphs
# G = P (K_s, universal) + n_anc anchor cliques K_r (fixed a_anc-subset joined to R0)
#     + many bulk cliques K_r (fixed a_bulk-subset joined to R0) + R0 (t vertices);
# R0 = K_t (kc None) or K_kc v co-K_{t-kc} (kc = 0: independent set).

def _alloc(cls, sz, N, W, r, a):
    """Greedy optimum for one clique receiving the component classes `cls`."""
    nN = sum(1 for i in cls if N >> i & 1)
    if nN > a or len(cls) > r:
        return None
    rcap = r - len(cls); ncap = a - nN
    ext = {i: sz[i] - (1 if W >> i & 1 else 0) - 1 for i in cls}
    x = min(rcap, sum(ext[i] for i in cls if not N >> i & 1))
    y = min(ncap, rcap - x, sum(ext[i] for i in cls if N >> i & 1 and not W >> i & 1))
    z = min(ncap - y, rcap - x - y, sum(ext[i] for i in cls if W >> i & 1))
    return (len(cls) + x + y + z, sum(1 for i in cls if W >> i & 1) + z)

def anchor_graph_embeds(k, r, t, a_anc, a_bulk, kc, n_anc=1):
    """Exact test (bulk cliques unlimited): does H_{k,r} embed?  Components of H - T - W go to
    cliques; several components may share one anchor (joint caps r and a_anc); a component in a
    bulk clique has its own clique.  Returns witness or None."""
    p, names, sz, am = h_classes(k, r)
    s = p["s"]; L = len(names); nH = sum(sz)
    alpha = [0] * (1 << L); nmask = [0] * (1 << L)
    for W in range(1 << L):
        best = 0; sub = W
        while True:
            x = sub; ok = True
            while x and ok:
                i = (x & -x).bit_length() - 1
                if am[i] & sub: ok = False
                x &= x - 1
            if ok: best = max(best, pc(sub))
            if sub == 0: break
            sub = (sub - 1) & W
        alpha[W] = best
        m = W; x = W
        while x:
            i = (x & -x).bit_length() - 1; m |= am[i]; x &= x - 1
        nmask[W] = m
    comps_of = []
    for R in range(1 << L):
        seen = 0; comps = []
        for i in range(L):
            if R >> i & 1 and not seen >> i & 1:
                comp = 1 << i; fr = comp
                while fr:
                    j = (fr & -fr).bit_length() - 1; fr &= fr - 1
                    new = am[j] & R & ~comp; comp |= new; fr |= new
                seen |= comp; comps.append([i for i in range(L) if comp >> i & 1])
        comps_of.append(comps)
    full = (1 << L) - 1
    Wlist = [W for W in range(1 << L) if pc(W) <= t]
    for R in range(1 << L):
        comps = comps_of[R]
        for W in Wlist:
            if sum(sz[i] for i in range(L) if not (R | W) >> i & 1) > s:
                continue
            if kc is None: Om = t
            else: Om = min(t, kc + min(alpha[W], t - kc))
            if pc(W) > Om: continue
            if any(sz[i] < 2 for i in range(L) if (R & W) >> i & 1): continue
            N = nmask[W]
            free = []; tied = []
            for K in comps:
                (tied if any(N >> i & 1 for i in K) else free).append(K)
            base_rho = 0; base_rw = 0; ok = True
            for K in free:
                g = _alloc(K, sz, N, W, r, a_bulk)
                if g is None: ok = False; break
                base_rho += g[0]; base_rw += g[1]
            if not ok: continue
            nt = len(tied); best = None
            for code in range((n_anc + 1) ** nt):
                groups = [[] for _ in range(n_anc)]; rho = base_rho; rw = base_rw; good = True; c = code
                for K in tied:
                    j = c % (n_anc + 1); c //= (n_anc + 1)
                    if j == 0:
                        g = _alloc(K, sz, N, W, r, a_bulk)
                        if g is None: good = False; break
                        rho += g[0]; rw += g[1]
                    else:
                        groups[j - 1] += K
                if not good: continue
                for G in groups:
                    if G:
                        g = _alloc(G, sz, N, W, r, a_anc)
                        if g is None: good = False; break
                        rho += g[0]; rw += g[1]
                if not good: continue
                Lw = sum(sz[i] for i in range(L) if W >> i & 1) - rw
                tau = nH - rho - min(Om, Lw)
                if best is None or tau < best: best = tau
            if best is not None and best <= s:
                return (R, W, best)
    return None

def build_anchor_graph(k, r, mb, t, a_anc, a_bulk, kc):
    """P, anchor Bc (index 0 of cliques), mb bulk cliques, R0."""
    s = 4 * k - 2; nc = mb + 1
    n = s + r * nc + t
    nb = [0] * n
    def e(i, j):
        nb[i] |= 1 << j; nb[j] |= 1 << i
    P = list(range(s)); Q = [list(range(s + r * i, s + r * (i + 1))) for i in range(nc)]
    R0 = list(range(s + r * nc, n))
    for i in P:
        for j in range(i + 1, n): e(i, j)
    for q in Q:
        for x in q:
            for y in q:
                if x < y: e(x, y)
    for x in R0:
        for ci, q in enumerate(Q):
            for y in q[:(a_anc if ci == 0 else a_bulk)]: e(x, y)
    if kc is None: core = set(R0)
    else: core = set(R0[:kc])
    for x in R0:
        for y in R0:
            if x < y and (x in core or y in core): e(x, y)
    return nb, P, Q, R0

def anchor_saturation_maps(k, r, t, a_anc, a_bulk, kc):
    """Maps of the stated proof for the three non-edge types (mb = 4 bulk cliques)."""
    p = fam(k, r, 0); s = p["s"]
    sz, adj = classes_of(**p)
    lab, Hnb = build_graph(sz, adj)
    by = {}
    for i, P_ in enumerate(lab): by.setdefault(P_, []).append(i)
    A = by["a"] + by["Xp"] + by["Ap"]; B = by["b"] + by["Yp"] + by["Bp"]
    out = {}
    def fresh():
        return build_anchor_graph(k, r, 4, t, a_anc, a_bulk, kc)
    # (i) anchor - bulk and bulk - bulk: S -> P, A, B on the two cliques, C, D on two more
    for name, (ci, cj) in (("anc-bulk", (0, 1)), ("bulk-bulk", (1, 2))):
        Gnb, P, Q, R0 = fresh()
        x, y = Q[ci][r - 1], Q[cj][r - 1]
        Gnb[x] |= 1 << y; Gnb[y] |= 1 << x
        others = [c for c in range(5) if c not in (ci, cj)]
        phi = [0] * len(lab)
        for i, h in enumerate(by["U"] + by["V"] + by["z"]): phi[h] = P[i]
        phi[A[0]] = x; phi[B[0]] = y
        for i, h in enumerate(A[1:]): phi[h] = Q[ci][i]
        for i, h in enumerate(B[1:]): phi[h] = Q[cj][i]
        for i, h in enumerate(by["C"]): phi[h] = Q[others[0]][i]
        for i, h in enumerate(by["D"]): phi[h] = Q[others[1]][i]
        out[name] = check_map(Hnb, Gnb, phi)
    # (ii) R0 - anchor (y gets 2k-1 anchor nbrs): X+Y+V -> P, z -> y, U+C -> anchor (U on nbrs of y)
    Gnb, P, Q, R0 = fresh()
    y0 = R0[-1]; w = Q[0][a_anc]
    Gnb[y0] |= 1 << w; Gnb[w] |= 1 << y0
    phi = [0] * len(lab)
    for i, h in enumerate(by["a"] + by["Xp"] + by["b"] + by["Yp"] + by["V"]): phi[h] = P[i]
    phi[by["z"][0]] = y0
    for i, h in enumerate(by["U"] + by["C"]): phi[h] = Q[0][i]
    for i, h in enumerate(by["Ap"]): phi[h] = Q[1][i]
    for i, h in enumerate(by["Bp"]): phi[h] = Q[2][i]
    for i, h in enumerate(by["D"]): phi[h] = Q[3][i]
    out["R0-anc"] = check_map(Hnb, Gnb, phi)
    # (iii) R0 - bulk (y gets k-1 bulk nbrs): U+V+b -> P, z -> y, A -> anchor (X on S_B),
    #       B - b -> bulk (Y - b on its k-1 nbrs), C, D -> two more bulk cliques
    Gnb, P, Q, R0 = fresh()
    y0 = R0[-1]; w = Q[1][a_bulk]
    Gnb[y0] |= 1 << w; Gnb[w] |= 1 << y0
    phi = [0] * len(lab)
    for i, h in enumerate(by["U"] + by["V"] + by["b"]): phi[h] = P[i]
    phi[by["z"][0]] = y0
    for i, h in enumerate(A): phi[h] = Q[0][i]
    for i, h in enumerate(by["Yp"] + by["Bp"]): phi[h] = Q[1][i]
    for i, h in enumerate(by["C"]): phi[h] = Q[2][i]
    for i, h in enumerate(by["D"]): phi[h] = Q[3][i]
    out["R0-bulk"] = check_map(Hnb, Gnb, phi)
    return out

def anchor_edges(k, r, mb, t, a_anc, a_bulk, kc):
    Gnb = build_anchor_graph(k, r, mb, t, a_anc, a_bulk, kc)[0]
    return sum(pc(x) for x in Gnb) // 2

def codeg_gap(k, r):
    p = fam(k, r, 0); sz, adj = classes_of(**p)
    lab, nb = build_graph(sz, adj)
    deg, es = edge_stats(nb)
    s = p["s"]
    cods = sorted(set(e[2] for e in es))
    return dict(s=s, min_codeg=cods[0], n_min=sum(e[2] == s for e in es), second=cods[1], expected=s + k - 2)

def main_v12():
    print("== v1.2.0: codegree gap (claim: unique codeg-s edge, next value s+k-2)")
    for (k, r) in [(3, 28), (4, 36), (5, 44), (6, 52)]:
        print("  k=%d r=%d" % (k, r), codeg_gap(k, r))
    print("== v1.2.0: exact H-freeness, anchor graphs (all numbers of bulk cliques); controls expect embed")
    cases = [(3, 28, 1, 4, 1, 0, 1, "Part1 coK_t t=1"), (3, 28, 2, 4, 1, 0, 1, "Part1 coK_t t=2"),
             (3, 28, 27, 4, 1, 0, 1, "Part1 coK_t t=27"),
             (3, 28, 21, 4, 1, None, 1, "G** regime1 K_t t=21"), (3, 28, 27, 4, 1, 19, 1, "G** regime2 kc=19 t=27"),
             (3, 28, 2, 4, 1, 0, 2, "control: two anchors"), (3, 28, 1, 4, 2, 0, 1, "control: a_bulk=k-1"),
             (3, 28, 1, 5, 1, 0, 1, "control: a_anc=2k-1"),
             (3, 28, 22, 4, 1, None, 1, "control: K_t t=22"), (3, 28, 27, 4, 1, 20, 1, "control: kc=20 t=27"),
             (4, 36, 1, 6, 2, 0, 1, "Part1 coK_t t=1"), (4, 36, 35, 6, 2, 0, 1, "Part1 coK_t t=35"),
             (4, 36, 25, 6, 2, None, 1, "G** regime1 K_t t=25"), (4, 36, 35, 6, 2, 23, 1, "G** regime2 kc=23 t=35"),
             (4, 36, 1, 6, 3, 0, 1, "control: a_bulk=k-1"), (4, 36, 1, 6, 2, 0, 2, "control: two anchors")]
    for (k, r, t, aa, ab, kc, na, name) in cases:
        print("  k=%d r=%d t=%2d a_anc=%d a_bulk=%d kc=%s anchors=%d %-26s embeds=%s" % (
            k, r, t, aa, ab, kc, na, name, anchor_graph_embeds(k, r, t, aa, ab, kc, na)))
    print("== v1.2.0: saturation maps (non-edge types of the proof), 1 anchor + 4 bulk")
    for (k, r, t, aa, ab, kc) in [(3, 28, 1, 4, 1, 0), (3, 28, 2, 4, 1, 0), (3, 28, 27, 4, 1, 19), (4, 36, 1, 6, 2, 0), (4, 36, 35, 6, 2, 23)]:
        print("  k=%d r=%d t=%d kc=%s:" % (k, r, t, kc), anchor_saturation_maps(k, r, t, aa, ab, kc))
    print("== v1.2.0: edge counts of G** vs the stated formula, and slope per added clique")
    for (k, r, t, aa, ab, kc) in [(3, 28, 1, 4, 1, None), (3, 28, 2, 4, 1, None), (3, 28, 27, 4, 1, 19), (4, 36, 1, 6, 2, None), (4, 36, 35, 6, 2, 23)]:
        s = 4 * k - 2
        for mb in (4, 5):
            ex = anchor_edges(k, r, mb, t, aa, ab, kc)
            eR = t * (t - 1) // 2 if kc is None else kc * (kc - 1) // 2 + kc * (t - kc)
            fo = s * (s - 1) // 2 + s * ((mb + 1) * r + t) + (mb + 1) * r * (r - 1) // 2 + t * (2 * k - 2) + mb * t * (k - 2) + eR
            print("  k=%d r=%d t=%d m=%d: explicit=%d formula=%d" % (k, r, t, mb, ex, fo))
        d = anchor_edges(k, r, 5, t, aa, ab, kc) - anchor_edges(k, r, 4, t, aa, ab, kc)
        print("     slope e(m+1)-e(m) = %d ; r*(B0 + t(k-2)/r) = %s" % (d, "%d/2" % (r * (r + 2 * s - 1) + 2 * t * (k - 2))))

def main():
    sys.stdout.reconfigure(line_buffering=True)
    full = "--full" in sys.argv
    if "--v12-only" in sys.argv:
        main_v12(); print("DONE"); return
    if "--v11-only" in sys.argv:
        main_v11(); print("DONE"); return
    print("== H_111 sanity (paper Lemma 3.1: min codeg 10 only ab, min wt 48, 21 edges; Lemma 2.1 > 28)")
    sz, adj = classes_of(28, 10, 3, 3, 5, 4, 23, 22)
    lab, nb = build_graph(sz, adj)
    deg, es = edge_stats(nb)
    print(" n=%d edges=%d min_codeg=%d n_codeg10=%d min_wt=%d n_wt48=%d" % (
        len(lab), len(es), min(e[2] for e in es), sum(e[2] == 10 for e in es),
        min(e[3] for e in es), sum(e[3] == 48 for e in es)))
    print(" exact min over |T|=10 of largest comp(H-T) = %d" % min_largest_component(sz, adj, 10))
    print(" kappa(H_111) = %d" % vertex_connectivity(nb))

    print("== Template search with the report's conditions (1)(2)(3), |V| <= 115")
    sols = template_search(115, False)
    m = sols[0][0] if sols else None
    print(" solutions=%d min_order=%s tuples_at_min=%s" % (len(sols), m, [t for (o, t) in sols if o == m]))
    print(" all tuples with order <= 113:", [x for x in sols if x[0] <= 113])

    print("== Template search with EXACT Lemma 2.1 in place of condition (1), keep (2)(3), |V| <= 111")
    sols2 = template_search(111, True)
    m2 = sols2[0][0] if sols2 else None
    print(" solutions=%d min_order=%s tuples_at_min=%s" % (len(sols2), m2, [t for (o, t) in sols2 if o == m2]))
    print(" all:", sols2)

    print("== Families H_{k,r} (q=0) and pendant H^{(q)}")
    cases = [(3, 28, 0), (3, 29, 0), (4, 36, 0), (4, 37, 0), (5, 44, 0), (6, 52, 0),
             (3, 30, 1), (3, 32, 2), (4, 38, 1), (4, 40, 2)]
    if full:
        cases += [(5, 45, 0), (7, 60, 0)]
    for (k, r, q) in cases:
        print(" k=%d r=%d q=%d:" % (k, r, q), check_family(k, r, q, True))
    print("== Boundary probe below r = 8k+4 (+2q): which conditions break (no kappa)")
    for (k, r, q) in [(3, 27, 0), (3, 26, 0), (4, 35, 0), (4, 34, 0), (5, 43, 0), (4, 37, 1), (4, 38, 2), (3, 29, 1)]:
        res = check_family(k, r, q, False)
        print(" k=%d r=%d q=%d: wt_ab=%d wmin=%d n_min_wt=%d ab_unique_codeg=%s l21=%d(ok=%s) l22=%s" % (
            k, r, q, res["wt_ab"], res["wmin"], res["n_min_wt"], res["ab_unique_codeg_s"],
            res["l21_min_largest"], res["l21_ok"], res["l22_fit"]))
    print("== x=2 sanity (why k in {1,2} needs the pendant construction)")
    sz, adj = classes_of(28, 6, 2, 2, 3, 2, 25, 24)
    lab, nb = build_graph(sz, adj)
    deg, es = edge_stats(nb)
    print(" r=28,s=6,x=2: edges with codeg<=s:", sum(e[2] <= 6 for e in es))
    main_v11()
    main_v12()
    print("DONE")

if __name__ == "__main__":
    main()

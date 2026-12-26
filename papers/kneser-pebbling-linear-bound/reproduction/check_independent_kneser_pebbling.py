#!/usr/bin/env python3
"""Independent exact check of tree weight-function bounds on odd Kneser graphs K(2t+1, t).

Builds every graph K(2t+1, t) for t = 1..TMAX explicitly (bitmasks), computes
distances from the root r = {1..t} and, in K - r, from u = {t+1..2t}, and then
constructs the strategies from their definitions rather than from closed forms:

  * the canonical lex-pruned tree (two-line parent rule),
  * its truncations at depth L (union of canonical paths from the vertices of
    N_L(r) at distance L-1 from u),
  * full depth-t leaves (every vertex of N_t(r) adjacent to a depth-(t-1) tree vertex),
  * extra depth-(t-1) leaves (vertices of N_{t-1}(r) outside the tree that are
    adjacent to a depth-(t-2) tree vertex),
  * the full breadth-first tree of K - r rooted at u (the giants' general strategy).

Every edge and every weight inequality w(parent) >= 2 w(child) is checked. Layers
N_d(r) are the orbits of the root stabiliser S_t x S_{t+1}, so averaging a strategy
over that group replaces each weight by its layer average; the Weight Function Lemma
with the Conic Lemma then gives  pi <= floor(total / min layer average) + 1.

Only the standard library is used; all arithmetic is exact (int, Fraction).
Exit code 0 iff every check passes. --mutate k perturbs one ingredient and must fail.
"""

import sys
from fractions import Fraction as F
from math import comb
from collections import deque

TMAX = 8
MUT = 0


def check(cond, msg, results):
    results.append((bool(cond), msg))


def build(t):
    N = 2 * t + 1
    full = (1 << N) - 1
    verts = [m for m in range(1 << N) if bin(m).count("1") == t]

    def nbrs(v):
        rest = full & ~v
        out = []
        # neighbours = t-subsets of the complement (t+1 elements): drop one element
        b = rest
        while b:
            low = b & -b
            out.append(rest & ~low)
            b ^= low
        return out

    r = (1 << t) - 1
    u = ((1 << t) - 1) << t
    e = 1 << (2 * t)

    def bfs(src, banned):
        dist = {src: 0}
        q = deque([src])
        while q:
            x = q.popleft()
            for y in nbrs(x):
                if y == banned or y in dist:
                    continue
                dist[y] = dist[x] + 1
                q.append(y)
        return dist

    dr = bfs(r, None)
    du = bfs(u, r)
    return dict(t=t, verts=verts, nbrs=nbrs, r=r, u=u, e=e, dr=dr, du=du)


def top(mask):
    return 1 << (mask.bit_length() - 1)


def canon_parent(G, v):
    r, u, e = G["r"], G["u"], G["e"]
    R, U = v & r, v & u
    if v & e:
        a = r & ~R
        return (a & ~top(a)) | (u & ~U)
    b = u & ~U
    return (r & ~R) | (b & ~top(b)) | e


def layer_sizes(G):
    t = G["t"]
    L = [0] * (t + 1)
    for v in G["verts"]:
        if v != G["r"]:
            L[G["dr"][v]] += 1
    return L


def canon_tree(G, L, results):
    """Union of canonical paths to r from vertices of N_L(r) at distance L-1 from u."""
    dr, du = G["dr"], G["du"]
    adj_ok = True
    tree = {G["u"]: G["r"]}
    for v in G["verts"]:
        if v == G["r"] or dr[v] != L or du.get(v) != L - 1:
            continue
        x = v
        while x != G["u"]:
            p = canon_parent(G, x)
            if bin(p).count("1") != G["t"] or (p & x) or dr[p] != dr[x] - 1 or du[p] != du[x] - 1:
                adj_ok = False
                break
            if x in tree and tree[x] != p:
                adj_ok = False
            tree[x] = p
            x = p
    check(adj_ok, "t=%d L=%d canonical parent rule gives tree edges toward r" % (G["t"], L), results)
    return tree


def closed_counts(t, L):
    # closed-form layer counts as stated in the report (Prop. 2.1 and its truncation)
    m = L // 2
    out = []
    for d in range(1, L + 1):
        j = d // 2
        if d == 1:
            out.append(1)
        elif L % 2 == 0:
            out.append(comb(t - (m - j), j) * (comb(t - (m - j), j - 1) if d % 2 == 0 else comb(t - (m - j) + 1, j)))
        else:
            out.append(comb(t - (m - j), j) * (comb(t - (m - j) - 1, j - 1) if d % 2 == 0 else comb(t - (m - j), j)))
    return out


def layer_avg(G, wmap, sizes):
    t = G["t"]
    s = [F(0)] * (t + 1)
    for v, w in wmap.items():
        s[G["dr"][v]] += w
    return [s[d] / sizes[d] for d in range(1, t + 1)]


def bound(c, sizes):
    tot = sum(c[d - 1] * sizes[d] for d in range(1, len(c) + 1))
    m = min(c)
    return (tot / m).__floor__() + 1 if m > 0 else None


def valid_weights(G, tree, wmap):
    for v, p in tree.items():
        if p == G["r"]:
            continue
        if wmap[p] < 2 * wmap[v]:
            return False
    return True


def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        MUT = int(sys.argv[2])
    res = []
    claims = {4: 132, 5: 500, 6: 2007, 7: 7243, 8: 30472}
    giants = {}
    mine = {}
    for t in range(1, TMAX + 1):
        G = build(t)
        n = comb(2 * t + 1, t)
        sizes = layer_sizes(G)
        check(sizes[1:] == [comb(t, d // 2) * comb(t + 1, (d + 1) // 2) for d in range(1, t + 1)],
              "t=%d layer sizes |N_d| = C(t,floor(d/2)) C(t+1,ceil(d/2))" % t, res)
        # canonical tree and truncations, counted from the graph
        trees = {}
        for L in range(1, t + 1):
            tr = canon_tree(G, L, res)
            trees[L] = tr
            cnt = [0] * (L + 1)
            for v in tr:
                cnt[G["dr"][v]] += 1
            check(cnt[1:] == closed_counts(t, L), "t=%d L=%d layer counts match closed form" % (t, L), res)
        T = trees[t]
        w = {v: F((t + 1) * 2 ** (t + 1 - G["dr"][v])) for v in T}
        check(valid_weights(G, T, w), "t=%d canonical weights halve along edges" % t, res)
        c = layer_avg(G, w, sizes)
        check(all(c[i] >= c[i + 1] for i in range(t - 1)), "t=%d canonical layer averages non-increasing" % t, res)
        check(c[-1] == 2 * ((t + 1) // 2), "t=%d last canonical layer average = 2*ceil(t/2)" % t, res)
        b1 = bound(c, sizes)
        check(n <= b1 <= 2 * n, "t=%d single canonical tree bound %d in [n, 2n], n=%d" % (t, b1, n), res)
        if t % 2 == 1:
            check(b1 <= 2 * n - 1, "t=%d odd: bound <= 2n-1" % t, res)
        # giants' general strategy: breadth-first tree of K - r rooted at u, keeping the
        # vertices of N_d(r) at distance d-1 from u (all d) and those of N_t(r) at distance t
        du = G["du"]
        keep = [v for v in G["verts"] if v != G["r"] and (du[v] == G["dr"][v] - 1 or (G["dr"][v] == t and du[v] == t))]
        ks = set(keep)
        bw = {v: F((t + 1) * 2 ** (t - du[v])) for v in keep}
        bt = {}
        for v in keep:
            if v == G["u"]:
                bt[v] = G["r"]
                continue
            bt[v] = next(y for y in G["nbrs"](v) if y in ks and du[y] == du[v] - 1)
        check(valid_weights(G, bt, bw), "t=%d breadth-first tree weights valid" % t, res)
        cg = layer_avg(G, bw, sizes)
        check(all(cg[d - 1] == ((d + 1) // 2) * 2 ** (t + 1 - d) for d in range(1, t)),
              "t=%d giants' layer averages = ceil(d/2) 2^(t+1-d) for d<t" % t, res)
        giants[t] = (cg, bound(cg, sizes))
        if t < 4:
            continue
        # full leaves: every vertex of N_t(r) outside the canonical tree hangs under a tree
        # neighbour of depth t-1 (weight 2(t+1)) or, failing that, of depth t (weight t+1)
        Ft = dict(T)
        fw = dict(w)
        for v in G["verts"]:
            if v == G["r"] or G["dr"][v] != t or v in T:
                continue
            ps = [p for p in G["nbrs"](v) if p in T]
            if ps:
                p = max(ps, key=lambda y: w[y])
                Ft[v] = p
                fw[v] = w[p] / 2 if MUT != 2 else w[p]
        check(valid_weights(G, Ft, fw), "t=%d full-leaf tree weights valid" % t, res)
        cf = layer_avg(G, fw, sizes)
        h = t // 2
        cl_claim = F(3 * h + 1) if t % 2 == 0 else F(3 * h + 3)
        mine.setdefault(t, {})["full_last"] = cf[-1]
        if t == 4:
            mix = [(a + b) / 2 for a, b in zip(cg, cf)]
            if MUT == 1:
                mix[-1] -= F(1, 2)
            mine[t]["value"] = bound(mix, sizes)
            mine[t]["vector"] = mix
            continue
        if t % 2 == 1:
            # extra leaves in N_{t-1}(r) outside the tree, each under its heaviest canonical
            # neighbour with weight beta * w(parent)/2, one common beta in [0, 1]
            extras = {}
            for v in G["verts"]:
                if v == G["r"] or G["dr"][v] != t - 1 or v in Ft:
                    continue
                ps = [p for p in G["nbrs"](v) if p in T]
                if ps:
                    extras[v] = max(w[p] for p in ps) / 2
            mine[t]["extras"] = len(extras)
            cap = sum(extras.values()) / sizes[t - 1]
            best = None
            cand = {F(0), F(1)}
            for d in range(1, t + 1):
                if d != t - 1 and cap > 0:
                    beta = (cf[d - 1] - cf[t - 2]) / cap
                    if 0 <= beta <= 1:
                        cand.add(beta)
            for beta in sorted(cand):
                cc = list(cf)
                cc[t - 2] += beta * cap
                b = bound(cc, sizes)
                if best is None or b < best:
                    best = b
            mine[t]["value"] = best
        else:
            # add multiples of truncated canonical trees (depth L, weights (t+1) 2^(L-d)) to lift low layers
            cc = list(cf)
            for L in range(t - 1, 0, -1):
                trL = trees[L]
                wl = {v: F((t + 1) * 2 ** (L - G["dr"][v])) for v in trL}
                check(valid_weights(G, trL, wl), "t=%d L=%d truncated tree weights valid" % (t, L), res)
                cL = layer_avg(G, wl, sizes)
                target = cc[-1]
                if cc[L - 1] < target:
                    lam = (target - cc[L - 1]) / cL[L - 1]
                    for d in range(1, t + 1):
                        cc[d - 1] += lam * cL[d - 1]
            mine[t]["value"] = bound(cc, sizes)
    # claimed record bounds: each must be met (or beaten) by an explicit valid combination
    for t, val in claims.items():
        got = mine[t]["value"]
        check(got is not None and got <= val, "t=%d explicit valid strategy gives %s <= claimed %d" % (t, got, val), res)
    check(mine[4]["full_last"] == 7, "t=4 full-leaf last layer average = 7", res)
    # giants' published values (Adauto et al., quoted in arXiv:2612.37687 p.7 and Table 2)
    check(giants[4][0] == [16, 8, 8, 7] and giants[4][1] == 141, "t=4 giants' coefficients (16,8,8,7) and bound 141", res)
    check(giants[5][1] == 610, "t=5 giants' tree bound 610", res)
    # exact universal-type inequality (t+1) W_raw(t) < 2 ceil(t/2) C(2t+1,t), checked t <= 600 from verified counts
    tops = 600 if MUT != 3 else 0
    okall = True
    for t in range(1, tops + 1):
        wr = sum(a * 2 ** (t - d) for d, a in enumerate(closed_counts(t, t), start=1))
        lhs = (t + 1) * wr
        if MUT == 4 and t == 7:
            lhs = 2 * ((t + 1) // 2) * comb(2 * t + 1, t)
        if not lhs < 2 * ((t + 1) // 2) * comb(2 * t + 1, t):
            okall = False
    check(okall and tops == 600, "linear inequality holds exactly for t = 1..600 (finite range)", res)
    # conjecture form: for t >= 17, 0.045 n^1.09 (lg n)^0.545 > 2n, via n >= 2^32 and monotonicity
    n17 = comb(35, 17)
    check(n17 >= 2 ** 32, "C(35,17) >= 2^32", res)
    # need n^0.09 (lg n)^0.545 > 400/9 at n = 2^32:  2^(2.88 + 0.545*5) = 2^5.605 > 400/9
    check(2 ** 5605 * 9 ** 1000 > 400 ** 1000 if MUT != 5 else False, "2^5.605 > 400/9 (integer form)", res)
    # and the same argument fails at t = 16 (n < 2^31), so t >= 17 is the edge of this argument
    check(comb(33, 16) < 2 ** 31, "C(33,16) < 2^31", res)
    fails = [m for ok, m in res if not ok]
    for ok, m in res:
        print(("PASS " if ok else "FAIL ") + m)
    print("records: " + ", ".join("t=%d %s" % (t, mine[t]["value"]) for t in sorted(mine)))
    print("extras: " + ", ".join("t=%d %d" % (t, mine[t]["extras"]) for t in sorted(mine) if "extras" in mine[t]))
    print("full last-layer averages: " + ", ".join("t=%d %s" % (t, mine[t]["full_last"]) for t in sorted(mine)))
    print("RESULT %d/%d %s" % (len(res) - len(fails), len(res), "PASS" if not fails else "FAIL"))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()

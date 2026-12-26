#!/usr/bin/env python3
"""Independent check of computations around
E. Steingrimsson, "A proposed involution exchanging area and bounce on Dyck paths",
arXiv:2612.37690v1.

Everything is recomputed from the definitions in the paper (Sections 1.1-1.4):
heights, area, bounce contacts, the diagram X(P), the parity set J(P) (slot
assignments and ordered lists, counted mod 2), the path order and the labeling
by symmetric differences.

Checks:
  1. The worked examples: Section 2.1 (n = 6, classes (7,3) and (3,7)) and
     Table 1 (n = 7, classes (17,2) and (2,17)), including V(7,3) != V(3,7).
  2. For n <= 7: the procedure never fails and D_n(A,B), D_n(B,A) get the same
     label set (Conjecture 1 in that range; the paper reports n <= 14).
  3. Alien labels (lambda(P) not in J(P)) and classes whose maxima of J collide,
     per n, under the Section 1.4 order; the n = 5 non-locality witness.
  4. Question 1 by brute force: run the procedure in EVERY path order of every
     class, collect the distinct path-to-label maps, and count distinct
     involutions as the product over pairs {(A,B),(B,A)}, A != B, of the number
     of distinct matchings. Done for n <= 7 (largest class at n = 7 has 8 paths).
  5. GL_m(F_2) by brute force over all row orders: distribution of the number of
     distinct label maps for m = 3, 4; "1 or even" and "odd number of
     support-respecting maps" for all of GL_3, GL_4 and a fixed sample of GL_5.
  6. Compositional inverse over F_2[z]: Phi(z_k) = coefficient of the inverse
     series; checks Phi(J(P)) = J(P') and Phi(J(Q)) = J(Q') in Section 2.1 and
     Phi(V(A,B)) = V(B,A) for all A != B, n <= 7.

Exact integer / set arithmetic only. Standard library only. No network, no files.
"""
import itertools
import sys
from functools import lru_cache
from math import factorial

ok_all = True


def report(name, ok, detail=""):
    global ok_all
    ok_all = ok_all and ok
    print(("PASS " if ok else "FAIL ") + name + ((" : " + detail) if detail else ""))


# ---------- Dyck paths (Section 1.1-1.2) ----------
def heights(n):
    out = []

    def rec(prefix):
        j = len(prefix)
        if j == n:
            if prefix[-1] == n:
                out.append(tuple(prefix))
            return
        lo = max(j + 1, prefix[-1] if prefix else 1)
        for h in range(lo, n + 1):
            rec(prefix + [h])
    rec([])
    return out


def contacts(e):
    n = len(e)
    q = [n]
    while q[-1] > 0:
        q.append(sum(1 for h in e if h < q[-1]))
    return q


def stats(e):
    n = len(e)
    A = sum(e[j] - (j + 1) for j in range(n))
    q = contacts(e)
    B = sum(q[1:-1])
    pts = []
    k = len(q) - 1
    for i in range(k):
        lo, hi = q[i + 1], q[i]
        for r in range(1, hi - lo + 1):
            pts.append((e[lo + r - 1] - q[i] + r - 1, i))
    return A, B, tuple(pts)


def word(e):
    w, cur = [], 0
    for h in e:
        w += ["N"] * (h - cur) + ["E"]
        cur = h
    return "".join(w)


def word_to_heights(wd):
    e, h = [], 0
    for c in wd:
        if c == "N":
            h += 1
        else:
            e.append(h)
    return tuple(e)


def trailing_ne(e):
    w = word(e)
    c = 0
    while w.endswith("NE" * (c + 1)):
        c += 1
    return c


# ---------- parity set J (Section 1.3) ----------
@lru_cache(maxsize=None)
def local(y, t):
    """partitions (as tuples) occurring an odd number of times among ordered
    lists of y nonnegative integers with sum t."""
    res = set()
    if y == 0:
        return frozenset([()]) if t == 0 else frozenset()

    def parts(rem, mx, cur):
        if rem == 0:
            yield tuple(cur)
            return
        for p in range(min(rem, mx), 0, -1):
            yield from parts(rem - p, p, cur + [p])
    for lam in parts(t, t, []):
        if len(lam) > y:
            continue
        mult = factorial(y) // factorial(y - len(lam))
        for v in set(lam):
            mult //= factorial(lam.count(v))
        if mult % 2:
            res.add(lam)
    return frozenset(res)


def merge(a, b):
    return tuple(sorted(a + b, reverse=True))


def polymul(P, Q):
    out = set()
    for a in P:
        for b in Q:
            out ^= {merge(a, b)}
    return frozenset(out)


def J_of(pts):
    n = len(pts)
    order = sorted(range(n), key=lambda i: (pts[i][1], pts[i][0]))
    states = {0: frozenset([()])}
    for i in order:
        x, y = pts[i]
        new = {}
        for mask, poly in states.items():
            for s in range(x + y, n):
                if mask >> s & 1:
                    continue
                loc = local(y, s - x - y)
                if not loc:
                    continue
                prod = polymul(poly, loc)
                m2 = mask | (1 << s)
                new[m2] = frozenset(set(new.get(m2, frozenset())) ^ set(prod))
        states = {m: p for m, p in new.items() if p}
    return states.get((1 << n) - 1, frozenset())


def P(s):  # "311" -> (3,1,1); "" -> ()
    return tuple(int(c) for c in s)


def label_class(items):
    """items: list of (heights, J) in processing order -> list of labels or None."""
    saved, labels = {}, []
    for _, J in items:
        S = set(J)
        while True:
            if not S:
                return None
            mu = max(S)
            if mu not in saved:
                saved[mu] = frozenset(S)
                labels.append(mu)
                break
            S ^= saved[mu]
    return labels


def classes_of(n):
    cl = {}
    for e in heights(n):
        A, B, pts = stats(e)
        cl.setdefault((A, B), []).append((e, J_of(pts)))
    for k in cl:
        cl[k].sort(key=lambda it: (-trailing_ne(it[0]), it[0]))
    return cl


def rref(vecs):
    basis = {}
    for v in vecs:
        v = set(v)
        while v:
            lead = max(v)
            if lead in basis:
                v ^= basis[lead]
            else:
                basis[lead] = frozenset(v)
                break
    # fully reduce
    keys = sorted(basis, reverse=True)
    for k in keys:
        for k2 in keys:
            if k2 != k and k in basis[k2]:
                basis[k2] = frozenset(set(basis[k2]) ^ basis[k])
    return frozenset(basis.values()), len(basis)


CL = {n: classes_of(n) for n in range(1, 8)}

# 1. worked examples
c73, c37 = CL[6][(7, 3)], CL[6][(3, 7)]
Jd = {word(e): J for e, J in c73 + c37}
ex_ok = (Jd["NNNEENENNEEE"] == {P("41"), P("32"), P("311"), P("221")}
         and Jd["NENNENNNEEEE"] == {P("311")}
         and Jd["NENNENEENNEE"] == {P(s) for s in ["41", "32", "311", "221", "2111", "11111"]}
         and Jd["NENENNENENEE"] == {P(s) for s in ["311", "2111", "11111"]})
lab73 = dict(zip([word(e) for e, _ in c73], label_class(c73)))
lab37 = dict(zip([word(e) for e, _ in c37], label_class(c37)))
ex_ok = ex_ok and lab73 == {"NENNENNNEEEE": P("311"), "NNNEENENNEEE": P("41")}
ex_ok = ex_ok and lab37 == {"NENENNENENEE": P("311"), "NENNENEENNEE": P("41")}
ex_ok = ex_ok and rref([J for _, J in c73])[0] != rref([J for _, J in c37])[0]
t1 = {(17, 2): [(4, 6, 7, 7, 7, 7, 7), (5, 5, 7, 7, 7, 7, 7)],
      (2, 17): [(2, 2, 4, 4, 5, 6, 7), (1, 2, 4, 5, 5, 6, 7)]}
c172, c217 = CL[7][(17, 2)], CL[7][(2, 17)]
ex_ok = ex_ok and [e for e, _ in c172] == t1[(17, 2)] and [e for e, _ in c217] == t1[(2, 17)]
ex_ok = ex_ok and [J for _, J in c172] == [{P("2")}, {P("2"), P("11")}]
ex_ok = ex_ok and [J for _, J in c217] == [{P("2"), P("11")}, {P("2")}]
ex_ok = ex_ok and label_class(c172) == [P("2"), P("11")] and label_class(c217) == [P("2"), P("11")]
report("worked examples (Sec. 2.1, Table 1) and V(7,3) != V(3,7)", ex_ok)

# 2-3. procedure, alien labels, collisions
alien, coll, okc = {}, {}, True
alien_classes = {}
for n in range(1, 8):
    alien[n] = coll[n] = 0
    for key, items in CL[n].items():
        labs = label_class(items)
        if labs is None or len(set(labs)) != len(labs):
            okc = False
            continue
        other = label_class(CL[n][(key[1], key[0])])
        okc = okc and other is not None and set(other) == set(labs)
        a = sum(1 for (_, J), l in zip(items, labs) if l not in J)
        alien[n] += a
        if a and n == 5:
            alien_classes[key] = a
        if len({max(J) for _, J in items}) < len(items):
            coll[n] += 1
report("procedure succeeds and label sets match (A,B)<->(B,A), n<=7", okc)
report("alien labels per n (n=1..7)", [alien[n] for n in range(1, 8)] == [0, 0, 0, 0, 2, 10, 54],
       str([alien[n] for n in range(1, 8)]) + " n=5 classes " + str(sorted(alien_classes)))
report("classes with colliding max J per n (n=1..7)", [coll[n] for n in range(1, 8)] == [0, 0, 0, 0, 4, 21, 82],
       str([coll[n] for n in range(1, 8)]))
lab5 = {}
for key, items in CL[5].items():
    for (e, J), l in zip(items, label_class(items)):
        lab5[e] = (key, J, l)
w = [lab5[(1, 2, 4, 5, 5)], lab5[(2, 4, 5, 5, 5)], lab5[(1, 4, 4, 4, 5)]]
report("n=5 non-locality witness", [x[0] for x in w] == [(2, 6), (6, 2), (3, 5)]
       and all(x[1] == {P("2")} for x in w) and [x[2] for x in w] == [P("11"), P("2"), P("2")])


# 4. Question 1 by brute force over all path orders
def label_maps(items):
    maps = set()
    for perm in itertools.permutations(range(len(items))):
        labs = label_class([items[i] for i in perm])
        maps.add(tuple(sorted(zip(perm, labs))))
    return maps


def count_involutions(n):
    tot = 1
    for (A, B), it1 in CL[n].items():
        if A >= B:
            continue
        it2 = CL[n][(B, A)]
        M1 = [dict(m) for m in label_maps(it1)]
        M2 = [{l: i for i, l in m} for m in label_maps(it2)]
        pairs = {tuple(m2[m1[i]] for i in range(len(it1))) for m1 in M1 for m2 in M2}
        tot *= len(pairs)
    return tot


inv = [count_involutions(n) for n in range(1, 7)]
report("distinct involutions by brute force over all orders, n=1..6", inv == [1, 1, 1, 1, 8, 196608], str(inv))
inv7 = count_involutions(7)
report("distinct involutions by brute force over all orders, n=7",
       inv7 == 1222733579296920738150424577085171966777753600000000, str(inv7))


# 5. GL_m(F_2): label maps over all row orders
def maps_of_matrix(rows, m):
    """rows: list of bitmasks; column c = bit c; lower index = larger partition."""
    res = set()
    supp = set()
    for perm in itertools.permutations(range(m)):
        saved, lab = {}, {}
        for r in perm:
            v = rows[r]
            while True:
                c = (v & -v).bit_length() - 1
                if c not in saved:
                    saved[c] = v
                    lab[r] = c
                    break
                v ^= saved[c]
        t = tuple(lab[r] for r in range(m))
        res.add(t)
        if all(rows[r] >> lab[r] & 1 for r in range(m)):
            supp.add(t)
    return res, supp


def rank(rows):
    rows, r = list(rows), 0
    basis = []
    for v in rows:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def gl(m):
    for rows in itertools.product(range(1, 1 << m), repeat=m):
        if rank(rows) == m:
            yield rows


dist = {}
par_ok = True
for m in (3, 4):
    d = {}
    for rows in gl(m):
        mp, sp = maps_of_matrix(rows, m)
        b = len(mp)
        d[b] = d.get(b, 0) + 1
        leads = [(v & -v).bit_length() for v in rows]
        par_ok = par_ok and ((b == 1) == (len(set(leads)) == m)) and (b == 1 or b % 2 == 0)
        par_ok = par_ok and len(sp) % 2 == 1
    dist[m] = dict(sorted(d.items()))
report("GL_3(F_2) distribution", dist[3] == {1: 48, 2: 72, 4: 48}, str(dist[3]))
report("GL_4(F_2) distribution", dist[4] == {1: 1536, 2: 4608, 4: 7296, 8: 4992, 10: 1536, 16: 192}, str(dist[4]))
cnt5, seed = 0, 12345
for _ in range(400):
    rows = []
    while True:
        rows = []
        for _ in range(5):
            seed = (seed * 1103515245 + 12345) % (1 << 31)
            rows.append((seed >> 8) % 31 + 1)
        if rank(rows) == 5:
            break
    mp, sp = maps_of_matrix(rows, 5)
    b = len(mp)
    leads = [(v & -v).bit_length() for v in rows]
    par_ok = par_ok and ((b == 1) == (len(set(leads)) == 5)) and (b == 1 or b % 2 == 0) and len(sp) % 2 == 1
    cnt5 += 1
report("'1 or even', rigidity, odd support count: all GL_3, GL_4 and %d GL_5 samples" % cnt5, par_ok)


# 6. compositional inverse over F_2[z]
DMAX = 22
# series coefficients are polynomials (frozenset of partitions) ; w(u) = u + sum z_k u^(k+1)
def smul(a, b, deg):
    out = [frozenset()] * (deg + 1)
    for i, x in enumerate(a):
        if not x:
            continue
        for j in range(0, deg + 1 - i):
            if b[j]:
                out[i + j] = frozenset(set(out[i + j]) ^ set(polymul(x, b[j])))
    return out


W = [frozenset()] + [frozenset([()])] + [frozenset([(k,)]) for k in range(1, DMAX)]  # coeff of u^s
W = W[:DMAX + 1]
# tilde z_k: coefficient of w^(k+1) in u(w); solve w-coefficients by recursion u = w - sum z_k u^(k+1) (char 2: minus = plus)
U = [frozenset(), frozenset([()])] + [frozenset()] * (DMAX - 1)
for _ in range(DMAX):
    acc = [frozenset(), frozenset([()])] + [frozenset()] * (DMAX - 1)
    pw = U[:]
    for k in range(1, DMAX):
        pw = smul(pw, U, DMAX)  # U^(k+1)
        for s in range(DMAX + 1):
            if pw[s]:
                acc[s] = frozenset(set(acc[s]) ^ set(polymul(frozenset([(k,)]), pw[s])))
    U = acc
TZ = {k: U[k + 1] for k in range(1, DMAX)}
inv_ok = True
# check u(w(u)) = u up to degree DMAX
comp = [frozenset()] * (DMAX + 1)
pw = [frozenset([()])] + [frozenset()] * DMAX
for r in range(0, DMAX + 1):
    if r > 0:
        pw = smul(pw, W, DMAX)
        if U[r]:
            for s in range(DMAX + 1):
                if pw[s]:
                    comp[s] = frozenset(set(comp[s]) ^ set(polymul(U[r], pw[s])))
inv_ok = comp[1] == frozenset([()]) and all(not comp[s] for s in range(2, DMAX + 1))


def phi(J):
    out = set()
    for lam in J:
        p = frozenset([()])
        for part in lam:
            p = polymul(p, TZ[part])
        out ^= set(p)
    return frozenset(out)


inv_ok = inv_ok and all(phi(phi(frozenset([(k,)]))) == frozenset([(k,)]) for k in range(1, 9))
inv_ok = inv_ok and phi(Jd["NNNEENENNEEE"]) == Jd["NENNENEENNEE"] and phi(Jd["NENNENNNEEEE"]) == Jd["NENENNENENEE"]
npairs = 0
for n in range(1, 8):
    for (A, B), it in CL[n].items():
        if A == B:
            continue
        inv_ok = inv_ok and rref([phi(J) for _, J in it])[0] == rref([J for _, J in CL[n][(B, A)]])[0]
        if A < B:
            npairs += 1
report("Phi involution; Phi(J(P))=J(P'), Phi(J(Q))=J(Q'); Phi(V(A,B))=V(B,A) n<=7", inv_ok and npairs == 134,
       "asymmetric pairs n<=7: %d" % npairs)

print("ALL_OK" if ok_all else "SOME_FAIL")
sys.exit(0 if ok_all else 1)

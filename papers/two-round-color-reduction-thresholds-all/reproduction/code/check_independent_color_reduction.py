#!/usr/bin/env python3
"""Independent exact check of two half-round labelings for two-round color reduction.

Problem (intermediate problem of round elimination, Kashyap-Huszar-Kerber-Maus,
arXiv:2612.21141v1, Lemma 10): a label Y on a half-edge x->y is a family of
collections; a collection is a family of nonempty subsets of O = [Delta+1].
  edge constraint on {x, y}: for every C1 in Y(x->y) and C2 in Y(y->x) there are
      s1 in C1, s2 in C2 with s1, s2 disjoint;
  node constraint at x with neighbour multiset (y_1..y_d), d <= Delta: there are
      C_i in Y(x->y_i) such that every choice s_i in C_i has a common element.
Checked here for the 8 -> 5 labeling (Delta = 4) and the 9 -> 6 labeling (Delta = 5)
by exhaustive enumeration over all neighbour multisets of every degree 0..Delta,
followed by a direct two-round simulation on random graphs of maximum degree Delta.

The counting step of the lower-bound arguments (disjoint intersections, width duality
w(b->b') + w(b'->b) <= Delta + 1, and d_i >= min(Delta - k + 1, Delta - w_ij)) is also
enumerated exhaustively: no profile survives for k = 3, 6 <= Delta <= 40; for k = 4,
Delta = 5 only (2,2,2,0) survives (the last step of that proof is a hand argument);
profiles do survive for k = 3, Delta in {4, 5}.

Standard library only; exact integer and bitmask arithmetic. Exit 0 iff all pass.
--mutate k breaks one ingredient and must make the check fail.
"""

import sys
import random
from itertools import combinations, combinations_with_replacement

MUT = 0


def msk(s):
    m = 0
    for a in s:
        m |= 1 << (a - 1)
    return m


def coll(*sets):
    return tuple(sorted(msk(s) for s in sets))


def k_subsets(base, k):
    return tuple(sorted(msk(c) for c in combinations(sorted(base), k)))


def labeling(delta):
    O = list(range(1, delta + 2))
    extra = list(range(delta + 2, delta + 5))
    Y = {}
    for a in O:
        for y in O + extra:
            if y != a:
                Y[(a, y)] = [coll([a])]
    for x in extra:
        for a in O:
            Y[(x, a)] = [coll([c for c in O if c != a])]
    if delta == 5:
        pairs = {7: (1, 2), 8: (3, 4), 9: (5, 6)}
        for x in extra:
            p, q = pairs[x]
            rest = [c for c in O if c not in (p, q)]
            for y in extra:
                if y != x:
                    Y[(x, y)] = [coll([p]), coll([q]), k_subsets(rest, 3)]
    else:
        Y[(6, 7)] = [coll([1]), coll([2]), coll([3, 5], [4, 5])]
        Y[(7, 6)] = [coll([3]), coll([4]), coll([1, 2, 4], [1, 3, 4, 5], [2, 3, 4, 5])]
        Y[(6, 8)] = [coll([1]), coll([2]), coll([3, 4], [3, 5])]
        Y[(8, 6)] = [coll([5]), k_subsets([1, 2, 3, 4], 3)]
        Y[(7, 8)] = [coll([3]), coll([4]), coll([1, 2], [1, 5])]
        Y[(8, 7)] = [coll([5]), k_subsets([1, 2, 3, 4], 3)]
        if MUT == 1:
            Y[(7, 8)] = [coll([3]), coll([4]), coll([1, 2], [1, 3])]
    if MUT == 2 and delta == 5:
        Y[(7, 8)] = [coll([1]), coll([2]), k_subsets([3, 4, 5, 6], 2)]
    return O, O + extra, Y


def edge_ok(Y, x, y):
    for C1 in Y[(x, y)]:
        for C2 in Y[(y, x)]:
            if not any((s1 & s2) == 0 for s1 in C1 for s2 in C2):
                return False
    return True


def reach(masks_bitmap, C, full):
    # masks_bitmap: set of reachable running intersections (as python set of ints)
    out = set()
    for m in masks_bitmap:
        for s in C:
            out.add(m & s)
    return frozenset(out)


def node_ok(Y, x, nbrs, full):
    states = {frozenset([full])}
    for y in nbrs:
        new = set()
        for st in states:
            for C in Y[(x, y)]:
                r = reach(st, C, full)
                if 0 not in r:
                    new.add(r)
        states = new
        if not states:
            return False
    return True


def witness(Y, x, nbrs, full):
    # constructive version: return one collection per neighbour (first found)
    def rec(i, st):
        if i == len(nbrs):
            return []
        for C in Y[(x, nbrs[i])]:
            r = reach(st, C, full)
            if 0 in r:
                continue
            tail = rec(i + 1, r)
            if tail is not None:
                return [C] + tail
        return None
    return rec(0, frozenset([full]))


def simulate(delta, colors, Y, full, trials, rng):
    n_edges = 0
    for _ in range(trials):
        n = rng.randint(2, 40)
        adj = {v: set() for v in range(n)}
        for _ in range(rng.randint(1, 3 * n)):
            a, b = rng.randrange(n), rng.randrange(n)
            if a != b and len(adj[a]) < delta and len(adj[b]) < delta:
                adj[a].add(b)
                adj[b].add(a)
        col = {}
        for v in range(n):
            used = {col[u] for u in adj[v] if u in col}
            free = [c for c in colors if c not in used]
            col[v] = rng.choice(free)
        # round 1: each node sees neighbour colours and fixes a witness tuple
        W = {}
        for v in range(n):
            nb = sorted(adj[v])
            w = witness(Y, col[v], [col[u] for u in nb], full)
            if w is None:
                return False, n_edges
            W[v] = dict(zip(nb, w))
        # round 2: exchange collections; both ends pick the same first disjoint pair
        pick = {}
        for v in range(n):
            for u in adj[v]:
                if v < u:
                    n_edges += 1
                    Cv, Cu = W[v][u], W[u][v]
                    pr = next(((s1, s2) for s1 in Cv for s2 in Cu if s1 & s2 == 0), None)
                    if pr is None:
                        return False, n_edges
                    pick[(v, u)], pick[(u, v)] = pr
        out = {}
        for v in range(n):
            m = full
            for u in adj[v]:
                m &= pick[(v, u)]
            if m == 0:
                return False, n_edges
            out[v] = (m & -m).bit_length()
        for v in range(n):
            for u in adj[v]:
                if out[v] == out[u] or not (1 <= out[v] <= delta + 1):
                    return False, n_edges
    return True, n_edges


def supp(C_list):
    s = 0
    for C in C_list:
        m = -1
        for x in C:
            m &= x
        s |= m
    return s


def width(C_list):
    return max(min(bin(x).count("1") for x in C) for C in C_list)


def profiles_survive(delta, k):
    return bool(surviving(delta, k))


def surviving(delta, k):
    """Is there d_1..d_k >= 0, sum <= delta+1, and widths 1..delta+1 with
    w_ij + w_ji <= delta+1 and d_i >= min(delta-k+1, delta-w_ij) for all i != j?"""
    lo = delta - k + 1
    found = []
    for d in combinations_with_replacement(range(delta + 2), k):
        if sum(d) > delta + 1:
            continue
        ok = True
        for i in range(k):
            for j in range(i + 1, k):
                # least widths forced on the two half-edges
                wi = 1 if d[i] >= lo else max(1, delta - d[i])
                wj = 1 if d[j] >= lo else max(1, delta - d[j])
                if wi + wj > delta + 1:
                    ok = False
        if ok:
            found.append(tuple(sorted(d, reverse=True)))
    return found


def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        if sys.argv[2] not in ("1", "2", "3", "4"):
            print("ERROR: invalid --mutate mode %r (expected 1..4)" % (sys.argv[2],), file=sys.stderr)
            sys.exit(2)
        MUT = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("usage: check_independent_color_reduction.py [--mutate 1|2|3|4]", file=sys.stderr)
        sys.exit(2)
    res = []
    rng = random.Random(20261223)
    for delta in (4, 5):
        O, colors, Y = labeling(delta)
        full = (1 << (delta + 1)) - 1
        e_ok = all(edge_ok(Y, x, y) for x in colors for y in colors if x < y)
        n_edges = sum(1 for x in colors for y in colors if x < y)
        res.append((e_ok, "Delta=%d: edge constraint on all %d colour pairs" % (delta, n_edges)))
        count = 0
        n_ok = True
        for x in colors:
            others = [y for y in colors if y != x]
            for d in range(delta + 1):
                for nb in combinations_with_replacement(others, d):
                    count += 1
                    if not node_ok(Y, x, list(nb), full):
                        n_ok = False
        res.append((n_ok, "Delta=%d: node constraint on all %d neighbour multisets (degrees 0..%d)" % (delta, count, delta)))
        sim_ok, ne = simulate(delta, colors, Y, full, 300, rng)
        res.append((sim_ok, "Delta=%d: two-round simulation, 300 random graphs, %d edges, proper output in [%d]" % (delta, ne, delta + 1)))
        extra = colors[delta + 1:]
        I0 = extra
        ints = []
        for b in I0:
            m = full
            for u in I0:
                if u != b:
                    m &= supp(Y[(b, u)])
            ints.append(bin(m).count("1"))
        ws = [width(Y[(b, u)]) for b in I0 for u in I0 if u != b]
        print("Delta=%d intersection sizes on the three extra colours %s, widths %s" % (delta, ints, ws))
    # counting step of the lower bounds
    top = 40 if MUT != 3 else 5
    res.append((all(not profiles_survive(dl, 3) for dl in range(6, top + 1)) and top == 40,
                "k=3: no admissible profile for 6 <= Delta <= 40"))
    sv = surviving(5, 4)
    if MUT == 4:
        sv = sv + [(3, 1, 1, 1)]
    res.append((sv == [(2, 2, 2, 0)],
                "k=4, Delta=5: counting leaves only the profile (2,2,2,0) %s" % sv))
    res.append((profiles_survive(4, 3) and profiles_survive(5, 3),
                "k=3, Delta in {4,5}: admissible profiles exist (no contradiction from counting alone)"))
    fails = [m for ok, m in res if not ok]
    for ok, m in res:
        print(("PASS " if ok else "FAIL ") + m)
    print("RESULT %d/%d PASS" % (len(res) - len(fails), len(res)))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()

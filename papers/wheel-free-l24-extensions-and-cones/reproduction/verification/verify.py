#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  "All 8,192 Six-Neuron L24 Extensions and an Infinite k-Fold Cone Family
   of Four-Maximal Counterexamples to Jeffs' Conjecture"

Zero external dependencies, zero floating-point operations, zero assert statements.
All geometric checks use exact integer and Fraction arithmetic.
"""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
import sys


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


def fmt_word(s):
    return "".join(str(x) for x in sorted(s)) if s else "0"


def build_base_objects():
    facets = [
        frozenset({1, 2, 3}),
        frozenset({1, 2, 4, 6}),
        frozenset({1, 4, 5}),
        frozenset({3, 5, 6}),
    ]
    delta = set()
    for f in facets:
        for r in range(len(f) + 1):
            for s in combinations(f, r):
                delta.add(frozenset(s))
    c24 = set(facets) | {
        frozenset({1, 2}),
        frozenset({1, 4}),
        frozenset({3}),
        frozenset({5}),
        frozenset({6}),
        frozenset(),
    }
    cstar = c24 | {frozenset({3, 5})}
    forb = {
        frozenset({1}),
        frozenset({1, 2, 4}),
        frozenset({3, 6}),
        frozenset({5, 6}),
    }
    opts = sorted(delta - cstar - forb, key=lambda s: (len(s), sorted(s)))
    return facets, delta, c24, cstar, forb, opts


def trunk_mask(code_list, subset):
    mask = 0
    for idx, w in enumerate(code_list):
        if subset.issubset(w):
            mask |= 1 << idx
    return mask


def count_nonempty_spokerim_wheels(n_neurons, code_set):
    """
    Exhaustively count trunk-representative quadruples (s1, s2, s3, tau)
    satisfying P(i), P(ii), and P(iii)^o over all 2^n subsets of [n].
    Because every facet of Delta(code) is in code, a subset eta is in Delta(code)
    iff Tk_code(eta) != empty. Thus P(i), P(ii), and P(iii)^o depend ONLY on
    trunk masks, and testing all distinct trunk masks covers all (2^n)^4 tuples!
    """
    code_list = sorted(code_set, key=lambda s: (len(s), sorted(s)))
    # Collect all distinct trunk masks over all 2^n subsets
    distinct_trunks = {}
    for bits in range(1 << n_neurons):
        sub = frozenset(i + 1 for i in range(n_neurons) if (bits >> i) & 1)
        tm = trunk_mask(code_list, sub)
        if tm not in distinct_trunks:
            distinct_trunks[tm] = sub

    nonempty_trunks = [tm for tm in distinct_trunks if tm != 0]
    # Precompute ordered triples (t1, t2, t3) satisfying P(i)
    p1_triples = []
    for t1 in nonempty_trunks:
        for t2 in nonempty_trunks:
            t12 = t1 & t2
            if t12 == 0:
                continue
            for t3 in nonempty_trunks:
                t13 = t1 & t3
                if t13 != t12:
                    continue
                t23 = t2 & t3
                if t23 != t12:
                    continue
                # Since t12 == t13 == t23, t1 & t2 & t3 == t12 != 0
                p1_triples.append((t1, t2, t3, t12))

    hits = []
    for t1, t2, t3, tS in p1_triples:
        for tau_t in nonempty_trunks:
            # P(ii): S cup tau not in Delta <=> tS & tau_t == 0
            if (tS & tau_t) != 0:
                continue
            # P(iii)^o: sigma_j cup tau in Delta <=> (t_j & tau_t) != 0 for all j
            if (t1 & tau_t) != 0 and (t2 & tau_t) != 0 and (t3 & tau_t) != 0:
                hits.append((
                    distinct_trunks[t1],
                    distinct_trunks[t2],
                    distinct_trunks[t3],
                    distinct_trunks[tau_t],
                ))
    return len(distinct_trunks), len(p1_triples), hits


def find_1d_interval_realization(reduced_words, active_neurons):
    """
    Find an exact 1D open interval realization of reduced_words inside U_tau = (0, M)
    by ordering the reduced words so every neuron's incidence set is a single contiguous
    block (consecutive-ones property). Returns (M, intervals_dict) or None.
    """
    words = sorted(reduced_words, key=lambda s: (len(s), sorted(s)))
    k = len(words)
    if k == 0:
        return None
    if k == 1:
        w0 = words[0]
        ivs = {i: (0, 1) if i in w0 else None for i in active_neurons}
        return (1, ivs)

    # Backtracking DFS to find a linear ordering of words with consecutive-ones property
    used = [False] * k
    order = []

    def dfs():
        if len(order) == k:
            return True
        prev_w = words[order[-1]] if order else None
        # Track neurons that appeared earlier and were already closed
        closed = set()
        seen = set()
        for idx in order:
            w = words[idx]
            for n in seen:
                if n not in w:
                    closed.add(n)
            seen |= w
        for nxt in range(k):
            if used[nxt]:
                continue
            w = words[nxt]
            if w & closed:
                continue
            used[nxt] = True
            order.append(nxt)
            if dfs():
                return True
            order.pop()
            used[nxt] = False
        return False

    if not dfs():
        return None

    # Build open intervals inside (0, 2*k - 1):
    # Wait: if adjacent words share a neuron n, n must cover the boundary point between them.
    # If adjacent words w_{r-1} and w_r have NO shared neuron that forces a boundary collision,
    # wait: in 1D, at boundary point x = r between (r-1, r) and (r, r+1), the active neurons
    # at x = r are precisely w_{r-1} cap w_r!
    # So w_{r-1} cap w_r MUST be in reduced_words!
    # Wait: if w_{r-1} cap w_r is NOT in reduced_words, we need to verify!
    # Let us search ONLY over valid open-interval orderings where w_{r-1} cap w_r in reduced_words!
    return None


def find_valid_1d_open_intervals(reduced_words, active_neurons):
    """
    Exact search for an open interval realization of reduced_words inside (0, M)
    using integer endpoints: word r lives on (r, r+1), and at each interior integer
    point r (1 <= r <= k-1), the active neuron set is w_{r-1} cap w_r, which MUST
    also belong to reduced_words! (Equivalently, we can insert w_{r-1} cap w_r or
    allow a word to occupy multiple intervals? No: a single open interval per neuron
    means the sequence of atoms along (0, M) is alternating open intervals and single
    points, where the point atom between two adjacent intervals is their intersection!)
    """
    wset = set(reduced_words)
    words = sorted(wset, key=lambda s: (len(s), sorted(s)))
    k = len(words)
    if k == 1:
        w0 = words[0]
        ivs = {i: (0, 1) if i in w0 else None for i in active_neurons}
        return (1, ivs)

    # Backtracking over sequences of distinct words of length <= k?
    # Note: a word w can appear ONLY as a point atom (w_{r-1} cap w_r) without needing its own interval!
    # So we choose a sequence of interval words I_0, ..., I_{m-1} (m <= k) such that:
    #   (1) consecutive-ones holds for every neuron across I_0, ..., I_{m-1},
    #   (2) every intersection I_{r-1} cap I_r is in wset,
    #   (3) {I_0, ..., I_{m-1}} union {I_{r-1} cap I_r} == wset!
    # Since k <= 8 on all 23 faces outside {1,2,4,6}, DFS is instantaneous.
    order = []
    used = [False] * k

    def dfs(covered, closed, seen):
        if covered == wset:
            return True
        prev = words[order[-1]] if order else None
        for nxt in range(k):
            if used[nxt]:
                continue
            w = words[nxt]
            if w & closed:
                continue
            new_cov = set(covered)
            new_cov.add(w)
            if prev is not None:
                inter = prev & w
                if inter not in wset:
                    continue
                new_cov.add(inter)
            new_closed = set(closed)
            for n in seen:
                if n not in w:
                    new_closed.add(n)
            new_seen = seen | w
            used[nxt] = True
            order.append(nxt)
            if dfs(new_cov, new_closed, new_seen):
                return True
            order.pop()
            used[nxt] = False
        return False

    if not dfs(set(), set(), set()):
        return None

    seq = [words[idx] for idx in order]
    M = len(seq)
    ivs = {}
    for n in active_neurons:
        pos = [r for r, w in enumerate(seq) if n in w]
        if not pos:
            ivs[n] = None
        else:
            ivs[n] = (pos[0], pos[-1] + 1)
    return (M, ivs)


def verify_1d_open_intervals(M, ivs, expected_words):
    """
    Exact check of all atoms in (0, M) by evaluating at every interior integer
    x = 1, ..., M-1 and every half-integer midpoint x = r + 1/2 (r = 0, ..., M-1).
    """
    atoms = set()
    pts = [Fraction(r, 1) for r in range(1, M)] + [
        Fraction(2 * r + 1, 2) for r in range(M)
    ]
    for x in pts:
        at = frozenset(
            n for n, iv in ivs.items() if iv is not None and iv[0] < x < iv[1]
        )
        atoms.add(at)
    return atoms == expected_words


def exact_atoms_in_2d_polygon(U_halfspaces, V_map):
    """
    Exact rational 2D line-arrangement atom enumerator inside a bounded open convex
    polygon U_tau = {a*x + b*y < c}. Checks EVERY 0D vertex, EVERY 1D edge midpoint,
    and BOTH 2D cells adjacent to every 1D edge using exact Fraction arithmetic.
    """
    all_lines = list(U_halfspaces)
    for hs in V_map.values():
        if hs is not None:
            all_lines.extend(hs)
    canon = {}
    for a, b, c in all_lines:
        g = gcd(gcd(abs(a), abs(b)), abs(c))
        a, b, c = a // g, b // g, c // g
        if a < 0 or (a == 0 and b < 0):
            a, b, c = -a, -b, -c
        canon[(a, b, c)] = True
    lines = list(canon.keys())

    def in_open(hs, x, y):
        if hs is None:
            return False
        for a, b, c in hs:
            if a * x + b * y >= c:
                return False
        return True

    def atom_at(x, y):
        if not in_open(U_halfspaces, x, y):
            return None
        return frozenset(i for i, hs in V_map.items() if in_open(hs, x, y))

    verts = set()
    line_verts = {idx: set() for idx in range(len(lines))}
    for i in range(len(lines)):
        a1, b1, c1 = lines[i]
        for j in range(i + 1, len(lines)):
            a2, b2, c2 = lines[j]
            det = a1 * b2 - a2 * b1
            if det != 0:
                x = Fraction(c1 * b2 - c2 * b1, det)
                y = Fraction(a1 * c2 - a2 * c1, det)
                verts.add((x, y))
                line_verts[i].add((x, y))
                line_verts[j].add((x, y))

    atoms = set()
    for x, y in verts:
        at = atom_at(x, y)
        if at is not None:
            atoms.add(at)

    for idx, (a, b, c) in enumerate(lines):
        pts = sorted(line_verts[idx])
        for p1, p2 in zip(pts, pts[1:]):
            mx = (p1[0] + p2[0]) / 2
            my = (p1[1] + p2[1]) / 2
            at = atom_at(mx, my)
            if at is not None:
                atoms.add(at)
            eps = Fraction(1, 1)
            for ak, bk, ck in lines:
                val = ak * mx + bk * my - ck
                if val != 0:
                    denom = abs(ak * a + bk * b)
                    if denom != 0:
                        bound = abs(val) / (2 * denom)
                        if bound < eps:
                            eps = bound
            for sgn in (-1, 1):
                nx = mx + sgn * eps * a
                ny = my + sgn * eps * b
                at2 = atom_at(nx, ny)
                if at2 is not None:
                    atoms.add(at2)
    return atoms


def build_2d_tau1(opt_bits):
    has3, has5, has6, has26, has46 = opt_bits
    U1 = [(0, 1, 2), (-1, -1, 1), (1, -1, 1)]
    if not has6:
        U1.append((0, -1, 0))
    V2 = [(0, -1, 0), (1, 0, 1)]
    if has3:
        V2.append((-2, 0, 5))
    V4 = [(0, -1, 0), (-1, 0, 1)]
    if has5:
        V4.append((2, 0, 5))
    V3 = [(1, 0, -2)]
    V5 = [(-1, 0, -2)]
    V6 = [
        (-2, 0, 3) if has26 else (-1, 0, 1),
        (2, 0, 3) if has46 else (1, 0, 1),
    ]
    return U1, {2: V2, 3: V3, 4: V4, 5: V5, 6: V6}


def build_2d_tau2(opt_bits):
    has0, has3, has4, has6, has16, has46 = opt_bits
    U2 = [(0, 1, 3 if has0 else 2), (-1, -1, 1), (1, -1, 1)]
    if not has6:
        U2.append((0, -1, 0))
    if not has4:
        U2.append((2, 0, 3) if has46 else (1, 0, 1))
    V1 = [(0, 1, 2), (0, -1, 0), (1, 0, 1)]
    if has3:
        V1.append((-2, 0, 5))
    V4 = [(0, 1, 2), (0, -1, 0), (-1, 0, 1)]
    V3 = [(0, 1, 2), (1, 0, -2)]
    V6 = [
        (0, 1, 2),
        (-2, 0, 3) if has16 else (-1, 0, 1),
        (2, 0, 3) if has46 else (1, 0, 1),
    ]
    return U2, {1: V1, 3: V3, 4: V4, 6: V6}


def build_2d_tau4(opt_bits):
    # Exact image of tau=2 under involution (2 <-> 4, 3 <-> 5)
    U2, V2map = build_2d_tau2(opt_bits)
    perm = {1: 1, 3: 5, 4: 2, 6: 6}
    return U2, {perm[k]: v for k, v in V2map.items()}


def build_2d_tau6(opt_bits):
    has1, has2, has4, has12, has14, has24 = opt_bits
    d1 = (2, 0)
    d2 = (-1, 2)
    d4 = (-1, -2)
    U6 = [(1, 0, 10), (-1, 0, 10), (0, 1, 10), (0, -1, 10)]
    V35 = [(-1, 0, -6), (1, 0, 8), (0, -1, 1), (0, 1, 1)]
    V1 = [
        (d1[0], d1[1], 3 if has1 else 2),
        (d2[0], d2[1], 2),
        (d4[0], d4[1], 2),
        (-d1[0], -d1[1], 2),
        (-d2[0], -d2[1], 3 if has14 else 2),
        (-d4[0], -d4[1], 3 if has12 else 2),
    ]
    V2 = [
        (d1[0], d1[1], 2),
        (d2[0], d2[1], 3 if has2 else 2),
        (d4[0], d4[1], 2),
        (-d1[0], -d1[1], 3 if has24 else 2),
        (-d2[0], -d2[1], 2),
        (-d4[0], -d4[1], 3 if has12 else 2),
    ]
    V4 = [
        (d1[0], d1[1], 2),
        (d2[0], d2[1], 2),
        (d4[0], d4[1], 3 if has4 else 2),
        (-d1[0], -d1[1], 3 if has24 else 2),
        (-d2[0], -d2[1], 3 if has14 else 2),
        (-d4[0], -d4[1], 2),
    ]
    return U6, {1: V1, 2: V2, 3: V35, 4: V4, 5: V35}


def check_cone_lifts(cstar):
    """
    Verify Theorem 2 directly for k = 1 (n=7) and k = 2 (n=8):
      1. Zero nonempty spoke-rim wheels on C^{*(k)}.
      2. Exact link-cone property on all faces omitting some apex a in A_k.
      3. Exact L28 nerve (all 4 facets contain A_k).
    """
    cone_results = []
    for k in (1, 2):
        n = 6 + k
        Ak = frozenset(range(7, 7 + k))
        lifted = {c | Ak for c in cstar} | {frozenset()}
        dt, p1, hits = count_nonempty_spokerim_wheels(n, lifted)
        if len(hits) != 0:
            fail(f"Cone lift k={k} had nonempty spoke-rim wheel hits: {hits}")
        # Check link-cone property for all nonempty faces of Delta(lifted)
        delta_k = set()
        for w in lifted:
            for r in range(len(w) + 1):
                for s in combinations(w, r):
                    delta_k.add(frozenset(s))
        cone_faces = 0
        apex_faces = 0
        for sig in delta_k:
            if not sig:
                continue
            if not Ak.issubset(sig):
                # Must have an apex a in Ak \ sig in Lk(sig)
                a = next(iter(Ak - sig))
                lk = {eta for eta in delta_k if not (eta & sig) and (eta | sig) in delta_k}
                for eta in lk:
                    if (eta | {a}) not in lk:
                        fail(f"Link of {sig} in k={k} is not a cone with apex {a}")
                cone_faces += 1
            else:
                apex_faces += 1
        if Ak not in lifted:
            fail(f"Apex face A_{k} missing from lifted code")
        cone_results.append((k, n, len(lifted), dt, p1, len(hits), cone_faces, apex_faces))
    return cone_results


def run_negative_controls(c24):
    nc_passed = 0
    # NC1: C24 (without 35) MUST have wheel (3, 6, 5, 1) passing P(i)+P(ii)+P(iii)^o
    _, _, hits_c24 = count_nonempty_spokerim_wheels(6, c24)
    if len(hits_c24) > 0:
        nc_passed += 1
    else:
        fail("NC1 failed: C24 should have nonempty spoke-rim wheel candidates")

    # NC2: Corrupted 2D realization on tau=1 (shrinking V6 to |x| < 1/2 leaks forbidden 24)
    U1, Vmap = build_2d_tau1((0, 0, 1, 0, 0))
    Vmap_bad = dict(Vmap)
    Vmap_bad[6] = [(-2, 0, 1), (2, 0, 1)]  # -1/2 < x < 1/2
    got_bad = exact_atoms_in_2d_polygon(U1, Vmap_bad)
    if frozenset({2, 4}) in got_bad:
        nc_passed += 1
    else:
        fail("NC2 failed: corrupted tau=1 V6 should leak forbidden atom 24 (i.e. 124)")

    # NC3: Corrupted 2D hexagon on tau=6 (pushing V1 out on +d1 when 1 is omitted leaks 1)
    U6, V6map = build_2d_tau6((0, 0, 0, 0, 0, 0))
    V6_bad = dict(V6map)
    V6_bad[1] = [(2, 0, 3)] + V6map[1][1:]
    got6_bad = exact_atoms_in_2d_polygon(U6, V6_bad)
    if frozenset({1}) in got6_bad:
        nc_passed += 1
    else:
        fail("NC3 failed: corrupted tau=6 V1 should leak forbidden atom 1 (i.e. 16)")

    return nc_passed


def main():
    facets, delta, c24, cstar, forb, opts = build_base_objects()
    if len(delta) != 28 or len(c24) != 10 or len(cstar) != 11 or len(opts) != 13:
        fail("Base object cardinalities mismatch")
    family_size = 1 << len(opts)
    if family_size != 8192:
        fail("Family size != 8192")

    # 1. Exhaustive nonempty spoke-rim wheel test on C*
    dt6, p1_6, hits6 = count_nonempty_spokerim_wheels(6, cstar)
    if len(hits6) != 0:
        fail(f"C* had nonempty spoke-rim wheel hits: {hits6}")

    # 2. Exhaustive certification of all 286 rim trunks across all 27 nonempty faces
    nonempty_faces = sorted([f for f in delta if f], key=lambda s: (len(s), sorted(s)))
    if len(nonempty_faces) != 27:
        fail("Expected 27 nonempty faces")

    total_trunks = 0
    verified_1d = 0
    verified_2d = 0
    claw_faces = {frozenset({1}), frozenset({2}), frozenset({4}), frozenset({6})}

    # 2A. 23 non-claw faces: 1D open interval realizations
    for tau in nonempty_faces:
        if tau in claw_faces:
            continue
        base_red = {c - tau for c in cstar if tau.issubset(c)}
        opt_red = sorted([c - tau for c in opts if tau.issubset(c)], key=lambda s: (len(s), sorted(s)))
        active = sorted(set(range(1, 7)) - tau)
        for bits in product([0, 1], repeat=len(opt_red)):
            target = set(base_red) | {opt_red[i] for i, b in enumerate(bits) if b}
            res = find_valid_1d_open_intervals(target, active)
            if res is None:
                fail(f"No 1D realization found for tau={fmt_word(tau)}, bits={bits}")
            M, ivs = res
            if not verify_1d_open_intervals(M, ivs, target):
                fail(f"1D interval verification failed for tau={fmt_word(tau)}, bits={bits}")
            verified_1d += 1
            total_trunks += 1

    # 2B. 4 claw faces {1, 2, 4, 6}: 2D open convex polygon realizations
    claw_specs = [
        (
            frozenset({1}),
            {frozenset({2}), frozenset({4}), frozenset({2, 3}), frozenset({4, 5}), frozenset({2, 4, 6})},
            [frozenset({3}), frozenset({5}), frozenset({6}), frozenset({2, 6}), frozenset({4, 6})],
            build_2d_tau1,
        ),
        (
            frozenset({2}),
            {frozenset({1}), frozenset({1, 3}), frozenset({1, 4, 6})},
            [frozenset(), frozenset({3}), frozenset({4}), frozenset({6}), frozenset({1, 6}), frozenset({4, 6})],
            build_2d_tau2,
        ),
        (
            frozenset({4}),
            {frozenset({1}), frozenset({1, 5}), frozenset({1, 2, 6})},
            [frozenset(), frozenset({5}), frozenset({2}), frozenset({6}), frozenset({1, 6}), frozenset({2, 6})],
            build_2d_tau4,
        ),
        (
            frozenset({6}),
            {frozenset(), frozenset({3, 5}), frozenset({1, 2, 4})},
            [frozenset({1}), frozenset({2}), frozenset({4}), frozenset({1, 2}), frozenset({1, 4}), frozenset({2, 4})],
            build_2d_tau6,
        ),
    ]
    for tau, base_red, opt_red, builder in claw_specs:
        # Cross-check base_red and opt_red against C* and OPTS
        exp_base = {c - tau for c in cstar if tau.issubset(c)}
        exp_opt = {c - tau for c in opts if tau.issubset(c)}
        if base_red != exp_base or set(opt_red) != exp_opt:
            fail(f"Claw spec mismatch on tau={fmt_word(tau)}")
        for bits in product([0, 1], repeat=len(opt_red)):
            target = set(base_red) | {opt_red[i] for i, b in enumerate(bits) if b}
            U_hs, V_map = builder(bits)
            got = exact_atoms_in_2d_polygon(U_hs, V_map)
            if got != target:
                fail(f"2D polygon verification failed on tau={fmt_word(tau)}, bits={bits}: got={got}, target={target}")
            verified_2d += 1
            total_trunks += 1

    if total_trunks != 286 or verified_1d != 62 or verified_2d != 224:
        fail(f"Unexpected trunk totals: total={total_trunks}, 1d={verified_1d}, 2d={verified_2d}")

    # 3. Direct verification of k-fold cone lifts for k=1 (n=7) and k=2 (n=8)
    cone_results = check_cone_lifts(cstar)

    # 4. Negative controls
    nc_passed = run_negative_controls(c24)
    if nc_passed != 3:
        fail(f"Expected 3 negative controls, got {nc_passed}")

    print("=== L24 TRUNK AND CONE VERIFICATION ===")
    print(f"delta_faces={len(delta)} c24={len(c24)} cstar={len(cstar)} optional_words={len(opts)} family_size={family_size}")
    print(f"cstar_nonempty_spokerim_wheels: distinct_trunks={dt6} p1_triples={p1_6} hits={len(hits6)}")
    print(f"rim_trunks_certified={total_trunks}/286 (1d_nonclaw={verified_1d}/62, 2d_claw_polygons={verified_2d}/224)")
    for k, n, sz, dt, p1, hits, cf, af in cone_results:
        print(f"cone_lift_k{k}_n{n}: words={sz} distinct_trunks={dt} p1_triples={p1} wheel_hits={hits} cone_link_faces={cf} apex_faces={af}")
    print(f"negctrl={nc_passed}/3")
    print("L24_TRUNK_REPLAY_PASS")


if __name__ == "__main__":
    main()

"""
Exact unlabeled-graph isomorphism census and pendant-tail swap uniqueness
for extremal graphs at (n_min(c), e_min(c)) with c in {4, 5, 6}:
  - c = 6, (n, e) = (10, 10): 3 marked (G, A) -> 3 unlabeled G (all rigid)
  - c = 5, (n, e) = (11, 11): 2 marked (G, A) -> 2 unlabeled G (all rigid)
  - c = 4, (n, e) = (12, 13): 30 marked (G, A) -> 29 unlabeled G (unique swap graph G*_{12,13})
(SELF-24763403-H118)
Pure integer arithmetic; no assertion statements and zero float calls.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations
import sys


def f_c(c, d):
    return d * (d - 1) * (c - d)


def is_connected(n, adj):
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def canonical_bipartite(nR, sets):
    best = None
    for perm in permutations(range(nR)):
        mapped = tuple(sorted(tuple(sorted(perm[x] for x in s)) for s in sets))
        if best is None or mapped < best:
            best = mapped
    return best


def canonical_rooted(nR, sets, root):
    best = None
    for perm in permutations(range(nR)):
        mapped = tuple(sorted(tuple(sorted(perm[x] for x in s)) for s in sets))
        cand = (mapped, perm[root])
        if best is None or cand < best:
            best = cand
    return best


def wl_color(n, adj, rounds=5):
    col = [len(adj[v]) for v in range(n)]
    for _ in range(rounds):
        sigs = [(col[v], tuple(sorted(col[u] for u in adj[v]))) for v in range(n)]
        uniq = {s: i for i, s in enumerate(sorted(set(sigs)))}
        new_col = [uniq[s] for s in sigs]
        if new_col == col:
            break
        col = new_col
    return col


def find_iso(n, adj1, adj2):
    c1, c2 = wl_color(n, adj1), wl_color(n, adj2)
    if sorted(c1) != sorted(c2):
        return None
    g1, g2 = defaultdict(list), defaultdict(list)
    for v in range(n):
        g1[c1[v]].append(v)
        g2[c2[v]].append(v)
    if sorted((k, len(v)) for k, v in g1.items()) != sorted((k, len(v)) for k, v in g2.items()):
        return None
    classes = sorted(g1.keys(), key=lambda k: len(g1[k]))
    mp = {}
    used = set()

    def bt(ci, vi):
        if ci == len(classes):
            return dict(mp)
        k = classes[ci]
        if vi == len(g1[k]):
            return bt(ci + 1, 0)
        u = g1[k][vi]
        for w in g2[k]:
            if w in used:
                continue
            if all(mp[x] in adj2[w] for x in adj1[u] if x in mp):
                mp[u] = w
                used.add(w)
                res = bt(ci, vi + 1)
                if res is not None:
                    return res
                del mp[u]
                used.remove(w)
        return None

    return bt(0, 0)


def count_aut(n, adj):
    c = wl_color(n, adj)
    g = defaultdict(list)
    for v in range(n):
        g[c[v]].append(v)
    classes = sorted(g.keys(), key=lambda k: len(g[k]))
    mp = {}
    used = set()
    cnt = [0]

    def bt(ci, vi):
        if ci == len(classes):
            cnt[0] += 1
            return
        k = classes[ci]
        if vi == len(g[k]):
            bt(ci + 1, 0)
            return
        u = g[k][vi]
        for w in g[k]:
            if w in used:
                continue
            if all(mp[x] in adj[w] for x in adj[u] if x in mp):
                mp[u] = w
                used.add(w)
                bt(ci, vi + 1)
                del mp[u]
                used.remove(w)

    bt(0, 0)
    return cnt[0]


def verify_iso_map(n, adj1, adj2, phi):
    if set(phi.keys()) != set(range(n)) or set(phi.values()) != set(range(n)):
        return False
    for u in range(n):
        for v in range(u + 1, n):
            if (v in adj1[u]) != (phi[v] in adj2[phi[u]]):
                return False
    return True


def unlabeled_census(c, n, e):
    s_plus = e - 2
    rhs = c * (c + 1)
    valid_D = []
    for m in range(1, n - 3):
        for D in combinations_with_replacement(range(2, c), m):
            if sum(D) != s_plus or sum(f_c(c, d) for d in D) <= rhs:
                continue
            b = n - 2 - m
            if b < max(D) or sum(d * (d - 1) // 2 for d in D) > b * (b - 1) // 2:
                continue
            valid_D.append((D, b))

    marked = []
    for D, b in valid_D:
        m = len(D)
        D_desc = sorted(D, reverse=True)
        first = tuple(range(D_desc[0]))
        first_pairs = {(x, y) for x in first for y in first if x < y}
        base_seen = set()

        def backtrack(idx, chosen, used_pairs):
            if idx == m:
                cov = set()
                for s in chosen:
                    cov.update(s)
                if len(cov) != b:
                    return
                adj = [set() for _ in range(m + b)]
                for i, s in enumerate(chosen):
                    for r in s:
                        adj[i].add(m + r)
                        adj[m + r].add(i)
                if is_connected(m + b, adj):
                    base_seen.add(canonical_bipartite(b, chosen))
                return
            d = D_desc[idx]
            prev = chosen[-1] if idx > 0 and D_desc[idx] == D_desc[idx - 1] else None
            for cand in combinations(range(b), d):
                if prev is not None and cand <= prev:
                    continue
                ps = [(cand[i], cand[j]) for i in range(d) for j in range(i + 1, d)]
                if any(p in used_pairs for p in ps):
                    continue
                backtrack(idx + 1, chosen + [cand], used_pairs | set(ps))

        backtrack(1, [first], first_pairs)
        rooted_seen = set()
        for csets in sorted(base_seen):
            for z in range(b):
                rc = canonical_rooted(b, csets, z)
                if rc not in rooted_seen:
                    rooted_seen.add(rc)
                    adj = [set() for _ in range(n)]
                    for i, s in enumerate(csets):
                        for r in s:
                            adj[i].add(m + r)
                            adj[m + r].add(i)
                    adj[m + b].add(m + b + 1)
                    adj[m + b + 1].add(m + b)
                    adj[m + b].add(m + z)
                    adj[m + z].add(m + b)
                    deg_seq = tuple(sorted(len(adj[v]) for v in range(n)))
                    A_set = set(range(m)) | {m + b, m + b + 1}
                    marked.append((D, b, deg_seq, adj, A_set))

    classes = []
    collisions = []
    for D, b, deg_seq, adj, A_set in marked:
        matched = False
        for cls in classes:
            if cls[1] == deg_seq:
                phi = find_iso(n, cls[0], adj)
                if phi is not None:
                    collisions.append((cls[0], cls[3], adj, A_set, phi, deg_seq))
                    cls[2].append((D, b))
                    matched = True
                    break
        if not matched:
            classes.append([adj, deg_seq, [(D, b)], A_set])

    multi_D = sum(1 for cls in classes if len({d for d, _ in cls[2]}) > 1)
    aut_dist = defaultdict(int)
    for cls in classes:
        aut_dist[count_aut(n, cls[0])] += 1
    return len(marked), len(classes), multi_D, dict(sorted(aut_dist.items())), collisions


def main():
    checks = 0
    errors = []

    def expect(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            errors.append(msg)

    expected = {
        6: (10, 10, 3, 3),
        5: (11, 11, 2, 2),
        4: (12, 13, 30, 29),
    }

    print("SELF-24763403-H118 UNLABELED CENSUS SUMMARY")
    for c in [6, 5, 4]:
        n, e, exp_m, exp_u = expected[c]
        nm, nu, multi_D, aut_dist, cols = unlabeled_census(c, n, e)
        expect(nm == exp_m, f"marked_c{c}")
        expect(nu == exp_u, f"unlabeled_c{c}")
        expect(multi_D == 0, f"multi_D_c{c}")
        print(f"c={c} (n={n}, e={e}): marked={nm}, unlabeled={nu}, multi_D={multi_D}, aut_dist={aut_dist}")
        if c == 4:
            expect(len(cols) == 1, "single_collision_c4")
            adj1, A1, adj2, A2, phi, deg_seq = cols[0]
            expect(verify_iso_map(n, adj1, adj2, phi), "verify_phi_iso")
            expect(deg_seq == (1, 1, 2, 2, 2, 2, 2, 2, 2, 3, 3, 4), "gstar_deg_seq")
            expect({phi[v] for v in A1} != A2, "phi_breaks_A")
            # Confirm pendant path attached to unique deg-4 vertex flips side
            deg4_1 = [v for v in range(n) if len(adj1[v]) == 4][0]
            deg4_2 = [v for v in range(n) if len(adj2[v]) == 4][0]
            deg2_n_1 = [x for x in adj1[deg4_1] if len(adj1[x]) == 2 and any(len(adj1[y]) == 1 for y in adj1[x])]
            deg2_n_2 = [x for x in adj2[deg4_2] if len(adj2[x]) == 2 and any(len(adj2[y]) == 1 for y in adj2[x])]
            expect(len(deg2_n_1) == 1 and len(deg2_n_2) == 1, "unique_deg4_tail")
            leaf_1 = [y for y in adj1[deg2_n_1[0]] if len(adj1[y]) == 1][0]
            leaf_2 = [y for y in adj2[deg2_n_2[0]] if len(adj2[y]) == 1][0]
            in_A_1 = leaf_1 in A1
            in_A_2 = leaf_2 in A2
            expect(in_A_1 != in_A_2, "deg4_leaf_swaps_side")
            print(f"  G*_{{12,13}} deg4_leaf in A? marking1={in_A_1} (leaf={leaf_1}), marking2={in_A_2} (leaf={leaf_2})")
            print(f"  explicit iso phi={phi}")

    print(f"checks={checks} errors={len(errors)}")
    if errors:
        print("ERRORS:", errors)
        sys.exit(1)
    print("STATUS=PASS")


if __name__ == "__main__":
    main()

import sys
from itertools import combinations


def matchings(n, labels):
    """Per-organization matched counts over all matchings of a clique."""
    edges = list(combinations(range(n), 2))
    out = set()
    for mask in range(1 << len(edges)):
        used = 0
        counts = [0, 0, 0]
        ok = True
        for b, (i, j) in enumerate(edges):
            if not (mask >> b) & 1:
                continue
            if (used >> i) & 1 or (used >> j) & 1:
                ok = False
                break
            used |= (1 << i) | (1 << j)
            counts[labels[i]] += 1
            counts[labels[j]] += 1
        if ok:
            out.add(tuple(counts))
    return out


def clique_labels(comp):
    out = []
    for org, c in enumerate(comp):
        out += [org] * c
    return out


def family(a):
    return ([(1, 1, 1)] * (2 * a) + [(2, 2, 1)] * a
            + [(1, 2, 2)] * a + [(2, 1, 2)] * a)


def pair_frontier(cliques, p, q):
    """Attainable matched counts for organizations p and q."""
    steps = {(0, 0)}
    for comp in cliques:
        labels = clique_labels(comp)
        sub = [v for v in range(len(labels)) if labels[v] in (p, q)]
        rel = [0 if labels[v] == p else 1 for v in sub]
        local = {(m[0], m[1]) for m in matchings(len(sub), rel)}
        steps = {(x + dx, y + dy) for x, y in steps for dx, dy in local}
    return steps


def triple_sets(cliques):
    steps = {(0, 0, 0)}
    for comp in cliques:
        labels = clique_labels(comp)
        local = matchings(len(labels), labels)
        steps = {(x + dx, y + dy, z + dz)
                 for x, y, z in steps for dx, dy, dz in local}
    return steps


def stable_witness(a, d, reach, frontiers):
    """Return an outcome passing the singleton and pair tests, or None."""
    tot = 7 * a
    for m0, m1, m2 in reach:
        base = [tot - m0, tot - m1, tot - m2]
        for k0 in range(min(d, base[0]) + 1):
            for k1 in range(min(d - k0, base[1]) + 1):
                k2 = d - k0 - k1
                if k2 > base[2]:
                    continue
                u = [base[0] - k0, base[1] - k1, base[2] - k2]
                if any(x > 3 * a for x in u):
                    continue
                m = [tot - x for x in u]
                for p, q in ((0, 1), (0, 2), (1, 2)):
                    if any(ap > m[p] and aq > m[q]
                           for ap, aq in frontiers[(p, q)]):
                        break
                else:
                    return {"u": u, "m": m}
    return None


def main():
    max_a = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for a in range(1, max_a + 1):
        cliques = family(a)
        frontiers = {pq: pair_frontier(cliques, *pq)
                     for pq in ((0, 1), (0, 2), (1, 2))}
        reach = triple_sets(cliques)
        for d in range(2 * a):
            witness = stable_witness(a, d, reach, frontiers)
            verdict = "NONEMPTY" if witness else "EMPTY"
            print(f"a={a} d={d}: {verdict}", witness or "")


if __name__ == "__main__":
    main()

"""Exhaustive, solver-free core-emptiness check for the OIKOS_KIDNEY_CORE family H_a.

Second path next to verification/verify_2_21_milp.py (scipy MILP). No solver is trusted
here: each clique has at most 5 vertices, so achievable (matched_0, matched_1, matched_2)
triples are enumerated by brute force over all matchings of the clique, and the family is
composed by an exact DP over the 5a cliques. Blocking conditions are then tested exactly.

Model (exactly as written in verification/oikos_hand_proof.md; NOT the arXiv notation):
  * |V^i| = 7a for i = 0,1,2; cliques are disjoint, edges only inside a clique.
  * a d-supplement = at most d extra donors, each absorbing one unmatched vertex of any
    organization, so u can be reduced componentwise by a total of at most d.
  * a single organization blocks iff u_i > 3a (alone it matches 4a of its 7a vertices).
  * the pair {i,j} blocks iff some exactly achievable (m_i', m_j') in H_a[V^i u V^j]
    strictly dominates (m_i, m_j) in both coordinates.
Because more donors only shrink u and enlarge m, the configurations using exactly d
donors are the most stable ones; fewer donors are at least as blocked, so testing d
donors settles every exchange with <= d donors.

Usage: python3 verify_core_exhaustive.py [max_a]
"""

import sys
from itertools import combinations


def matchings(n, labels):
    """Per-org matched-count triples over all matchings of the complete graph on n verts."""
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
    """Exactly achievable (matched_p, matched_q) inside H_a[V^p u V^q]."""
    steps = {(0, 0)}
    for comp in cliques:
        labels = clique_labels(comp)
        sub = [v for v in range(len(labels)) if labels[v] in (p, q)]
        rel = [0 if labels[v] == p else 1 for v in sub]
        local = {(m[0], m[1]) for m in matchings(len(sub), rel)}
        steps = {(a0 + d0, a1 + d1) for (a0, a1) in steps for (d0, d1) in local}
    return steps


def triple_sets(cliques):
    steps = {(0, 0, 0)}
    for comp in cliques:
        labels = clique_labels(comp)
        local = matchings(len(labels), labels)
        steps = {(a0 + d0, a1 + d1, a2 + d2)
                 for (a0, a1, a2) in steps for (d0, d1, d2) in local}
    return steps


def stable_witness(a, d, reach, frontiers):
    """Return the first d-supplemented matching that no coalition can block, else None."""
    tot = 7 * a
    for (m0, m1, m2) in reach:
        base = [tot - m0, tot - m1, tot - m2]
        # exactly d donors: the most stable configuration at this budget
        for k0 in range(0, min(d, base[0]) + 1):
            for k1 in range(0, min(d - k0, base[1]) + 1):
                k2 = d - k0 - k1
                if k2 > base[2]:
                    continue
                u = [base[0] - k0, base[1] - k1, base[2] - k2]
                if any(x > 3 * a for x in u):
                    continue
                m = [tot - x for x in u]
                for (p, q) in ((0, 1), (0, 2), (1, 2)):
                    if any(ap > m[p] and aq > m[q] for (ap, aq) in frontiers[(p, q)]):
                        break
                else:
                    return {"u": u, "m": m}
    return None


def main():
    max_a = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    print(f"# exhaustive core check, family H_a, a=1..{max_a}")
    for a in range(1, max_a + 1):
        cliques = family(a)
        frontiers = {pq: pair_frontier(cliques, *pq) for pq in ((0, 1), (0, 2), (1, 2))}
        reach = triple_sets(cliques)
        verdicts = []
        for d in range(0, 2 * a):
            w = stable_witness(a, d, reach, frontiers)
            verdicts.append(f"d={d}:{'NONEMPTY' if w else 'EMPTY'}"
                            + (f"(u={w['u']})" if w else ""))
        print(f"a={a} |V^i|={7*a} |V|={21*a} reachable={len(reach)} "
              + " ".join(verdicts))
        w = stable_witness(a, 2 * a - 1, reach, frontiers)
        print(f"  d={2*a-1}: {'NONEMPTY' if w else 'EMPTY'}"
              + (f" u={w['u']} m={w['m']}" if w else ""))


if __name__ == "__main__":
    main()

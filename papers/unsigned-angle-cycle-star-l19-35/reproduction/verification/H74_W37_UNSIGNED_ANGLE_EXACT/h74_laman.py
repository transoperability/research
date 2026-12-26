"""H74 apply W37 to every Laman graph n=4..6 at point p_all (exact), plus exact Jacobian rank of K4-e disconnected 4-sets."""
import itertools, json, random
from fractions import Fraction as F
from w37_angle import Frame, check_witness, nullspace

P_ALL = [(0, 0), (11, 3), (29, 17), (7, 43), (53, 19), (41, 61), (83, 29)]  # techne_angle_rigidity.py:159

def canon(n, edges):
    best = None
    for perm in itertools.permutations(range(n)):
        b = tuple(sorted(tuple(sorted((perm[u], perm[v]))) for u, v in edges))
        if best is None or b < best:
            best = b
    return best

def laman(maxn):
    G = {3: {canon(3, [(0, 1), (0, 2), (1, 2)]): ((0, 1), (0, 2), (1, 2))}}
    for n in range(4, maxn + 1):
        cur, w = {}, n - 1
        for edges in G[n - 1].values():
            es = set(edges)
            cands = [es | {(u, w), (v, w)} for u, v in itertools.combinations(range(w), 2)]
            cands += [(es - {(u, v)}) | {(u, w), (v, w), (x, w)} for (u, v) in edges for x in range(w) if x not in (u, v)]
            for ne in cands:
                c = canon(n, ne)
                cur.setdefault(c, tuple(sorted(ne)))
        G[n] = cur
    return G

def all_angles(n, edges):
    nb = {v: sorted({b for a, b in edges if a == v} | {a for a, b in edges if b == v}) for v in range(n)}
    return [(i, j, k) for j in range(n) for i, k in itertools.combinations(nb[j], 2)]

def jac_rank(n, P, T):
    P = [(F(x), F(y)) for x, y in P]
    rows = []
    for i, j, k in T:
        r = [F(0)] * (2 * n)
        for a, s in ((k, 1), (i, -1)):
            ax, ay = P[a][0] - P[j][0], P[a][1] - P[j][1]
            d = ax * ax + ay * ay
            # dphi = (ax*day - ay*dax)/d, da = dp_a - dp_j
            r[2 * a] += s * (-ay / d); r[2 * a + 1] += s * (ax / d)
            r[2 * j] -= s * (-ay / d); r[2 * j + 1] -= s * (ax / d)
        rows.append(r)
    return 2 * n - len(nullspace(rows, 2 * n))

def find_tree_gar(n, edges, P, tries, rnd):
    fr = Frame(n, edges, P)
    TG = all_angles(n, edges)
    seen, stats = set(), {"tried": 0, "GAR": 0, "NOT_GAR": 0, "UNDECIDED": 0}
    first = None
    for _ in range(tries):
        order = TG[:]; rnd.shuffle(order)
        # random Kruskal on angle-index graph -> spanning tree (2n-4 angles)
        comp = list(range(len(edges)))
        def find(x):
            while comp[x] != x:
                comp[x] = comp[comp[x]]; x = comp[x]
            return x
        T = []
        for t in order:
            e, f = fr.eid[(t[0], t[1])][0], fr.eid[(t[1], t[2])][0]
            a, b = find(e), find(f)
            if a != b:
                comp[a] = b; T.append(t)
        T = tuple(sorted(T))
        if T in seen:
            continue
        seen.add(T)
        assert len(T) == 2 * n - 4
        r = fr.gar(list(T))
        stats["tried"] += 1; stats[r["verdict"]] += 1
        if r["verdict"] == "NOT_GAR" and "witness" in r:
            assert check_witness(n, edges, T, P, r["witness"]["q"])
        if r["verdict"] == "GAR" and first is None:
            first = {"T": T, "rank": jac_rank(n, P, T), "patterns": r["patterns"], "similar_solutions": r["similar_solutions"]}
    return first, stats

if __name__ == "__main__":
    rnd = random.Random(20261209)
    G = laman(6)
    out = {}
    for n in (4, 5, 6):
        P = P_ALL[:n]
        for gi, edges in enumerate(G[n].values()):
            first, st = find_tree_gar(n, list(edges), P, 60, rnd)
            out[f"n{n}_g{gi}"] = {"edges": edges, "gar_tree_set": first, "stats": st}
            print(n, gi, "GAR set:", first["T"] if first else None, "rank", first["rank"] if first else "-", st, flush=True)
    # K4-e disconnected 4-sets: exact Jacobian rank at 50 rational configs
    E = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)]
    TG = all_angles(4, E)
    maxrank = 0
    for _ in range(50):
        P = [(0, 0), (1, 0), (F(rnd.randint(-100, 100), 20), F(rnd.randint(1, 100), 20)), (F(rnd.randint(-100, 100), 20), F(rnd.randint(-100, 100), 20))]
        fr = Frame(4, E, P)
        for T in itertools.combinations(TG, 4):
            if fr.angle_tree(list(T)) is None:
                maxrank = max(maxrank, jac_rank(4, P, T))
    print("K4-e disconnected 4-sets: max exact Jacobian rank over 50 configs =", maxrank, "(4 needed for IAR)")
    out["k4e_disconnected_max_rank"] = maxrank
    print("Laman counts", {n: len(G[n]) for n in G})
    json.dump(out, open("out_h74_laman.json", "w"), indent=1, default=str)

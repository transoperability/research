"""H74 apply W37 to K4-e: all 70 four-angle sets, exact, over random rational configurations."""
import itertools, json, random, sys
from fractions import Fraction as F
from w37_angle import Frame, check_witness
from h74_laman import jac_rank

E = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)]
TG = [(1, 0, 2), (1, 0, 3), (2, 0, 3), (0, 1, 2), (0, 1, 3), (2, 1, 3), (0, 2, 1), (0, 3, 1)]
OMEGA4 = [[(1, 0, 2), (0, 1, 2), (a, 0, 3), (b, 1, 3)] for a in (1, 2) for b in (0, 2)]
key = lambda T: tuple(sorted(T))

def collinear(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) == 0

def run(N, seed):
    rnd = random.Random(seed)
    stats = dict(configs=0, has4=0, has4_omega_shape=0, need5=0, has5_when_no4=0, none5=0, undecided=0)
    frac4 = []
    examples = []
    while stats["configs"] < N:
        p2 = (F(rnd.randint(-100, 100), 20), F(rnd.randint(1, 100), 20))
        p3 = (F(rnd.randint(-100, 100), 20), F(rnd.randint(-100, 100), 20))
        P = [(F(0), F(0)), (F(1), F(0)), p2, p3]
        if len(set(P)) < 4 or any(collinear(*c) for c in itertools.combinations(P, 3)):
            continue
        stats["configs"] += 1
        fr = Frame(4, E, P)
        res4 = {}
        for T in itertools.combinations(TG, 4):
            r = fr.gar(list(T))
            res4[key(T)] = r["verdict"]
            if r["verdict"] == "NOT_GAR" and "witness" in r:
                assert check_witness(4, E, T, P, r["witness"]["q"])
            if r["verdict"] == "UNDECIDED":
                stats["undecided"] += 1
        tree = [k for k, v in res4.items() if v != "OUT_OF_SCOPE"]
        good = [k for k, v in res4.items() if v == "GAR" and jac_rank(4, P, k) == 4]
        stats["gar_but_rank_lt4"] = stats.get("gar_but_rank_lt4", 0) + sum(1 for k, v in res4.items() if v == "GAR" and jac_rank(4, P, k) < 4)
        frac4.append(len(good) / len(tree))
        if good:
            stats["has4"] += 1
        if any(key(T) in good for T in OMEGA4):
            stats["has4_omega_shape"] += 1
        if not good:
            stats["need5"] += 1
            g5 = [T for T in itertools.combinations(TG, 5) if fr.gar(list(T))["verdict"] == "GAR" and jac_rank(4, P, T) == 4]
            if g5:
                stats["has5_when_no4"] += 1
            else:
                stats["none5"] += 1
            if len(examples) < 5:
                examples.append({"p": [[str(x), str(y)] for x, y in P], "gar5_count": len(g5), "gar5_first": g5[0] if g5 else None})
    stats["tree4_sets_per_config"] = len(tree)
    stats["mean_frac_tree4_GAR"] = sum(frac4) / len(frac4)
    return stats, examples

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    st, ex = run(N, 20261209)
    print(json.dumps(st, indent=1))
    json.dump({"stats": st, "need5_examples": ex}, open("out_h74_k4e.json", "w"), indent=1, default=str)

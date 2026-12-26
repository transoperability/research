"""For the K4-e configs (same seed as h74_k4e 1000) with no GAR connected 4-set: exact Jacobian rank of every disconnected 4-set."""
import itertools, random, json
from fractions import Fraction as F
from w37_angle import Frame
from h74_k4e import E, TG, collinear
from h74_laman import jac_rank
rnd = random.Random(20261209); cfg = 0; need5 = []; maxr = 0
while cfg < 1000:
    p2 = (F(rnd.randint(-100, 100), 20), F(rnd.randint(1, 100), 20))
    p3 = (F(rnd.randint(-100, 100), 20), F(rnd.randint(-100, 100), 20))
    P = [(F(0), F(0)), (F(1), F(0)), p2, p3]
    if len(set(P)) < 4 or any(collinear(*c) for c in itertools.combinations(P, 3)): continue
    cfg += 1
    fr = Frame(4, E, P)
    T4 = list(itertools.combinations(TG, 4))
    if any(fr.angle_tree(list(T)) is not None and fr.gar(list(T))["verdict"] == "GAR" for T in T4): continue
    r = max(jac_rank(4, P, T) for T in T4 if fr.angle_tree(list(T)) is None)
    maxr = max(maxr, r); need5.append([[str(x), str(y)] for x, y in P])
print("need5 configs", len(need5), "max rank of disconnected 4-sets there", maxr)
json.dump(need5, open("out_h74_need5_configs.json", "w"), indent=1)

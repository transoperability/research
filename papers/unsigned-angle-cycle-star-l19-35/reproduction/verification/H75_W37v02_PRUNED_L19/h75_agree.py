"""P1: v0.2 (pruned) vs v0.1 (all patterns) verdicts on Laman n=4..6 at p_all, random tree and tree+1 angle sets."""
import random, itertools
from w37_prune import Pruned
from h74_laman import laman, all_angles, P_ALL
rnd = random.Random(75); G = laman(6); agree = dis = 0; cnt = {}
for n in (4, 5, 6):
    for edges in G[n].values():
        edges = list(edges); P = P_ALL[:n]; fr = Pruned(n, edges, P); TG = all_angles(n, edges)
        for _ in range(25):
            sz = 2 * n - 4 + rnd.choice([0, 0, 1, 2])
            T = rnd.sample(TG, min(sz, len(TG)))
            a = fr.gar(T)["verdict"]; b = fr.gar_pruned(T)["verdict"]
            if a == "OUT_OF_SCOPE" and b == "OUT_OF_SCOPE": continue
            cnt[a] = cnt.get(a, 0) + 1
            if a == b: agree += 1
            else: dis += 1; print("DISAGREE", n, edges, T, a, b)
print("agree", agree, "disagree", dis, cnt)

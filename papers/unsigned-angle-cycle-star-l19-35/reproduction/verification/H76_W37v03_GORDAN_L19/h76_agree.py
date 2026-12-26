import random, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "H75_W37v02_PRUNED_L19"))
import w37_prune
base = w37_prune.prune_reason
from w37_gordan import Gordan, prune_reason, STATS
from h74_laman import laman, all_angles, P_ALL
rnd = random.Random(75); G = laman(6); agree = dis = 0; nodes = [0, 0]
for n in (4, 5, 6):
    for edges in G[n].values():
        edges = list(edges); P = P_ALL[:n]; fr = Gordan(n, edges, P); TG = all_angles(n, edges)
        for _ in range(25):
            sz = 2 * n - 4 + rnd.choice([0, 0, 1, 2]); T = rnd.sample(TG, min(sz, len(TG)))
            w37_prune.prune_reason = base; a = fr.gar_pruned(T)
            w37_prune.prune_reason = prune_reason; b = fr.gar_pruned(T)
            if a["verdict"] == "OUT_OF_SCOPE": continue
            nodes[0] += a["stats"]["nodes"]; nodes[1] += b["stats"]["nodes"]
            if a["verdict"] == b["verdict"]: agree += 1
            else: dis += 1; print("DISAGREE", n, T, a["verdict"], b["verdict"])
print("agree", agree, "disagree", dis, "nodes v0.2 / v0.3", nodes, STATS)

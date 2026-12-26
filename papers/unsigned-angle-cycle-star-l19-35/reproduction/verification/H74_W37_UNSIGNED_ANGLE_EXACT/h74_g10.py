import random, json, itertools
from h74_laman import laman, find_tree_gar, P_ALL, all_angles
from w37_angle import Frame
G = laman(6); edges = list(list(G[6].values())[10])
print("g10 edges", edges, "deg", [sum(v in e for e in edges) for v in range(6)])
first, st = find_tree_gar(6, edges, P_ALL[:6], 4000, random.Random(7))
print("random trees:", st, first)
# exhaustive: every 8-subset of T_G whose angle graph is a spanning tree
fr = Frame(6, edges, P_ALL[:6]); TG = all_angles(6, edges)
cnt = {"tree": 0, "GAR": 0}
for T in itertools.combinations(TG, 8):
    if fr.angle_tree(list(T)) is None: continue
    cnt["tree"] += 1
    if fr.gar(list(T))["verdict"] == "GAR":
        cnt["GAR"] += 1; print("GAR", T); break
print("exhaustive", len(TG), cnt)

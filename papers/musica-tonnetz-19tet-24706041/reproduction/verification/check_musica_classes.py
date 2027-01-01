#!/usr/bin/env python3
"""Verify that all 126 cyclic 19_3 (0,a,b) base pairs partition into exactly 3 graph-isomorphism classes."""
import networkx as nx

configs = []
for a in range(1, 19):
    for b in range(a + 1, 19):
        diffs = sorted({min(a, 19 - a), min(b, 19 - b), min((b - a) % 19, 19 - (b - a) % 19)})
        if len(diffs) == 3 and (diffs[0] + diffs[1] == diffs[2] or sum(diffs) == 19):
            G = nx.Graph()
            G.add_nodes_from(range(38))
            for r in range(19):
                for s in (0, a, b):
                    G.add_edge(r, 19 + (r + s) % 19)
            configs.append(G)

classes = []
for G in configs:
    for c_G, cnt in classes:
        if nx.is_isomorphic(G, c_G):
            cnt[0] += 1
            break
    else:
        classes.append((G, [1]))

sizes = sorted(c[1][0] for c in classes)
assert len(configs) == 126 and sizes == [18, 54, 54], f"Unexpected partition: {len(configs)}, {sizes}"
print("MUSICA_CLASSES_OK total=126 classes=3 sizes=[18, 54, 54]")

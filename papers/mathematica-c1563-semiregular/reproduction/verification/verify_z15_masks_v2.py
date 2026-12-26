#!/usr/bin/env python3
"""Independent pure-stdlib verifier for Z_15 cyclic orbit-mask table."""
import json
import os
from itertools import combinations, combinations_with_replacement

def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)

here = os.path.dirname(os.path.abspath(__file__))
wpath = os.path.join(os.path.dirname(here), "witnesses", "z15_cyclic_masks.json")
with open(wpath, "r", encoding="utf-8") as f:
    w = json.load(f)

triples = sorted(combinations(range(15), 3))
orbit_id = {}
orbits = []
for t in triples:
    if t in orbit_id:
        continue
    orb = sorted({tuple(sorted((x + s) % 15 for x in t)) for s in range(15)})
    oid = len(orbits)
    for x in orb:
        orbit_id[x] = oid
    orbits.append(orb)

require(len(orbits) == w["n_orbits"] == 31, "orbit count mismatch")
require([list(o[0]) for o in orbits] == w["orbit_representatives"], "rep mismatch")
bases = [(0, *tail) for tail in combinations(range(1, 15), 5)]
masks = sorted({sum(1 << orbit_id[tr] for tr in combinations(b, 3)) for b in bases})
masks_set = sorted(set(masks))
masks = masks_set
# recompute set cleanly
masks = sorted(set(
    eval_mask for b in bases for eval_mask in [
        __import__("functools").reduce(lambda a, x: a | x, (1 << orbit_id[tr] for tr in combinations(b, 3)), 0)
    ]
))
require(len(bases) == w["n_canonical_bases"] == 2002, "bases mismatch")
require(masks == w["masks"] and len(masks) == 335, "mask table mismatch")
full = (1 << 31) - 1
tested = cov = 0
for a, b in combinations_with_replacement(masks, 2):
    tested += 1
    if (a | b) == full:
        cov += 1
require(tested == 56280 and cov == 0, f"unexpected pair result {tested}, {cov}")
print("Z15 witness table PASS: 31 orbits, 2002 bases, 335 masks, 56280 pairs, 0 covers")

import os, random, json, tempfile
from techne_L19 import cycles_1idx, edges, n, p, triples, rows
from techne_l19_adv import chosen, adversarial_flip_check, triple_idx
from techne_angle_rigidity import rational_rank

# Prune starting from 55-element Analytical Cycle-GAR, requiring BOTH exact Q-rank==34 AND full adversarial_flip_check pass!
cur = sorted(chosen)
rng = random.Random(2026)
# Prefer trying to drop non-structural / extra corners, iterate once in random order:
order = list(cur)
rng.shuffle(order)
for t in order:
    cand = [x for x in cur if x != t]
    if rational_rank([rows[triple_idx[x]] for x in cand]) == 34:
        ok, _ = adversarial_flip_check(cand)
        if ok:
            cur = cand
print(f"Adversarially verified GAR on L_19: |T|={len(cur)} (vs giant 67, analytical cycle-GAR 55, DOF 34)")
print(f"  Exact Q-rank={rational_rank([rows[triple_idx[x]] for x in cur])}/34")
print(f"  Savings vs giant 67: {67 - len(cur)} ({(67 - len(cur))/67*100:.1f}%)")
ok2, msg2 = adversarial_flip_check(cur)
print(f"  Re-verify: {ok2} ({msg2})")
# Negative control: drop ONE MORE angle from cur and show either rank drops OR adversarial flip finds spurious root!
neg_rank_drops = 0
neg_flip_breaks = 0
for t in cur[:10]:
    c2 = [x for x in cur if x != t]
    if rational_rank([rows[triple_idx[x]] for x in c2]) < 34:
        neg_rank_drops += 1
    else:
        ok_neg, _ = adversarial_flip_check(c2)
        if not ok_neg:
            neg_flip_breaks += 1
print(f"  Negative control (drop 1 of first 10): rank_drop={neg_rank_drops}, flip_break={neg_flip_breaks}")
out_dir = tempfile.mkdtemp(prefix="angle_rigidity_replay_")
out_path = os.path.join(out_dir, "l19_witness_generated.json")
with open(out_path, "w") as f:
    json.dump({"n": n, "edges": edges, "p": p, "giant_bound": 67, "iar_basis_34": [triples[i] for i in range(len(triples)) if False], "cycle_gar_55": sorted(chosen), "adv_gar": cur}, f)
print(f"Wrote replay witness to {out_path}")

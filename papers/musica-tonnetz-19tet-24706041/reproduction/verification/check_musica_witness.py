import json, pathlib
d = pathlib.Path(__file__).resolve().parent.parent
w = json.loads((d / "witnesses/class2_32_witness.json").read_text())
E12 = [(k, 12 + (k + d0) % 12) for k in range(12) for d0 in (0, 4, 9)]
adj19 = {(r, 19 + (r + sh) % 19) for r in range(19) for sh in (0, 1, 4)}
adj19 |= {(v, u) for (u, v) in adj19}
mp = w["mapping"]
assert len(mp) == 24 and len(set(mp)) == 24
assert all(0 <= x < 38 for x in mp)
cnt = sum(1 for (u, v) in E12 if (mp[u], mp[v]) in adj19)
assert cnt == 32
print(f"MUSICA_WITNESS_OK Class2 preserved={cnt}/36 injective=True")

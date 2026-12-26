"""Cross-check PSL minimum and counts by direct all-element, all-subset enumeration."""
from itertools import combinations
from pathlib import Path
import json
import runpy


code = Path(__file__).resolve().parent
here = code.parent / "data"
engine = runpy.run_path(str(code / "regular_set.py"))
data = json.loads((here / "psl34_action.json").read_text())
classes = data["classes"]
points = tuple(range(len(classes)))
generators = {name: tuple(g) for name, g in data["generators"].items()}
group = engine["closure"](generators, points)
counts = {}
min_weight = sum(x["size"] for x in classes)
for k in range(len(points) + 1):
    counts[k] = 0
    for chosen in combinations(points, k):
        subset = set(chosen)
        if any({g[x] for x in subset} == subset for g in group if g != points):
            continue
        counts[k] += 1
        min_weight = min(min_weight, sum(classes[x]["size"] for x in subset))

if len(group) != 12 or sum(counts.values()) != 96 or counts[3] != 12:
    raise ValueError(("regular counts", counts))
if min(k for k, count in counts.items() if count) != 3 or min_weight != 8172:
    raise ValueError(("minimality", counts, min_weight))
if sum(x["size"] for x in classes) != 20159 or 15 in {x["order"] for x in classes}:
    raise ValueError("class orders or size")
if engine["analyze"](data, 2)["status"] != "search_capped":
    raise ValueError("Capped search cannot reject existence")
negative = {
    "group": "S3 natural three-point action", "expected_order": 6,
    "provenance": "negative control", "classes": [{"label": str(i)} for i in range(3)],
    "generators": {"a": [1, 2, 0], "b": [0, 2, 1]}
}
if engine["analyze"](negative)["status"] != "no_regular_set":
    raise ValueError("Nonexistence control failed")
for name, minimum, witness in [
    ("d4_2", 2, ["GAP:3", "GAP:8"]),
    ("twisted_e6_2", 2, ["GAP:11", "GAP:17"])
]:
    obj = json.loads((here / f"{name}_result.json").read_text())
    if obj["minimum"] != minimum or obj["witness"] != witness:
        raise ValueError(("fusion fixture", name))
print(f"PSL(3,4) full action PASS subsets=512 regular=96 minimum=3 minimum_count=12 min_weight={min_weight}")
print("Small S3 examples and negative/capped controls PASS")

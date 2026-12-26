"""Re-evaluate all saved M=3 certificates against original secrets."""
import sys
from pathlib import Path
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from collections import Counter
from itertools import product
import json
from pathlib import Path

from check_projection_v01 import reply


def check(root):
    prior = root / "verification/audit_inputs"
    peer = root / "verification/audit_inputs/iso_compare.json"
    iso = json.loads(peer.read_text())
    counts = Counter()
    for m in (7, 8):
        for case in json.loads((prior / f"even_m{m}_v01.json").read_text()):
            dims, questions = case["dimensions"], case["questions"]
            assert len(questions) == m
            assert all(len(set(col)) == n - 1 for col, n in zip(zip(*questions), dims))
            distance, first, second, signature = case["first_collision_by_distance"]
            assert all(
                0 <= x < n for secret in (first, second) for x, n in zip(secret, dims)
            )
            assert distance == sum(x != y for x, y in zip(first, second)) > 0
            assert reply(questions, first) == reply(questions, second) == tuple(3 - d for d in signature)
            replies = Counter(reply(questions, s) for s in product(*(range(n) for n in dims)))
            assert sum(n * (n - 1) // 2 for n in replies.values()) == case["colliding_pairs"] > 0
            extra = sum(max(0, n - 2) for col in zip(*questions) for n in Counter(col).values())
            counts[f"m{m}_E{extra}"] += 1
    assert counts == {"m7_E0": 48, "m7_E1": 108, "m8_E0": 28}
    for key, count in counts.items():
        assert iso[key]["rho_raw"] == count
        assert iso[key]["mine_classes"] == iso[key]["mine_classes_found_in_rho"]
        assert iso[key]["rho_classes"] == iso[key]["rho_classes_found_in_mine"]
    return {"replayed_raw_witnesses": counts, "read_peer_isomorphism_result": iso}


if __name__ == "__main__":
    print(json.dumps(check(Path.cwd()), indent=2))

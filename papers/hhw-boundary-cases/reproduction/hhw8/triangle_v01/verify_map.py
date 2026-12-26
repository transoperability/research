import itertools
import json
import sys
from collections import Counter
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from consumer import validate, normal, project

POOLS = (7, 25, 42)


def _require(cond, msg="verification failed"):
    if not cond:
        raise ValueError(msg)


def move(x, p):
    return sum(1 << p[i] for i in range(6) if x >> i & 1)


def main():
    autos = [
        p for p in itertools.permutations(range(6))
        if {move(h, p) for h in POOLS} == set(POOLS)
    ]
    _require(len(autos) == 6, "unexpected automorphism count")
    weights = Counter()
    for x in range(64):
        for t in range(18):
            weights[min(move(x, p) for p in autos) | ((1 << t) - 1) << 6] += comb(17, t)
    _require(sum(weights.values()) == 2 ** 23, "weight sum mismatch")
    cert_path = HERE / "certificate.json"
    states = validate(str(cert_path))
    rows = json.loads(cert_path.read_text())["rows"]
    lookup = {r["q"]: r for r in rows}
    _require(len(lookup) == len(rows), "duplicate q in rows")
    remaining = []
    for q, w in weights.items():
        n = 23 - q.bit_count()
        neg = 0
        for mask in range(8):
            forbidden = q
            for j, h in enumerate(POOLS):
                if mask >> j & 1:
                    forbidden |= h
            neg += (-1) ** mask.bit_count() * comb(23 - forbidden.bit_count(), 7)
        pos = 88621 - neg
        if min(neg, pos) == 0:
            _require(q not in lookup, "uninformative q in lookup")
            continue
        r = lookup.pop(q)
        _require((neg, pos) == (r["negative"], r["positive"]), "neg/pos mismatch")
        if "index" not in r:
            remaining.append((q, w, neg, pos))
            continue
        expected = (
            normal(23, 7, [*POOLS, q])
            if r["side"]
            else normal(n, 7, project(23, POOLS, q, lambda _: False))
        )
        _require(
            0 <= r["index"] < len(states) and states[r["index"]] == (*expected, 16),
            "state mismatch",
        )
    _require(not lookup, "unconsumed rows in lookup")
    lines = [f"PASS {len(rows)} informative classes; {len(states)} proof records; {len(remaining)} open"]
    for r in sorted(remaining):
        lines.append(" ".join(str(x) for x in r))
    summary = "\n".join(lines)
    print(summary)
    return summary


if __name__ == "__main__":
    main()

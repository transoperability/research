"""Replay each certificate; the decoder receives only the current query and reply."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import json

def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result

def score(q, s):
    black = sum(x == y for x, y in zip(q, s))
    common = sum((Counter(q) & Counter(s)).values())
    return black, common - black

def replay(path):
    data = json.loads(path.read_text(), object_pairs_hook=unique_keys)
    p, c, kind, limit = (data[key] for key in ("p", "c", "kind", "k"))
    codes = ["".join(x) for x in product("0123456789"[:c], repeat=p)]
    table = data["table"]
    counts = Counter()
    history_sets = defaultdict(set)
    questions = {}
    for secret in codes:
        q = codes.index(data["first"])
        history = ()
        for turn in range(1, limit + 1):
            history_sets[history].add(secret)
            questions[history] = codes[q]
            if codes[q] == secret:
                counts[turn] += 1
                break
            b, w = score(codes[q], secret)
            a = b if kind == "b" else b * (p + 1) + w
            history += ((codes[q], a),)
            q = table[f"{q}|{a}"]
            if type(q) is not int or not 0 <= q < len(codes):
                raise ValueError("Illegal query")
        else:
            raise ValueError(f"Unsolved: {secret}")
    internal = [h for h, s in history_sets.items() if len(s) > 1]
    probes = [h for h in internal if questions[h] not in history_sets[h]]
    print(path.name, len(codes), sorted(counts.items()), "branching histories", len(internal),
          "excluded-secret probes", len(probes))
    if (p,c,kind) == (4,6,"bw"):
        example = next(h for h in sorted(probes) if len(history_sets[h]) == 3 and len(h)==3)
        q = questions[example]
        print("Example (zero-based colours):",example,q,
              [(s,score(q,s)) for s in sorted(history_sets[example])])
        print("Total turns:",sum(k*v for k,v in counts.items()))
        print("Distinct branching queries:", len({questions[h] for h in internal}))

if __name__ == "__main__":
    tables = sorted(Path(__file__).with_name("certificates").glob("*.json"))
    if len(tables) != 8:
        raise ValueError("Expected eight tables")
    for path in tables:
        replay(path)

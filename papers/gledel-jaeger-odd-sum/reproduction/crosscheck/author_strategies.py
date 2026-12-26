"""Check the strategy files of Gledel and Jaeger against the definition of GJReview.Resolves.

Usage: python3 -I crosscheck/author_strategies.py /path/to/metric-dimension-abc/strategies

The authors' files are not redistributed here (their repository is GPL-3.0); clone
https://github.com/vgledel/metric-dimension-abc (commit dda5411d) and pass its strategies/ directory.
File format: number of pegs, the colour counts, the number q of questions, then q questions with
1-based colours. A list resolves when every secret gets a distinct vector of black-peg counts.
"""
import itertools
import sys
from pathlib import Path


def load(path):
    t = path.read_text().split()
    pegs = int(t[0])
    dims = tuple(map(int, t[1:1 + pegs]))
    q = int(t[1 + pegs])
    nums = list(map(int, t[2 + pegs:]))
    if len(nums) != q * pegs:
        raise ValueError(f"{path.name}: expected {q * pegs} colour entries, found {len(nums)}")
    qs = [tuple(x - 1 for x in nums[i * pegs:(i + 1) * pegs]) for i in range(q)]
    return dims, qs


def check(dims, qs):
    if not all(0 <= x[i] < dims[i] for x in qs for i in range(len(dims))):
        return "illegal", None
    seen = {}
    for s in itertools.product(*(range(d) for d in dims)):
        v = tuple(sum(x == y for x, y in zip(q, s)) for q in qs)
        if v in seen:
            return "collision", (seen[v], s)
        seen[v] = s
    return "resolves", None


def main():
    folder = Path(sys.argv[1])
    files = sorted(folder.glob("strat_*.txt"))
    if not files:
        sys.exit(f"FAIL: no strat_*.txt files in {folder}")
    contents = {}
    for f in files:
        dims, qs = load(f)
        verdict, pair = check(dims, qs)
        name = tuple(map(int, f.stem.split("_")[1:]))
        note = "" if name == (*dims, len(qs)) else f"  [file name differs from contents {dims}, q={len(qs)}]"
        key = f.read_bytes()
        dup = f"  [byte copy of {contents[key]}]" if key in contents else ""
        contents.setdefault(key, f.name)
        shown = "" if pair is None else "  pair (1-based) " + " ".join(str(tuple(i + 1 for i in p)) for p in pair)
        print(f"{f.name:22s} {str(dims):12s} q={len(qs):2d} {verdict}{shown}{note}{dup}")


if __name__ == "__main__":
    main()
